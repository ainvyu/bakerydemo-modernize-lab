"""외부 연동 API — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class ApiTests(BakeryTestCase):
    def test_t_api_001_func_001(self):
        """T-API-001-FUNC-001 — 페이지 목록 API(limit 경계 포함) (F-API-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-API-001")

    def test_t_api_002_func_001(self):
        """T-API-002-FUNC-001 — 페이지 상세 API (F-API-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-API-002")

    def test_t_api_003_func_001(self):
        """T-API-003-FUNC-001 — 페이지 API의 필터 · 정렬 · 검색 · 쪽 (F-API-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-API-003")

    def test_t_api_004_func_001(self):
        """T-API-004-FUNC-001 — 이미지 API (F-API-004)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-API-004")

    def test_t_api_005_func_001(self):
        """T-API-005-FUNC-001 — 문서 API (F-API-005)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-API-005")

    def test_t_api_006_func_001(self):
        """T-API-006-FUNC-001 — API의 오류 응답 (F-API-006)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-API-006")
