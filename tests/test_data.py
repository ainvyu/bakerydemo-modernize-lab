"""데이터 보존 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class DataTests(BakeryTestCase):
    def test_t_data_001_func_001(self):
        """T-DATA-001-FUNC-001 — 페이지 30 · 이미지 37 · 문서 0 (F-DATA-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-DATA-001")

    def test_t_data_002_func_001(self):
        """T-DATA-002-FUNC-001 — 이미지 파일이 모두 있다 (F-DATA-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-DATA-002")

    def test_t_data_003_func_001(self):
        """T-DATA-003-FUNC-001 — 페이지 주소가 모두 열린다 (F-DATA-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-DATA-003")
