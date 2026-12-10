"""기능 간 연계 · 데이터 정합성 테스트(INT). 같은 데이터가 여러 화면 · API에서 서로 맞는지 본다. 고치기 전후 모두 통과해야 한다.

기대값은 한 번의 실행 안에서 서로 견주는 관계다(기대값 파일을 쓰지 않는다). 기준: harness/TEST_STANDARDS.md
"""

from urllib.parse import urlparse

from tests import support as s
from tests.support import BakeryTestCase


class IntegrationTests(BakeryTestCase):
    def test_t_blog_001_int_001(self):
        """T-BLOG-001-INT-001 — 블로그 목록의 글 6개가 API 목록과 같고, 검색 결과의 글은 그 안에 있다 (F-BLOG-001, F-SEARCH-001, F-API-003)"""
        # Given: 원본 예제 데이터
        # When: 블로그 목록 · API(type=blog.BlogPage) · 검색 'bread'를 읽는다
        list_titles = [row[0] for row in s.blog_list(self.soup("/blog/"))]
        api_titles = [i["title"] for i in self.api("/api/v2/pages/?type=blog.BlogPage")["items"]]
        found = [r[0].replace("Blog post: ", "") for r in s.search_results(self.soup("/search/", data={"q": "bread"})) if r[0].startswith("Blog post: ")]
        # Then: 같은 글 6개(순서는 다르다 — 원본 S4), 검색은 그 부분집합
        self.assertEqual(len(list_titles), 6)
        self.assertEqual(sorted(list_titles), sorted(api_titles))
        self.assertTrue(set(found) <= set(list_titles))
        self.assertNotEqual(list_titles, api_titles, "원본은 목록(날짜순)과 API(id순)의 순서가 다르다(S4)")

    def test_t_page_004_int_001(self):
        """T-PAGE-004-INT-001 — 사이트맵의 주소가 API 페이지 목록의 주소와 같다 (F-PAGE-004, F-DATA-003, F-API-001)"""
        # Given: 원본 예제 데이터
        # When: 사이트맵과 API에서 페이지 주소를 읽는다
        import xml.etree.ElementTree as ET

        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap = ET.fromstring(self.client.get("/sitemap.xml").content)
        sitemap_paths = sorted(urlparse(u.find("sm:loc", ns).text).path for u in sitemap.findall("sm:url", ns))
        items, offset = [], 0
        while True:
            data = self.api(f"/api/v2/pages/?limit=20&offset={offset}")
            items += data["items"]
            offset += 20
            if offset >= data["meta"]["total_count"]:
                break
        api_paths = sorted(urlparse(i["meta"]["html_url"]).path for i in items)
        # Then: 같은 30개 주소
        self.assertEqual(len(api_paths), 30)
        self.assertEqual(sitemap_paths, api_paths)
