"""검색 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class SearchTests(BakeryTestCase):
    def test_t_search_001_func_001(self):
        """T-SEARCH-001-FUNC-001 — 검색하면 맞는 글 · 빵 · 매장이 나온다 (F-SEARCH-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-SEARCH-001")

    def test_t_search_002_func_001(self):
        """T-SEARCH-002-FUNC-001 — 결과가 없거나 검색어가 없을 때 (F-SEARCH-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-SEARCH-002")

    def test_t_search_003_func_001(self):
        """T-SEARCH-003-FUNC-001 — 검색 결과의 쪽 나누기(9 · 10 · 11건 경계) (F-SEARCH-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-SEARCH-003")
