"""기능 중심 테스트의 공통 Fixture · 추출기. 기준: harness/TEST_STANDARDS.md

- BakeryTestCase: 원본 서버와 같은 예제 데이터를 테스트 DB에 넣는다(Fixture).
- 추출기(extractors): 화면 · API에서 유저가 보는 글 · 순서 · 링크만 꺼낸다(HTML 세부는 보지 않는다).
- frozen_now: 영업 상태처럼 시각에 기대는 기능용 시각 고정.
두 판(원본 · 목표)에서 모두 돌아야 하므로 wagtail의 판에 묶인 import를 쓰지 않는다.
"""

import datetime as _dt
import json
import os
import shutil
import tempfile
from contextlib import contextmanager
from unittest import mock

from bs4 import BeautifulSoup
from django.conf import settings
from django.core import mail
from django.core.management import call_command
from django.db import transaction
from django.test import TestCase, override_settings

FIXTURE_DIR = os.path.join(settings.PROJECT_DIR, "base", "fixtures")
EXPECTED_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tests", "expected")

_MEDIA = {}


def shared_media_root():
    """예제 이미지 파일을 임시 폴더에 한 번만 복사한다(원본 media/는 건드리지 않는다)."""
    if "root" not in _MEDIA:
        root = tempfile.mkdtemp(prefix="bakery-test-media-")
        shutil.copytree(os.path.join(FIXTURE_DIR, "media"), root, dirs_exist_ok=True)
        _MEDIA["root"] = root
    return _MEDIA["root"]


class BakeryTestCase(TestCase):
    """공통 Fixture: 테스트 DB + 예제 데이터 + 임시 미디어. 테스트마다 트랜잭션을 되돌린다."""

    load_example_data = True

    @classmethod
    def setUpClass(cls):
        cls._media_override = override_settings(MEDIA_ROOT=shared_media_root())
        cls._media_override.enable()
        super().setUpClass()

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        cls._media_override.disable()

    @classmethod
    def setUpTestData(cls):
        if cls.load_example_data:
            load_example_data()

    # --- 화면 · API 읽기
    def page(self, path, **kw):
        response = self.client.get(path, **kw)
        return response

    def soup(self, path, expect=200, **kw):
        response = self.client.get(path, **kw)
        self.assertEqual(response.status_code, expect, f"{path} 상태 코드")
        return BeautifulSoup(response.content.decode("utf-8"), "html.parser")

    def check(self, feature, only=None, skip=()):
        """Then: 기능의 시나리오를 돌려 tests/expected/<도메인>.json의 기대값과 견준다(케이스마다 subTest · 케이스마다 DB를 되돌린다)."""
        from tests.scenarios import SCENARIOS

        expected = load_expected(feature)
        cases = [c for c, _ in SCENARIOS[feature] if (only is None or c in only) and c not in skip]
        self.assertTrue(cases, f"{feature}에 실행할 시나리오가 없다")
        if only is None and not skip:
            self.assertEqual(sorted(expected), sorted(cases), f"{feature}: 기대값 파일과 시나리오의 케이스가 다르다")
        for case, fn in SCENARIOS[feature]:
            if case not in cases:
                continue
            with self.subTest(feature=feature, case=case):
                del mail.outbox[:]
                with transaction.atomic():
                    observed = normalize(fn(self))
                    transaction.set_rollback(True)
                self.assertIn(case, expected, f"{feature}/{case}의 기대값이 없다")
                self.assertEqual(observed, expected[case])

    def api(self, path, expect=200):
        response = self.client.get(path)
        self.assertEqual(response.status_code, expect, f"{path} 상태 코드")
        return json.loads(response.content.decode("utf-8"))


def load_example_data():
    """원본 load_initial_data와 같은 순서: 기본 Site · 환영 페이지 삭제 → loaddata → update_index (미디어는 임시 폴더 사용)."""
    from django.apps import apps

    Site = apps.get_model("wagtailcore", "Site")
    Page = apps.get_model("wagtailcore", "Page")
    Site.objects.filter(hostname="localhost").delete()
    Page.objects.filter(title="Welcome to your new Wagtail site!").delete()
    call_command("loaddata", os.path.join(FIXTURE_DIR, "bakerydemo.json"), verbosity=0)
    call_command("update_index", verbosity=0)


