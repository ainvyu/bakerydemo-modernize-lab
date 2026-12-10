"""홈 · 소개 · 404 · 사이트맵 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class PageTests(BakeryTestCase):
    def test_t_page_001_func_001(self):
        """T-PAGE-001-FUNC-001 — 홈 화면 구성 (F-PAGE-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-PAGE-001")

    def test_t_page_002_func_001(self):
        """T-PAGE-002-FUNC-001 — 소개 페이지 (F-PAGE-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-PAGE-002")

    def test_t_page_003_func_001(self):
        """T-PAGE-003-FUNC-001 — 없는 주소의 404 화면 (F-PAGE-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-PAGE-003")

    def test_t_page_004_func_001(self):
        """T-PAGE-004-FUNC-001 — 사이트맵 (F-PAGE-004)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-PAGE-004")
