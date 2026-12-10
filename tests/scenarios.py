"""기능별 시나리오 — 같은 시나리오를 (1) 원본에서 돌려 기대값을 한 번 꺼내고(capture_expected.py), (2) 테스트에서 돌려 견준다.

한 시나리오 = Given(데이터 준비) + When(화면 · API 호출)까지를 하고 「관측값」(JSON으로 바꿀 수 있는 값)을 돌려준다.
Then(기대값과 견주기)은 tests/base 의 check()가 한다. 기준: harness/TEST_STANDARDS.md
관측값은 유저가 보는 글 · 순서 · 링크 · 상태 코드뿐이다(HTML 세부 · 내부 구현은 보지 않는다).
"""

import re
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

from django.apps import apps
from django.core import mail

from tests import support as s
from tests.factories import make_blog_posts, make_breads, make_location, valid_contact

SCENARIOS = {}  # 기능 ID -> [(케이스 ID, 함수)]


def scenario(feature, case):
    def register(fn):
        SCENARIOS.setdefault(feature, []).append((case, fn))
        return fn
    return register


def params(feature, prefix, table):
    """Parameterized: 같은 흐름에 입력 표(케이스 ID, 입력...)를 돌린다. 표에 행을 더하면 케이스가 는다."""
    def register(fn):
        for row in table:
            case, *args = row
            if not args:  # 한 칸짜리 행은 케이스 이름이 곧 입력이다
                args = [case]
            SCENARIOS.setdefault(feature, []).append((f"{prefix}{case}", (lambda tc, a=args: fn(tc, *a))))
        return fn
    return register


def _all_items(tc, path):
    """API 목록을 20개씩(기본 최대 한도) offset으로 끝까지 읽는다."""
    items, offset = [], 0
    while True:
        data = tc.api(f"{path}?limit=20&offset={offset}")
        items += data["items"]
        offset += 20
        if offset >= data["meta"]["total_count"]:
            return items


def _body_text(response):
    return s.main_text(s.BeautifulSoup(response.content.decode("utf-8"), "html.parser"), 400)


def _redirect_chain(tc, path):
    """리다이렉트를 한 번에 한 칸씩 따라가며 [(상태, 위치)]를 남긴다."""
    chain, current = [], path
    for _ in range(5):
        response = tc.client.get(current)
        location = response.get("Location") if response.status_code in (301, 302) else None
        chain.append([response.status_code, urlparse(location).path if location else None])
        if not location:
            return chain, response
        current = urlparse(location).path
    return chain, response


# ================================================================ NAV
@scenario("F-NAV-001", "menu-on-home")
def _(tc):
    return s.menu_items(tc.soup("/"))


@scenario("F-NAV-001", "menu-targets-open")
def _(tc):
    return {href: tc.client.get(href).status_code for _, href in s.menu_items(tc.soup("/"))}


@scenario("F-NAV-001", "menu-same-on-other-pages")
def _(tc):
    return {path: s.menu_items(tc.soup(path)) == s.menu_items(tc.soup("/")) for path in ("/blog/", "/breads/bagel/", "/about/")}


@scenario("F-NAV-002", "markup")
def _(tc):
    """☰ 단추의 마크업(동작은 브라우저 테스트가 본다): 단추가 접히는 메뉴를 가리킨다."""
    soup = tc.soup("/")
    button = soup.select_one("button.navbar-toggle")
    nav = soup.select_one("#main-navigation")
    return {"toggle_target": button.get("data-target"), "toggle_kind": button.get("data-toggle"), "nav_classes": sorted(nav.get("class")),
            "scripts": sorted(x.get("src").rsplit("/", 1)[-1].split("?")[0] for x in soup.find_all("script") if x.get("src"))}


@scenario("F-NAV-003", "footer-on-home")
def _(tc):
    return s.footer_text(tc.soup("/"))


@scenario("F-NAV-003", "footer-on-404")
def _(tc):
    response = tc.client.get("/nonexistent/")
    return s.footer_text(s.BeautifulSoup(response.content.decode("utf-8"), "html.parser"))


@scenario("F-NAV-004", "breadcrumbs")
def _(tc):
    out = {}
    for path in ("/blog/wild-yeast/", "/breads/bagel/", "/locations/akranes/", "/"):
        soup = tc.soup(path)
        out[path] = [[s.text(li), (li.find("a").get("href") if li.find("a") else None)] for li in soup.select(".breadcrumb li")]
    return out


