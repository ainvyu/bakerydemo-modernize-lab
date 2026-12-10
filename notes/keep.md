# 지킬 기능 체크리스트

올린 뒤에도 그대로여야 하는 기능이다. 한 줄은 「유저가 하는 일 → 보이는 결과」다. 4부에서 줄마다 기능 중심 테스트가 된다.
기대값은 2022년 원본(Wagtail 2.16.3 · Django 4.0.10 · Python 3.10.22)이 지금 실제로 내는 결과다. 아래 값은 원본 서버(`runserver 8040`)에서 읽은 것이다(2026-12-10).

확인 표시: 화면 = 원본 서버에서 직접 읽음 · 브라우저 = 브라우저로 동작을 확인함 · 코드 = 코드로만 확인함(화면 확인 필요) · 추측 = 직접 확인하지 못함

## 요청의 「유지할 기능」 여덟 줄

- 메뉴: 홈과 위 메뉴로 모든 화면에 간다. 좁은 화면에서는 ☰ 단추로 메뉴가 열린다
  - 위 메뉴: Breads · Locations · Blog · Gallery · Contact Us · About, 홈 (화면: `/` `/breads/` `/locations/` `/blog/` `/gallery/` `/about/` 모두 200)
  - 폭 420px에서 처음엔 메뉴가 접혀 있고(`collapse navbar-collapse`), ☰ 단추(`button.navbar-toggle`)를 누르면 펼쳐져 위 여섯 항목이 보인다 (브라우저)
- 블로그: 글 목록의 순서가 그대로이고, 태그를 누르면 그 태그의 글만 남는다
  - `/blog/` 글 6개, 순서: The Great Icelandic Baking Show → Desserts with Benefits → Bread and Circuses → The Joy of (Baking) Soda → The Greatest Thing Since Sliced Bread → Tracking Wild Yeast (화면)
  - 태그 주소는 `/blog/tags/<태그>`다(`/blog/?tag=` 아님): grain → icelandic-baking · joy-baking-soda / fermentation → icelandic-baking · wild-yeast (화면)
  - 목록에 보이는 태그: baking · dessert · fermentation · fire · grain · sandwich · soda · yeast (화면)
- 빵: 빵마다 원산지와 종류가 보인다
  - `/breads/` 빵 11개가 한 쪽에 모두 보인다(쪽당 12개, `breads/models.py:197`. `/api/v2/pages/?type=breads.BreadPage` total_count 11): Bolani(Afghanistan · Flatbread) · Black bread(Scandinavia · Rye bread) · Bhakri(India Pakistan · Unleavened Flatbread) · Bazin(Libya · Unleavened bread) · Bammy(Jamaica · Flatbread) · Baguette(France · Yeast bread) · Bagel(Polish/Ashkenazi Jewish · Yeast bread) · Arepa(South America (Northern) · Cornbread) · Appam(India (Kerala) Sri Lanka · Varies widely) · Anpan(Japan · Sweet bun) · Anadama(United States (New England) · Yeast bread). 표시 순서는 이름 역순이고 쪽 번호가 있다(화면)
- 매장: 영업시간과 영업 상태 문구가 보인다
  - `/locations/`에 6곳: Akranes · Hof · Höfn · Reykjavik · Selfoss · Vik (화면, 목록에 주소와 Map 링크)
  - Akranes 상세: 영업시간 MON 9 a.m. - 6 p.m. · TUES 9 a.m. - 8 p.m. · WED 6 a.m. - 6 p.m. · THUR 9 a.m. - 10 p.m. · FRI 9 a.m. - 6 p.m. · SAT 9 a.m. - 1 p.m. · SUN Closed (화면)
  - 영업 상태 문구는 지금 시각에 따라 달라진다. 닫혀 있을 때 「Sorry, this location is currently closed」(화면). 열려 있을 때의 문구는 코드(`locations/models.py:185` `is_open`)로만 안다 — 테스트에서 시각을 고정해 확인해야 한다 (추측)
- 검색: 검색하면 맞는 글 · 빵 · 매장이 나온다
  - `/search/?q=bread` → 「Search results」에 빵 Black bread, 글 Bread and Circuses · The Great Icelandic Baking Show · The Joy of (Baking) Soda · The Greatest Thing Since Sliced Bread (화면. 쪽당 10개로 나누는 것은 코드 `search/views.py:48`)
  - 원본에서는 Bagel도 함께 나왔지만(6건) Bagel의 색인 본문과 소개글에 `bread`가 없어 원본의 오탐이었다. 새 판은 Bagel을 빼고(5건), `breads`는 Arepa를 빼며(4→3건), API `?search=bread`도 5건이다. 사람이 새 결과를 받아들였다(`notes/decisions.md`).
- 문의: 문의를 보내면 감사 화면이 뜬다
  - `/contact-us/` 폼 입력: your_name · your_email · purpose · subject · body (화면). 보내면 감사 화면(`base/form_page_landing.html`)이 뜬다 (코드: `base/models.py` FormPage — 원본 DB를 바꾸지 않으려고 직접 보내 보지 않았다. 테스트 DB에서 확인해야 한다)
- 외부 연동 API: /api/v2/pages/ 응답의 항목 이름과 값이 그대로다
  - `/api/v2/pages/` → `meta.total_count` 30, 한 번에 20개, 항목 키 `id` · `meta` · `title`. 첫 항목: id 60, `meta.type` `base.HomePage`, slug `home`, `first_published_at` `2019-02-10T16:24:31.388000Z`, locale `en`, title `Welcome to the Wagtail Bakery!` (화면)
  - `meta.detail_url`과 `html_url`의 주소는 서버 주소가 아니라 사이트 설정의 `http://127.0.0.1:8000/…`로 나온다 (화면)
- 데이터: DB의 페이지와 이미지가 그대로다
  - 페이지 30개(`/api/v2/pages/` total_count), 이미지 37개(`/api/v2/images/` total_count), 문서 0개(`/api/v2/documents/`) (화면)

## 코드에서 찾아 더한 기능 (요청에 없던 것)

- 갤러리: `/gallery/`가 열린다 (화면 200). 이미지 목록이 보이는 것은 코드(`base/templatetags/gallery_tags.py`)로만 안다 (추측)
- 소개: `/about/`가 열린다 (화면 200)
- 사이트맵: `/sitemap.xml` (코드: `bakerydemo/urls.py:22`, 화면 확인 필요)
- 아이콘: 푸터의 GitHub 아이콘 등이 FontAwesome 글꼴로 보인다 (코드: `templates/includes/footer.html:9`, 화면 확인 필요)
- 외부 연동 API의 이미지 · 문서 주소 `/api/v2/images/` · `/api/v2/documents/`가 열린다 (화면)

## 아직 확인하지 못한 것

- 문의 폼을 실제로 보냈을 때의 감사 화면과 저장 결과
- 위 「열려 있을 때」의 영업 상태 문구, 갤러리 · 사이트맵 · 푸터 아이콘의 화면
- 블로그 글 상세, 빵 상세, 매장 상세의 나머지 화면 요소
