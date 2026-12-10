"""매장 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class LocationTests(BakeryTestCase):
    def test_t_loc_001_func_001(self):
        """T-LOC-001-FUNC-001 — 매장 목록 (F-LOC-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-LOC-001")

    def test_t_loc_002_func_001(self):
        """T-LOC-002-FUNC-001 — 매장 상세의 영업시간 (F-LOC-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-LOC-002")

    def test_t_loc_003_func_001(self):
        """T-LOC-003-FUNC-001 — 영업 상태 문구(시각 고정, 포함 경계 6:00 · 18:00) (F-LOC-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-LOC-003")

    def test_t_loc_004_func_001(self):
        """T-LOC-004-FUNC-001 — 매장 상세의 지도 좌표 (F-LOC-004)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-LOC-004", only=["map-coordinates"])

    def test_t_loc_004_reg_001(self):
        """T-LOC-004-REG-001 — DB의 lat_long이 비면 상세가 500이다(원본 의심 버그 S2를 지킨다) (F-LOC-004)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-LOC-004", only=["empty-lat-long-breaks-detail"])
