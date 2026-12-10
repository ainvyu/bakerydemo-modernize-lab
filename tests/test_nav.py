"""메뉴 · 푸터 · 빵부스러기 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class NavTests(BakeryTestCase):
    def test_t_nav_001_func_001(self):
        """T-NAV-001-FUNC-001 — 상단 메뉴로 화면 이동 (F-NAV-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-NAV-001")

    def test_t_nav_002_func_001(self):
        """T-NAV-002-FUNC-001 — ☰ 단추의 마크업(접히는 메뉴를 가리킨다) (F-NAV-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-NAV-002")

    def test_t_nav_003_func_001(self):
        """T-NAV-003-FUNC-001 — 푸터 문구 (F-NAV-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-NAV-003")

    def test_t_nav_004_func_001(self):
        """T-NAV-004-FUNC-001 — 상세 화면의 빵부스러기 (F-NAV-004)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-NAV-004")