# ================================================================ PAGE
@scenario("F-PAGE-001", "home")
def _(tc):
    return s.home(tc.soup("/"))


@scenario("F-PAGE-002", "about")
def _(tc):
    soup = tc.soup("/about/")
    return {"title": s.text(soup.select_one("h1")), "main": s.main_text(soup, 300)}


@scenario("F-PAGE-003", "not-found")
def _(tc):
    response = tc.client.get("/nonexistent/")
    return {"status": response.status_code, "main": _body_text(response)}


@scenario("F-PAGE-004", "sitemap")
def _(tc):
    response = tc.client.get("/sitemap.xml")
    root = ET.fromstring(response.content)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [u.find("sm:loc", ns).text for u in root.findall("sm:url", ns)]
    return {"status": response.status_code, "content_type": response["Content-Type"].split(";")[0], "root": root.tag.rsplit("}", 1)[-1],
            "count": len(locs), "paths": sorted(urlparse(x).path for x in locs), "hosts": sorted({urlparse(x).netloc for x in locs})}


# ================================================================ BLOG
@scenario("F-BLOG-001", "list-order")
def _(tc):
    return s.blog_list(tc.soup("/blog/"))


@scenario("F-BLOG-001", "tags-shown")
def _(tc):
    return s.blog_tags(tc.soup("/blog/"))


@params("F-BLOG-002", "detail-", [("wild-yeast",), ("joy-baking-soda",), ("icelandic-baking",), ("sliced-bread",)])
def _(tc, slug):
    return s.blog_detail(tc.soup(f"/blog/{slug}/"))


@params("F-BLOG-003", "tag-", [(t,) for t in ("baking", "dessert", "fermentation", "fire", "grain", "sandwich", "soda", "yeast")])
def _(tc, tag):
    soup = tc.soup(f"/blog/tags/{tag}/")
    return [row[:2] for row in s.blog_list(soup)]


@scenario("F-BLOG-003", "tag-query-parameter-has-no-effect")
def _(tc):
    return [row[0] for row in s.blog_list(tc.soup("/blog/?tag=yeast"))]


@scenario("F-BLOG-004", "unknown-tag-chain")
def _(tc):
    chain, last = _redirect_chain(tc, "/blog/tags/nonexistent")
    return {"chain": chain, "final_status": last.status_code}


@scenario("F-BLOG-004", "unknown-tag-message")
def _(tc):
    response = tc.client.get("/blog/tags/nonexistent/", follow=True)
    soup = s.BeautifulSoup(response.content.decode("utf-8"), "html.parser")
    return {"status": response.status_code, "path": response.request["PATH_INFO"], "message": s.text(soup.select_one(".alert, .messages, [class*=message]")),
            "posts": len(s.blog_list(soup))}


@scenario("F-BLOG-004", "tags-index-without-tag")
def _(tc):
    return _redirect_chain(tc, "/blog/tags/")[0]


# ================================================================ BREAD
@scenario("F-BREAD-001", "list")
def _(tc):
    return s.bread_list(tc.soup("/breads/"))


@params("F-BREAD-002", "extra", [(f"{extra}-page-{page}", extra, page) for extra in (0, 1, 2) for page in (None, "1", "2", "abc", "99")])
def _(tc, extra, page):
    make_breads(extra)
    path = "/breads/" if page is None else f"/breads/?page={page}"
    soup = tc.soup(path)
    rows = s.bread_list(soup)
    return {"count": len(rows), "first": rows[0][0] if rows else None, "last": rows[-1][0] if rows else None, "pagination": s.pagination(soup)}


@params("F-BREAD-003", "detail-", [("bagel",), ("bhakri",), ("appam-hoppers",), ("black-bread",)])
def _(tc, slug):
    return s.bread_detail(tc.soup(f"/breads/{slug}/"))


# ================================================================ LOC
@scenario("F-LOC-001", "list")
def _(tc):
    return s.location_list(tc.soup("/locations/"))


@params("F-LOC-002", "detail-", [("akranes",), ("reykjavik",), ("new-york",), ("london",)])
def _(tc, slug):
    detail = s.location_detail(tc.soup(f"/locations/{slug}/"))
    detail.pop("status")  # 영업 상태는 지금 시각에 따라 달라진다 — 시각을 고정하는 F-LOC-003이 지킨다
    return detail


