"""블로그 — 기능 중심 테스트(회귀). 고치기 전후 모두 통과해야 한다.

기대값은 원본(2022)이 실제로 낸 출력이다(tests/expected/ · 시나리오는 tests/scenarios.py).
기준: harness/TEST_STANDARDS.md — 테스트 ID(T-…)와 기능 ID(F-…)는 각 테스트의 첫 줄 docstring에 있다.
"""

from tests.support import BakeryTestCase


class BlogTests(BakeryTestCase):
    def test_t_blog_001_func_001(self):
        """T-BLOG-001-FUNC-001 — 블로그 목록의 글 순서 (F-BLOG-001)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-BLOG-001")

    def test_t_blog_002_func_001(self):
        """T-BLOG-002-FUNC-001 — 블로그 글 상세 (F-BLOG-002)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-BLOG-002")

    def test_t_blog_003_func_001(self):
        """T-BLOG-003-FUNC-001 — 태그를 누르면 그 태그의 글만 남는다 (F-BLOG-003)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-BLOG-003")

    def test_t_blog_004_func_001(self):
        """T-BLOG-004-FUNC-001 — 없는 태그는 목록으로 돌려 보내고 안내한다 (F-BLOG-004)"""
        # Given: 원본 예제 데이터(공통 Fixture) + 시나리오의 준비
        # When: 시나리오가 화면 · API를 호출한다
        # Then: 관측값이 원본 기대값과 같다
        self.check("F-BLOG-004")
