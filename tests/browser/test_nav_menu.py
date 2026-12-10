"""브라우저 테스트 — 좁은 화면의 ☰ 메뉴(F-NAV-002). 고치기 전후 모두 통과해야 한다.

☰ 접기 · 펴기는 자바스크립트(jQuery + bootstrap.js) 동작이라 Django 테스트 클라이언트로는 못 본다.
이미 설치된 `agent-browser` CLI로 실제 브라우저를 띄운다(pip 패키지를 들이지 않는다 — notes/decisions.md).
CLI가 없는 환경에서는 건너뛴다. 건너뛴 수는 보고에 적는다.
"""

import json
import os
import shutil
import subprocess
import uuid

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.test import override_settings

from tests.support import load_example_data, shared_media_root

AGENT_BROWSER = shutil.which("agent-browser")


def browser(session, *args):
    result = subprocess.run([AGENT_BROWSER, *args], capture_output=True, text=True, timeout=90,
                            env={**os.environ, "AGENT_BROWSER_SESSION": session})
    return result.stdout.strip()


def evaluate(session, js):
    return json.loads(browser(session, "eval", js))


@override_settings(DEBUG=False)
class NavMenuBrowserTests(StaticLiveServerTestCase):
    def setUp(self):
        self._media = override_settings(MEDIA_ROOT=shared_media_root())
        self._media.enable()
        load_example_data()
        self.session = f"bakerytest-{uuid.uuid4().hex[:8]}"

    def tearDown(self):
        if AGENT_BROWSER:
            browser(self.session, "close")
        self._media.disable()

    def test_t_nav_002_func_002(self):
        """T-NAV-002-FUNC-002 — 폭 420px에서 메뉴가 접혀 있고 ☰ 단추를 누르면 열려 여섯 항목이 보인다 (F-NAV-002)"""
        if not AGENT_BROWSER:
            self.skipTest("agent-browser CLI가 없다 — 브라우저 테스트를 건너뛴다")
        # Given: 폭 420px의 브라우저로 홈을 연다
        browser(self.session, "open", self.live_server_url + "/")
        browser(self.session, "set", "viewport", "420", "800")
        nav = 'document.querySelector("#main-navigation")'
        # When: 처음 상태를 읽고 ☰ 단추를 누른다
        closed = evaluate(self.session, f'JSON.stringify({{cls: {nav}.className, visible: {nav}.offsetHeight > 0}})')
        browser(self.session, "eval", 'document.querySelector("button.navbar-toggle").click(); "clicked"')
        browser(self.session, "wait", "800")
        opened = evaluate(self.session, f'JSON.stringify({{cls: {nav}.className, visible: {nav}.offsetHeight > 0, '
                                         f'items: [...{nav}.querySelectorAll("a")].map(a => a.innerText.trim()).filter(Boolean)}})')
        # Then: 접힘 → 펼침, 항목은 여섯(CSS가 대문자로 보이게 하므로 대소문자는 보지 않는다)
        closed, opened = json.loads(closed), json.loads(opened)
        self.assertEqual(closed["cls"], "collapse navbar-collapse")
        self.assertFalse(closed["visible"])
        self.assertIn("in", opened["cls"].split())
        self.assertTrue(opened["visible"])
        self.assertEqual([x.lower() for x in opened["items"]], ["breads", "locations", "blog", "gallery", "contact us", "about"])