@contextmanager
def frozen_now(year, month, day, hour, minute=0):
    """`LocationPage.is_open`이 부르는 datetime.now()를 고정한다(timezone.now 고정으로는 안 고정된다)."""
    fixed = _dt.datetime(year, month, day, hour, minute)

    class FixedDateTime(_dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed

    with mock.patch("bakerydemo.locations.models.datetime", FixedDateTime):
        yield fixed


# ---------------------------------------------------------------- 추출기 (유저가 보는 글 · 순서 · 링크)
def text(node):
    return " ".join(node.get_text(" ", strip=True).split()) if node else ""


def menu_items(soup):
    nav = soup.select_one("#main-navigation")
    return [[text(a), a.get("href")] for a in nav.find_all("a")]


def footer_text(soup):
    return text(soup.select_one("footer"))


def blog_list(soup):
    """블로그 목록: [제목, 링크, 날짜와 작성자 줄]을 화면 순서대로."""
    rows = []
    for item in soup.select(".blog-list-item"):
        rows.append([text(item.select_one(".blog-list-title")), item.find("a").get("href"), text(item.select_one(".footer"))])
    return rows


def blog_tags(soup):
    return [[text(a), a.get("href")] for a in soup.select(".blog-tags a")]


def blog_detail(soup):
    return {
        "title": text(soup.select_one("h1")),
        "subtitle": text(soup.select_one(".stand-first")),
        "intro": text(soup.select_one(".intro")),
        "authors": [text(a) for a in soup.select(".blog-meta .author")],
        "byline": text(soup.select_one(".blog-byline")),
        "body_start": text(soup.select_one(".block-paragraph_block"))[:120],
        "tags": [[text(a), a.get("href")] for a in soup.select('a[href^="/blog/tags/"]')],
    }


def bread_list(soup):
    rows = []
    for item in soup.select(".bread-list-item"):
        meta = {text(li.find("span")): text(li).replace(text(li.find("span")), "", 1).strip() for li in item.select(".bread-meta li")}
        rows.append([text(item.find("h2")), item.get("href"), meta.get("Origin", ""), meta.get("Type", "")])
    return rows


def pagination(soup):
    return [text(li) for li in soup.select(".pagination li")]


def bread_detail(soup):
    return {"title": text(soup.select_one("h1")), "text": text(soup.select_one("main"))[:400]}


def location_list(soup):
    rows = []
    for item in soup.select(".location-list-item"):
        link = item.find("a")
        rows.append([text(item.select_one(".title")), link.get("href"), text(item.find("address"))])
    return rows


def location_detail(soup):
    return {
        "title": text(soup.select_one("h1")),
        "status": text(soup.select_one(".stand-first")),
        "hours": [[text(t.select_one(".day")), text(t.select_one(".hours"))] for t in soup.select(".location-time")],
        "address": text(soup.select_one(".location-address address")),
    }


def search_results(soup):
    return [[text(li.find("h4")), li.find("a").get("href")] for li in soup.select("main ul li") if li.find("h4") and li.find("a")]


def search_header(soup):
    return text(soup.select_one("main h1")), text(soup.select_one("main p"))


def form_fields(soup):
    fields = []
    for wrapper in soup.select(".fieldWrapper"):
        control = wrapper.find(["input", "select", "textarea"])
        fields.append({"label": text(wrapper.find("label")), "name": control.get("name"), "required": wrapper.get("aria-required") == "true"})
    return fields


def gallery(soup):
    return {"intro": text(soup.select_one(".intro")), "captions": [text(f) for f in soup.select(".gallery-figure figcaption")],
            "image_count": len(soup.select(".gallery-figure img"))}


def home(soup):
    return {
        "title": text(soup.select_one(".home-hero h1")),
        "lead": text(soup.select_one(".home-hero .lead")),
        "promo": text(soup.select_one(".promo-text h3")),
        "featured": [[text(a), a.get("href")] for a in soup.select(".featured-children h3 a")],
    }


def main_text(soup, limit=300):
    return text(soup.select_one("main"))[:limit]


# ---------------------------------------------------------------- 기대값 읽기 · 쓰기
def normalize(value):
    """튜플 · 정렬되지 않은 구조를 JSON 왕복으로 같은 꼴로 만든다."""
    return json.loads(json.dumps(value, ensure_ascii=False))


def expected_path(feature):
    return os.path.join(EXPECTED_DIR, feature.split("-")[1] + ".json")


def load_expected(feature):
    with open(expected_path(feature), encoding="utf-8") as fh:
        return json.load(fh)[feature]
