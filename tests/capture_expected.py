"""기대값 꺼내기 — 원본이 실제로 낸 출력을 tests/expected/<도메인>.json에 한 번 쓴다.

일반 테스트 실행(`manage.py test`)에서는 찾지 않는다(파일 이름이 test*.py가 아니다). 일부러 지정해 실행한다:

    CAPTURE_EXPECTED=1 .venv/bin/python manage.py test tests.capture_expected

환경 변수가 없으면 아무것도 쓰지 않는다. 기준점 커밋 뒤에는 이 파일을 실행하지 않는다(기대값을 고치지 않는다).
원본 DB(bakerydemodb)는 쓰지 않는다 — 테스트 DB에 예제 데이터를 넣고 시나리오를 돌린다.
"""

import json
import os
import unittest

from django.db import transaction

from tests.scenarios import SCENARIOS
from tests.support import EXPECTED_DIR, BakeryTestCase, normalize


@unittest.skipUnless(os.environ.get("CAPTURE_EXPECTED") == "1", "CAPTURE_EXPECTED=1 일 때만 기대값을 쓴다")
class CaptureExpected(BakeryTestCase):
    def test_capture(self):
        from django.core import mail

        by_domain = {}
        for feature, cases in sorted(SCENARIOS.items()):
            out = {}
            for case, fn in cases:
                del mail.outbox[:]
                with transaction.atomic():
                    out[case] = normalize(fn(self))
                    transaction.set_rollback(True)
            by_domain.setdefault(feature.split("-")[1], {})[feature] = out
        os.makedirs(EXPECTED_DIR, exist_ok=True)
        for domain, data in by_domain.items():
            with open(os.path.join(EXPECTED_DIR, domain + ".json"), "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=1, sort_keys=True)
                fh.write("\n")
        print("기대값을 썼다:", ", ".join(sorted(by_domain)))
