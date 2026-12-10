"""문의 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class ContactTests(BakeryTestCase):
    def test_t_contact_001_func_001(self):
        """T-CONTACT-001-FUNC-001 — 문의 폼 표시 (F-CONTACT-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-CONTACT-001")

    def test_t_contact_002_func_001(self):
        """T-CONTACT-002-FUNC-001 — 문의를 보내면 감사 화면이 뜨고 제출과 메일이 하나씩 남는다 (F-CONTACT-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-CONTACT-002")

    def test_t_contact_003_func_001(self):
        """T-CONTACT-003-FUNC-001 — 필수 칸이 비면 저장하지 않고 폼을 다시 보인다 (F-CONTACT-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-CONTACT-003")