# 2026-12-09는 수요일(WED 6 a.m.~6 p.m.), 12-13은 일요일(SUN Closed), 12-14는 월요일(MON 9 a.m.~6 p.m.)
_OPEN_CASES = [("wed-12-00", (2026, 12, 9, 12, 0)), ("wed-06-00", (2026, 12, 9, 6, 0)), ("wed-05-59", (2026, 12, 9, 5, 59)),
               ("wed-18-00", (2026, 12, 9, 18, 0)), ("wed-18-01", (2026, 12, 9, 18, 1)), ("sun-12-00", (2026, 12, 13, 12, 0)),
               ("mon-09-00", (2026, 12, 14, 9, 0)), ("mon-08-59", (2026, 12, 14, 8, 59))]


@params("F-LOC-003", "status-", _OPEN_CASES)
def _(tc, when):
    with s.frozen_now(*when):
        return s.location_detail(tc.soup("/locations/akranes/"))["status"]


@scenario("F-LOC-004", "map-coordinates")
def _(tc):
    html = tc.client.get("/locations/akranes/").content.decode("utf-8")
    lat = re.search(r"lat:\s*([-\d.]+)", html)
    lng = re.search(r"lng:\s*([-\d.]+)", html)
    list_links = [a.get("href") for a in tc.soup("/locations/").select(".location-list-item a.btn")]
    return {"lat": lat.group(1) if lat else None, "lng": lng.group(1) if lng else None, "list_map_links": list_links[:2]}


@scenario("F-LOC-004", "empty-lat-long-breaks-detail")
def _(tc):
    """원본의 의심 버그(S2): DB의 lat_long이 비면 상세가 500이다. 지금 동작으로 지킨다.
    폼 검증(full_clean)은 빈 값을 막으므로, 검증을 거치지 않고 DB 값만 비운다(데이터가 깨진 상태)."""
    page = make_location("No coordinates")
    type(page).objects.filter(pk=page.pk).update(lat_long="")
    tc.client.raise_request_exception = False
    return tc.client.get("/locations/no-coordinates/").status_code


# ================================================================ SEARCH
@params("F-SEARCH-001", "q-", [("bread", "bread"), ("upper", "BREAD"), ("plural", "breads"), ("blog-word", "yeast"), ("location-word", "Iceland"),
                                ("bread-word-title", "bagel")])
def _(tc, query):
    soup = tc.soup("/search/", data={"q": query})
    return {"header": s.search_header(soup), "results": s.search_results(soup)}


@params("F-SEARCH-002", "q-", [("none", None), ("empty", ""), ("no-match", "zzzzqq")])
def _(tc, query):
    soup = tc.soup("/search/", data={} if query is None else {"q": query})
    return {"header": s.search_header(soup), "results": s.search_results(soup), "main": s.main_text(soup, 200)}


@params("F-SEARCH-003", "posts", [(f"{count}-page-{page}", count, page) for count in (9, 10, 11) for page in (None, "2", "abc", "99")])
def _(tc, count, page):
    make_blog_posts(count)
    data = {"q": "zebracrumb"}
    if page is not None:
        data["page"] = page
    soup = tc.soup("/search/", data=data)
    results = s.search_results(soup)
    return {"count": len(results), "pagination": s.pagination(soup), "first": results[0][0] if results else None}


# ================================================================ CONTACT
@scenario("F-CONTACT-001", "form")
def _(tc):
    soup = tc.soup("/contact-us/")
    return {"title": s.text(soup.select_one("h1")), "intro": s.text(soup.select_one(".block-paragraph_block"))[:80], "fields": s.form_fields(soup),
            "purposes": [o.get("value") for o in soup.select("select[name=purpose] option")], "email_default": soup.select_one("input[name=your_email]").get("value")}


def _submissions():
    return apps.get_model("wagtailforms", "FormSubmission").objects.count()


@params("F-CONTACT-002", "post-", [("valid", {}), ("minimal-email", {"your_email": "a@b.co"}), ("purpose-question", {"purpose": "Question"})])
def _(tc, overrides):
    before = _submissions()
    response = tc.client.post("/contact-us/", valid_contact(**overrides))
    return {"status": response.status_code, "main": _body_text(response), "saved": _submissions() - before, "mails": len(mail.outbox),
            "mail_subject": mail.outbox[0].subject if mail.outbox else None}


@params("F-CONTACT-003", "missing-", [(f, f) for f in ("subject", "your_name", "your_email", "body")] + [("whitespace-subject", "ws")])
def _(tc, field):
    values = valid_contact(subject="   ") if field == "ws" else valid_contact(**{field: ""})
    before = _submissions()
    response = tc.client.post("/contact-us/", values)
    soup = s.BeautifulSoup(response.content.decode("utf-8"), "html.parser")
    return {"status": response.status_code, "saved": _submissions() - before, "mails": len(mail.outbox), "form_shown": bool(soup.select_one("form")),
            "form_text": s.text(soup.select_one(".form-page"))[:300]}


# ================================================================ API
@scenario("F-API-001", "pages-list")
def _(tc):
    data = tc.api("/api/v2/pages/")
    return {"meta": data["meta"], "count": len(data["items"]), "keys": sorted(data["items"][0]), "first": data["items"][0],
            "ids": [i["id"] for i in data["items"]]}


@params("F-API-001", "limit-", [("1", "1"), ("5", "5"), ("20", "20"), ("21", "21"), ("100", "100"), ("101", "101"), ("abc", "abc")])
def _(tc, limit):
    response = tc.client.get("/api/v2/pages/", {"limit": limit})
    body = response.json()
    return {"status": response.status_code, "count": len(body.get("items", [])), "total": body.get("meta", {}).get("total_count"), "message": body.get("message")}


@scenario("F-API-002", "detail-home")
def _(tc):
    return tc.api("/api/v2/pages/60/")


@scenario("F-API-002", "detail-missing")
def _(tc):
    response = tc.client.get("/api/v2/pages/9999/")
    return {"status": response.status_code, "body": response.json()}


@params("F-API-003", "query-", [("type-bread", {"type": "breads.BreadPage"}), ("type-blog", {"type": "blog.BlogPage"}), ("type-location", {"type": "locations.LocationPage"}),
                                 ("search-bread", {"search": "bread"}), ("order-title", {"type": "breads.BreadPage", "order": "title", "limit": "3"}),
                                 ("order-title-desc", {"type": "breads.BreadPage", "order": "-title", "limit": "3"}), ("offset", {"type": "breads.BreadPage", "offset": "9"}),
                                 ("unknown-type", {"type": "no.Such"})])
def _(tc, query):
    response = tc.client.get("/api/v2/pages/", query)
    body = response.json()
    return {"status": response.status_code, "total": body.get("meta", {}).get("total_count"), "titles": [i["title"] for i in body.get("items", [])],
            "message": body.get("message")}


@scenario("F-API-004", "images-list")
def _(tc):
    data = tc.api("/api/v2/images/")
    return {"total": data["meta"]["total_count"], "count": len(data["items"]), "first": data["items"][0], "ids": [i["id"] for i in data["items"]]}


@scenario("F-API-004", "images-detail-missing")
def _(tc):
    return tc.client.get("/api/v2/images/1/").status_code


@scenario("F-API-005", "documents-list")
def _(tc):
    return tc.api("/api/v2/documents/")


@params("F-API-006", "error-", [("unknown-field", "/api/v2/pages/?fields=date_published,tags"), ("missing-page", "/api/v2/pages/9999/"),
                                 ("missing-image", "/api/v2/images/9999/"), ("bad-filter", "/api/v2/pages/?nonexistent=1")])
def _(tc, path):
    response = tc.client.get(path)
    return {"status": response.status_code, "body": response.json()}


# ================================================================ DATA
@scenario("F-DATA-001", "counts")
def _(tc):
    return {"pages": tc.api("/api/v2/pages/")["meta"]["total_count"], "images": tc.api("/api/v2/images/")["meta"]["total_count"],
            "documents": tc.api("/api/v2/documents/")["meta"]["total_count"]}


@scenario("F-DATA-002", "image-files-exist")
def _(tc):
    import os
    from django.conf import settings

    items = _all_items(tc, "/api/v2/images/")
    missing = [i["meta"]["download_url"] for i in items if not os.path.exists(os.path.join(settings.MEDIA_ROOT, i["meta"]["download_url"].replace(settings.MEDIA_URL, "", 1)))]
    return {"checked": len(items), "missing": missing}


@scenario("F-DATA-003", "page-urls-open")
def _(tc):
    pages = _all_items(tc, "/api/v2/pages/")
    out = {}
    for item in pages:
        path = urlparse(item["meta"]["html_url"]).path
        out[path] = tc.client.get(path).status_code
    return out


# ================================================================ GALLERY
@scenario("F-GALLERY-001", "gallery")
def _(tc):
    return s.gallery(tc.soup("/gallery/"))
