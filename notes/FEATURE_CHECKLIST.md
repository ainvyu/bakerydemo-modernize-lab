# 기능 체크리스트 — bakerydemo (2022-04-11 원본)

판을 올리기 전에 지킬 기능을 기능 ID 단위로 정리한 문서다. 이 체크리스트에서 4부의 기능 중심 테스트(`tests/`)가 나왔고, 기대값은 원본이 실제로 낸 출력이다(`tests/expected/`). 테스트와의 연결은 7절, 기능-코드-테스트 매핑은 `harness/mapping.json`이다.

- 근거: 저장소 코드, 원본 서버(`runserver 8040`)의 화면 · API 응답(2026-12-10), `notes/request.md` · `notes/keep.md` · `notes/gap.md`
- ID 규칙: `CLAUDE.md`의 「프로젝트 공통 컨벤션」(`F-{DOMAIN}-{NNN}`). 기능과 소스코드의 매핑: `harness/mapping.json`
- 분석 대상: 유저가 보는 화면과 외부 연동 API. 관리 화면(`/admin/`)은 범위 밖이다.
- 사용자 역할: **방문자**(로그인 없음)와 **외부 시스템**(API 호출) 둘뿐이다. 권한에 따라 달라지는 화면은 범위 안에 없다(관리 화면이 범위 밖이다).

### 표시법

| 표시 | 뜻 |
|---|---|
| 확인됨 | 원본 서버에서 값을 직접 읽었다 |
| 미확인 | 코드로만 알거나 값을 아직 못 읽었다. 기대값은 4부에서 원본 출력에서 꺼내야 한다 |
| 의심 버그 포함 | 원본의 동작이 버그로 보이지만 「지금 동작」으로 지킨다 |

## 1. 기능 목록 (35개)

| 기능 ID | 도메인 | 기능명 | 상태 |
|---|---|---|---|
| F-NAV-001 | NAV | 상단 메뉴로 화면 이동 | 확인됨 |
| F-NAV-002 | NAV | 좁은 화면에서 ☰ 단추로 메뉴 열기 | 확인됨 |
| F-NAV-003 | NAV | 푸터 문구 | 확인됨 |
| F-NAV-004 | NAV | 빵 · 블로그 상세의 빵부스러기(브레드크럼) | 확인됨 |
| F-PAGE-001 | PAGE | 홈 화면 구성 | 확인됨 |
| F-PAGE-002 | PAGE | 소개(표준) 페이지 | 확인됨 |
| F-PAGE-003 | PAGE | 없는 주소의 404 화면 | 확인됨 |
| F-PAGE-004 | PAGE | 사이트맵 | 확인됨 |
| F-BLOG-001 | BLOG | 블로그 목록의 글 순서 | 확인됨 |
| F-BLOG-002 | BLOG | 블로그 글 상세 | 확인됨 |
| F-BLOG-003 | BLOG | 태그를 누르면 그 태그의 글만 남는다 | 확인됨 |
| F-BLOG-004 | BLOG | 없는 태그는 목록으로 돌려 보내고 안내한다 | 확인됨 |
| F-BREAD-001 | BREAD | 빵 목록과 원산지 · 종류 | 확인됨 |
| F-BREAD-002 | BREAD | 빵 목록의 쪽 나누기(쪽당 12개) | 확인됨 |
| F-BREAD-003 | BREAD | 빵 상세 | 확인됨 |
| F-LOC-001 | LOC | 매장 목록 | 확인됨 |
| F-LOC-002 | LOC | 매장 상세의 영업시간 | 확인됨 |
| F-LOC-003 | LOC | 영업 상태 문구(지금 열었나 / 닫았나) | 의심 버그 포함 |
| F-LOC-004 | LOC | 매장 상세의 지도 좌표 | 의심 버그 포함 |
| F-SEARCH-001 | SEARCH | 검색하면 맞는 글 · 빵 · 매장이 나온다 | 확인됨 |
| F-SEARCH-002 | SEARCH | 결과가 없거나 검색어가 없을 때 | 확인됨 |
| F-SEARCH-003 | SEARCH | 검색 결과의 쪽 나누기(쪽당 10개) | 확인됨 |
| F-CONTACT-001 | CONTACT | 문의 폼 표시 | 확인됨 |
| F-CONTACT-002 | CONTACT | 문의를 보내면 감사 화면이 뜬다 | 확인됨 |
| F-CONTACT-003 | CONTACT | 필수 칸이 비면 오류를 보이고 저장하지 않는다 | 확인됨 |
| F-API-001 | API | 페이지 목록 API | 확인됨 |
| F-API-002 | API | 페이지 상세 API | 확인됨 |
| F-API-003 | API | 페이지 API의 필터 · 정렬 · 검색 · 쪽 | 확인됨 |
| F-API-004 | API | 이미지 API | 확인됨 |
| F-API-005 | API | 문서 API | 확인됨 |
| F-API-006 | API | API의 오류 응답 | 확인됨 |
| F-DATA-001 | DATA | DB의 페이지와 이미지 수 | 확인됨 |
| F-DATA-002 | DATA | 이미지 파일 보존 | 확인됨 |
| F-DATA-003 | DATA | 페이지 주소(URL)가 그대로다 | 확인됨 |
| F-GALLERY-001 | GALLERY | 갤러리 화면의 이미지 | 확인됨 |

도메인: `NAV`(메뉴 · 푸터 · 빵부스러기) · `PAGE`(홈 · 소개 · 404 · 사이트맵) · `BLOG`(블로그) · `BREAD`(빵) · `LOC`(매장) · `SEARCH`(검색) · `CONTACT`(문의) · `API`(외부 연동 API) · `DATA`(데이터 보존) · `GALLERY`(갤러리)

## 2. 데이터 구축 흐름 (공통)

모든 기능은 같은 네 단계로 데이터를 만든다. 4부에서 이 흐름이 Fixture · Factory · Parameterized로 바뀐다. 상세 기준은 `harness/TEST_STANDARDS.md`.

| 단계 | 하는 일 | 재사용하는 공통 데이터 |
|---|---|---|
| ① 초기 상태 | 빈 테스트 DB를 만들고 시각을 고정한다. 메일은 메모리 백엔드, 미디어는 임시 폴더 | 공통 Fixture(테스트 DB · 임시 미디어 · 시각 고정) |
| ② 사전 데이터 | 원본 서버와 같은 예제 데이터를 넣는다 | `bakerydemo/base/fixtures/bakerydemo.json`(페이지 30 · 이미지 37). 이미지 파일은 `bakerydemo/base/fixtures/media/`에 있다 |
| ③ 입력 데이터 | 기능별 입력(주소 · 쿼리 · 폼 값)을 표로 만든다. 경계 확인에 예제 데이터가 모자라면 Factory로 더 만든다 | 도메인별 Factory(빵 · 블로그 글 · 매장 영업시간 · 이미지 · 문의 값) |
| ④ 기대 결과 | 원본(태그 `legacy-start`, `.venv`)이 실제로 낸 출력을 `tests/expected/`에 쓴다 | 기대값 파일(이번에만 쓰고 이후 고치지 않는다) |

데이터 간 의존 관계:

- 페이지 트리(홈 → 빵 목록 → 빵 · 블로그 목록 → 글 · 매장 목록 → 매장 · 갤러리 · 소개 · 문의)가 먼저 있어야 모든 화면 · 메뉴 · API 기능이 성립한다.
- 블로그 글은 작성자(People) · 태그 · 이미지에 기댄다. 빵은 원산지(Country) · 종류(BreadType) · 재료에 기댄다. 매장은 요일별 영업시간(LocationOperatingHours)에 기댄다.
- 검색은 색인에 기댄다. 색인은 DB에 있어 테스트 DB에서는 사전 데이터를 넣은 뒤 색인을 만들어야 한다(방법은 4부에서 원본으로 확인한다).
- 문의는 FormPage와 FormField에 기대고, 제출 결과는 FormSubmission과 메일 백엔드로 확인한다.

## 3. 검증 커버리지 설계

한 기능이 갖는 검증 입력의 종류다. `●` = 설계에 있다 · `○` = 미확인이라 4부에서 확인한 뒤 넣는다 · `-` = 해당 없음.

| 기능 ID | 정상 | 경계 | 직전·직후 | 비정상 | 누락 | 권한 | 상태·데이터 |
|---|---|---|---|---|---|---|---|
| F-NAV-001 | ● | - | - | ● | - | - | ● |
| F-NAV-002 | ● | ● | - | - | - | - | ● |
| F-NAV-003 | ● | - | - | - | ● | - | - |
| F-NAV-004 | ● | - | - | ● | - | - | - |
| F-PAGE-001 | ● | - | - | - | ● | - | - |
| F-PAGE-002 | ● | - | - | - | - | - | - |
| F-PAGE-003 | ● | - | - | ● | - | - | ● |
| F-PAGE-004 | ● | - | - | - | - | - | - |
| F-BLOG-001 | ● | ● | - | - | - | - | ● |
| F-BLOG-002 | ● | - | - | - | ● | - | ● |
| F-BLOG-003 | ● | ● | - | ● | - | - | - |
| F-BLOG-004 | ● | - | - | ● | ● | - | - |
| F-BREAD-001 | ● | ● | ● | - | - | - | ● |
| F-BREAD-002 | ● | ● | ● | ● | ● | - | - |
| F-BREAD-003 | ● | - | - | - | ● | - | - |
| F-LOC-001 | ● | ● | - | - | - | - | - |
| F-LOC-002 | ● | ● | - | - | - | - | ● |
| F-LOC-003 | ● | ● | ● | ● | - | - | ● |
| F-LOC-004 | ● | - | - | - | ● | - | - |
| F-SEARCH-001 | ● | - | - | ● | ● | - | - |
| F-SEARCH-002 | ● | - | - | ● | ● | - | - |
| F-SEARCH-003 | ● | ● | ● | ● | - | - | - |
| F-CONTACT-001 | ● | - | - | - | - | - | - |
| F-CONTACT-002 | ● | ● | - | - | ● | - | ● |
| F-CONTACT-003 | - | ● | - | - | ● | - | - |
| F-API-001 | ● | ● | - | ● | - | - | - |
| F-API-002 | ● | - | - | ● | - | - | - |
| F-API-003 | ● | ● | - | ● | - | - | - |
| F-API-004 | ● | ● | - | ● | - | - | - |
| F-API-005 | - | ● | - | - | - | - | - |
| F-API-006 | ● | - | - | ● | - | - | - |
| F-DATA-001 | ● | - | - | - | - | - | - |
| F-DATA-002 | ● | - | - | - | ● | - | - |
| F-DATA-003 | ● | - | - | - | - | - | - |
| F-GALLERY-001 | ● | - | - | - | ● | - | - |

- **권한**은 모든 기능에서 해당 없음이다(로그인 · 역할 구분이 범위에 없다).
- **경계값이 필요한 기능**: F-BREAD-002(12 · 13) · F-SEARCH-003(10 · 11) · F-LOC-003(영업 시각 포함 경계) · F-API-001(limit) — 예제 데이터만으로는 못 보므로 Factory가 필요하다.

## 4. 기능별 체크리스트

### F-NAV-001 상단 메뉴로 화면 이동

| 항목 | 내용 |
|---|---|
| 목적 | 유저가 어느 화면에서든 위 메뉴로 주요 화면에 간다 |
| 사전 조건 | 예제 데이터가 있고 각 최상위 페이지의 「메뉴에 보이기」가 켜져 있다 |
| 입력 | 각 화면의 주소 · 메뉴 링크 클릭 |
| 실행 행동 | 홈에서 메뉴 항목을 차례로 누른다 |
| 기대 결과(원본) | 메뉴 항목 Breads · Locations · Blog · Gallery · Contact Us · About(홈은 로고/Home 링크)이 이 순서로 보이고, 누르면 `/breads/` `/locations/` `/blog/` `/gallery/` `/contact-us/` `/about/`이 200으로 열린다(원본 실측) |
| 필요한 데이터 | 예제 페이지 트리(`bakerydemo.json`)의 홈 아래 최상위 페이지 6개 |
| 검증 커버리지 | 정상: 여섯 항목 모두<br>상태: 메뉴에 보이기가 꺼진 페이지는 메뉴에 안 보인다(코드 `in_menu()`, 화면 미확인)<br>비정상: 없는 주소는 F-PAGE-003 |
| 예시와 선정 근거 | 입력 `/` → 기대 메뉴 6개와 링크 6개. 선정 근거: 메뉴 항목 수와 이름이 `navigation_tags.top_menu`로 결정되는 유일한 관측점 |
| 연계 기능 | F-NAV-002(같은 메뉴를 접어 보임) · F-PAGE-001 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` · `bakerydemo/templates/tags/top_menu.html` · `bakerydemo/templates/tags/top_menu_children.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 드롭다운(하위 메뉴)이 있는 항목이 있는지 화면에서 확인하지 못했다 |

### F-NAV-002 좁은 화면에서 ☰ 단추로 메뉴 열기

| 항목 | 내용 |
|---|---|
| 목적 | 모바일 폭에서 접혀 있는 메뉴를 ☰로 연다 |
| 사전 조건 | 브라우저 폭 767px 이하(원본 실측 420px) |
| 입력 | ☰ 단추(`button.navbar-toggle`) 클릭 |
| 실행 행동 | 폭을 좁혀 홈을 연 뒤 ☰를 누른다 |
| 기대 결과(원본) | 처음엔 `#main-navigation`이 `collapse navbar-collapse`로 접혀 있고(높이 0), 누르면 `navbar-collapse collapse in`으로 펼쳐져 여섯 항목이 보인다(브라우저 실측) |
| 필요한 데이터 | 예제 데이터. 뷰포트 크기 설정이 가능한 브라우저(Playwright 등)가 필요하다 |
| 검증 커버리지 | 정상: 접힘 → 클릭 → 펼침<br>경계: 폭 767px/768px에서 ☰ 단추가 보이는지(미확인)<br>상태: 펼친 뒤 다시 누르면 접힌다(미확인) |
| 예시와 선정 근거 | 입력 폭 420 → 기대 접힘, 클릭 후 펼침. 선정 근거: 지원 끝난 jQuery 1.12.4 · bootstrap.js 3.3.7에 기대는 유일한 동작(`gap.md`) |
| 연계 기능 | F-NAV-001 |
| 소스 | `bakerydemo/static/js/bootstrap.min.js` · `bakerydemo/static/js/jquery-1.12.4.min.js` · `bakerydemo/templates/base.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | JS 동작이라 Django 테스트 클라이언트로는 못 본다. 브라우저 테스트 도구 선택이 필요하다(결정 필요) |

### F-NAV-003 푸터 문구

| 항목 | 내용 |
|---|---|
| 목적 | 모든 화면 아래에 저작권과 문구가 보인다 |
| 사전 조건 | 예제 데이터의 FooterText 스니펫 |
| 입력 | 아무 화면 |
| 실행 행동 | 화면 아래를 본다 |
| 기대 결과(원본) | 「Copyright The Wagtail Bakery , 2019. All rights reserved. "If you read a lot you're well read / If you eat a lot you're well bread."」가 보인다(원본 실측). GitHub 아이콘 링크가 함께 있다(코드 `footer.html:9~11`) |
| 필요한 데이터 | FooterText 1건(`base/models.py` `FooterText`) |
| 검증 커버리지 | 정상: 문구 그대로<br>누락: FooterText가 없을 때의 화면(미확인) |
| 예시와 선정 근거 | 입력 `/` → 기대 위 문구. 선정 근거: 한 줄로 전체 화면 공통 템플릿을 확인 |
| 연계 기능 | F-PAGE-003(404 화면에도 푸터) |
| 소스 | `bakerydemo/base/models.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/base/include/footer_text.html` · `bakerydemo/templates/includes/footer.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | FontAwesome 아이콘이 글꼴로 그려지는지는 화면 확인이 필요하다 |

### F-NAV-004 빵 · 블로그 상세의 빵부스러기(브레드크럼)

| 항목 | 내용 |
|---|---|
| 목적 | 상세 화면에서 상위 화면 경로를 보인다 |
| 사전 조건 | 예제 페이지 트리 |
| 입력 | `/blog/wild-yeast/` 등 상세 주소 |
| 실행 행동 | 상세를 연다 |
| 기대 결과(원본) | 상세 화면 위에 상위 경로가 보인다: 블로그 글 「Home > Blog > Tracking Wild Yeast」, 빵 「Home > Breads > Bagel」, 매장 「Home > Locations > Akranes」(마지막 항목은 링크 없음). 홈에는 빵부스러기가 없다(원본 실측, T-NAV-004-FUNC-001) |
| 필요한 데이터 | 예제 데이터 |
| 검증 커버리지 | 정상: 블로그 · 빵 · 매장 상세<br>비정상: 홈에서는 안 보인다(미확인) |
| 예시와 선정 근거 | 입력 `/blog/wild-yeast/` → 기대 상위 경로 표시. 선정 근거: `breadcrumbs` 태그 하나로 결정 |
| 연계 기능 | F-BLOG-002 · F-BREAD-003 · F-LOC-002 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/tags/breadcrumbs.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | - |

### F-PAGE-001 홈 화면 구성

| 항목 | 내용 |
|---|---|
| 목적 | 홈에서 소개 문구와 대표 빵 · 블로그 등을 보여 준다 |
| 사전 조건 | 예제 데이터(홈 페이지 id 60) |
| 입력 | `/` |
| 실행 행동 | 홈을 연다 |
| 기대 결과(원본) | 제목 「Welcome to the Wagtail Bakery!」, 소개 「A sample site designed to demonstrate…」, 「Our most excellent bread」 구역, 「Breads」 대표 빵 목록(Anadama · Anpan · Appam · Arepa …)이 보인다(원본 실측, 200) |
| 필요한 데이터 | 홈 페이지와 대표 빵 연결(`HomePage` 필드) |
| 검증 커버리지 | 정상: 제목 · 소개 · 대표 빵<br>누락: 대표 빵이 비었을 때(미확인) |
| 예시와 선정 근거 | 입력 `/` → 기대 제목과 대표 빵 4개 이름. 선정 근거: 홈은 가장 많은 템플릿 조각을 모은다 |
| 연계 기능 | F-NAV-001 · F-BREAD-003 |
| 소스 | `bakerydemo/base/models.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/base/home_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 대표 빵의 개수와 정확한 순서는 더 확인해야 한다 |

### F-PAGE-002 소개(표준) 페이지

| 항목 | 내용 |
|---|---|
| 목적 | 정적 소개 글을 보여 준다 |
| 사전 조건 | 예제 데이터 |
| 입력 | `/about/` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | 제목 「About」, 본문 「Welcome to the Wagtail Demo Site! …」이 보인다(원본 실측, 200) |
| 필요한 데이터 | StandardPage 1건 |
| 검증 커버리지 | 정상: 제목 · 본문 시작 문장 |
| 예시와 선정 근거 | 입력 `/about/` → 기대 본문 첫 문장. 선정 근거: 본문 StreamField 렌더링이 판마다 같은지 보는 점 |
| 연계 기능 | F-DATA-001 |
| 소스 | `bakerydemo/base/blocks.py` · `bakerydemo/base/models.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/base/standard_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 본문 블록(제목 · 문단 · 이미지) 렌더링의 세부는 미확인 |

### F-PAGE-003 없는 주소의 404 화면

| 항목 | 내용 |
|---|---|
| 목적 | 없는 주소에 404 상태와 안내 화면을 낸다 |
| 사전 조건 | DEBUG=False(운영 설정)에서 사용자 정의 404 템플릿이 쓰인다. 개발 서버(DEBUG=True)에서는 Django 기본 404가 나올 수 있다 |
| 입력 | `/nonexistent/` |
| 실행 행동 | 없는 주소를 연다 |
| 기대 결과(원본) | 상태 404, 본문 「Page not found / Sorry, this page could not be found.」(테스트 DB의 DEBUG=False에서 원본 실측). 푸터도 그대로 보인다 |
| 필요한 데이터 | 없음 |
| 검증 커버리지 | 비정상: 없는 주소<br>상태: DEBUG 설정에 따라 화면이 달라진다(미확인) |
| 예시와 선정 근거 | 입력 `/nonexistent/` → 기대 404. 선정 근거: 상태 코드는 판이 바뀌어도 같아야 한다 |
| 연계 기능 | F-NAV-003 |
| 소스 | `bakerydemo/templates/404.html` · `bakerydemo/urls.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 개발 서버(DEBUG=True)에서는 Django 기본 404가 나올 수 있어 테스트는 DEBUG=False로 지킨다 |

### F-PAGE-004 사이트맵

| 항목 | 내용 |
|---|---|
| 목적 | 검색 엔진용 `/sitemap.xml`을 낸다 |
| 사전 조건 | 예제 데이터 |
| 입력 | `/sitemap.xml` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | `application/xml` 200, 루트 `urlset`, 주소 30개(홈 · 소개 · 블로그 7 · 빵 12 · 문의 · 갤러리 · 매장 7), 호스트는 사이트 레코드의 `127.0.0.1:8000`(원본 실측) |
| 필요한 데이터 | 예제 데이터 |
| 검증 커버리지 | 정상: 200과 XML 형식 |
| 예시와 선정 근거 | 입력 `/sitemap.xml` → 기대 200, 루트 `urlset`. 선정 근거: Wagtail 사이트맵 앱 의존 |
| 연계 기능 | F-DATA-001 |
| 소스 | `bakerydemo/settings/base.py` · `bakerydemo/urls.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 주소의 호스트가 요청 주소가 아니라 사이트 레코드의 값이다(S6) |

### F-BLOG-001 블로그 목록의 글 순서

| 항목 | 내용 |
|---|---|
| 목적 | 최신 글이 위에 오도록 6개 글을 보인다 |
| 사전 조건 | BlogIndexPage와 글 6개(예제 데이터) |
| 입력 | `/blog/` |
| 실행 행동 | 블로그를 연다 |
| 기대 결과(원본) | 글 6개가 이 순서로 보인다: The Great Icelandic Baking Show → Desserts with Benefits → Bread and Circuses → The Joy of (Baking) Soda → The Greatest Thing Since Sliced Bread → Tracking Wild Yeast(원본 실측). 정렬은 `-date_published`(코드 `blog/models.py:173`) |
| 필요한 데이터 | 글 6개 각각의 `date_published`가 모두 다르다(순서가 결정적) |
| 검증 커버리지 | 정상: 6개 순서<br>경계: 같은 날짜의 글 두 개일 때의 순서(미확인, 예제 데이터에는 없음)<br>상태: 비공개(live=False) 글은 안 보인다(코드 `.live()`) |
| 예시와 선정 근거 | 입력 `/blog/` → 기대 위 순서. 선정 근거: 요청의 「글 목록의 순서가 그대로」 |
| 연계 기능 | F-BLOG-003 · F-DATA-001 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/blog/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/blog/blog_index_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 날짜가 같을 때의 정렬은 정해져 있지 않아 새 판에서 바뀔 수 있다 |

### F-BLOG-002 블로그 글 상세

| 항목 | 내용 |
|---|---|
| 목적 | 글의 제목 · 부제 · 작성자 · 날짜 · 본문 · 태그를 보인다 |
| 사전 조건 | 예제 글(wild-yeast)과 작성자(People) · 태그 |
| 입력 | `/blog/wild-yeast/` |
| 실행 행동 | 글을 연다 |
| 기대 결과(원본) | 제목 「Tracking Wild Yeast」, 부제 「The art of cultivating yeast」, 소개 문단, 작성자 「Roberta Johnson」, 날짜 「Jan. 12, 2019」, 본문 「Yeasts are eukaryotic, single-celled microorganisms…」, 태그 fermentation · yeast가 보인다(원본 실측) |
| 필요한 데이터 | BlogPage 1건 + BlogPeopleRelationship(작성자) + 태그 2개 |
| 검증 커버리지 | 정상: wild-yeast<br>누락: 작성자 없는 글(미확인)<br>상태: 태그 없는 글(미확인) |
| 예시와 선정 근거 | 입력 `/blog/wild-yeast/` → 기대 위 값. 선정 근거: 한 화면에 모델 4개(글 · 사람 · 태그 · 본문 블록)가 만난다 |
| 연계 기능 | F-BLOG-003(태그 링크) · F-NAV-004 |
| 소스 | `bakerydemo/base/blocks.py` · `bakerydemo/base/models.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/blog/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/blog/blog_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 날짜 표기(Jan. 12, 2019)는 로케일에 기대 — Django 6에서 `USE_L10N` 제거 영향 가능(추측) |

### F-BLOG-003 태그를 누르면 그 태그의 글만 남는다

| 항목 | 내용 |
|---|---|
| 목적 | 태그별 글 목록을 보여 준다 |
| 사전 조건 | 태그 8개와 글 6개 연결(예제 데이터) |
| 입력 | `/blog/tags/<태그>/` (목록 · 상세의 태그 링크) |
| 실행 행동 | 태그 링크를 누른다 |
| 기대 결과(원본) | 태그별 글: baking → Sliced Bread / dessert → Desserts with Benefits / fermentation → Wild Yeast · Icelandic Baking / fire → Bread and Circuses / grain → Icelandic Baking · Joy of Soda / sandwich → Sliced Bread / soda → Joy of Soda / yeast → Wild Yeast · Bread and Circuses · Joy of Soda(원본 실측, 주소 `/blog/tags/<태그>/`). `?tag=` 쿼리는 효과 없이 6개가 모두 나온다 |
| 필요한 데이터 | 태그 8개: baking · dessert · fermentation · fire · grain · sandwich · soda · yeast, 글-태그 연결 |
| 검증 커버리지 | 정상: grain · fermentation<br>경계: 글이 하나뿐인 태그(예: sandwich — 글 수 미확인) · 모든 글을 가진 태그(없음)<br>비정상: 쿼리 `?tag=`(효과 없음 — 원본 버그가 아니라 설계, 목록 전체가 나온다) |
| 예시와 선정 근거 | 입력 `/blog/tags/grain/` → 기대 2글. 선정 근거: 요청의 「태그를 누르면 그 태그의 글만 남는다」 · django-taggit이 2.1→5.x로 오른다 |
| 연계 기능 | F-BLOG-001 · F-BLOG-004 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/blog/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/blog/blog_index_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 없음 — 여덟 태그 모두 원본에서 확인했다 |

### F-BLOG-004 없는 태그는 목록으로 돌려 보내고 안내한다

| 항목 | 내용 |
|---|---|
| 목적 | 잘못된 태그 주소를 안전하게 처리한다 |
| 사전 조건 | 없는 태그 이름 |
| 입력 | `/blog/tags/nonexistent` |
| 실행 행동 | 없는 태그를 연다 |
| 기대 결과(원본) | `/blog/tags/nonexistent` → 301 `/blog/tags/nonexistent/` → 302 `/blog/` → 200, 목록에 안내 「There are no blog posts tagged with "nonexistent"」와 글 6개가 보인다. `/blog/tags/`는 302로 `/blog/`(원본 실측) |
| 필요한 데이터 | 없는 태그 슬러그 |
| 검증 커버리지 | 비정상: 없는 태그<br>누락: 태그 없이 `/blog/tags/`(원본 실측 302 → `/blog/`) |
| 예시와 선정 근거 | 입력 `/blog/tags/nonexistent` → 기대 301 → 목록 + 안내. 선정 근거: 라우팅과 메시지 프레임워크 의존 |
| 연계 기능 | F-BLOG-003 |
| 소스 | `bakerydemo/blog/models.py` · `bakerydemo/templates/includes/messages.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | - |

### F-BREAD-001 빵 목록과 원산지 · 종류

| 항목 | 내용 |
|---|---|
| 목적 | 빵 11개를 이름과 함께 원산지 · 종류와 보인다 |
| 사전 조건 | BreadsIndexPage와 빵 11개(예제 데이터) |
| 입력 | `/breads/` |
| 실행 행동 | 빵 목록을 연다 |
| 기대 결과(원본) | 11개가 한 쪽에 보이고, 빵마다 원산지(Origin)와 종류(Type)가 붙는다: Bolani(Afghanistan · Flatbread) · Black bread(Scandinavia · Rye bread) · Bhakri(India Pakistan · Unleavened Flatbread) · Bazin(Libya · Unleavened bread) · Bammy(Jamaica · Flatbread) · Baguette(France · Yeast bread) · Bagel(Polish/Ashkenazi Jewish · Yeast bread) · Arepa(South America (Northern) · Cornbread) · Appam(India (Kerala) Sri Lanka · Varies widely) · Anpan(Japan · Sweet bun) · Anadama(United States (New England) · Yeast bread). 이 순서(코드: `-first_published_at`) |
| 필요한 데이터 | 빵 11개와 Country · BreadType(예제 데이터) |
| 검증 커버리지 | 정상: 11개 값<br>경계: 쪽당 12개이므로 11개는 12 직전(F-BREAD-002에서 12 · 13)<br>상태: 비공개 빵은 안 보인다(코드) |
| 예시와 선정 근거 | 입력 `/breads/` → 기대 11행. 선정 근거: 요청의 「빵마다 원산지와 종류가 보인다」 |
| 연계 기능 | F-BREAD-002 · F-BREAD-003 · F-SEARCH-001 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/breads/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/breads/breads_index_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 순서가 `first_published_at` 같은 값일 때 정해져 있지 않다(예제는 이름 역순처럼 보인다) |

### F-BREAD-002 빵 목록의 쪽 나누기(쪽당 12개)

| 항목 | 내용 |
|---|---|
| 목적 | 빵이 12개를 넘으면 쪽으로 나눈다 |
| 사전 조건 | 빵 N개(예제는 11개라 한 쪽뿐) |
| 입력 | `/breads/?page=n` |
| 실행 행동 | 쪽 번호를 바꿔 연다 |
| 기대 결과(원본) | 한 쪽 12개. 빵 11개 → 1쪽 11개, 12개 → 1쪽 12개(쪽 이동 없음), 13개 → 1쪽 12개 + 2쪽 1개. 쪽 표시는 「previous / 1 (current) / next」, 2쪽이 있으면 「1 / 2」가 더 붙는다. `?page=abc` → 1쪽, `?page=99` → 마지막 쪽(원본 실측, 15개 케이스) |
| 필요한 데이터 | 빵 11개(예제) + 경계 확인용 빵 12개 · 13개를 만드는 팩토리 |
| 검증 커버리지 | 경계 직전: 11개 → 1쪽<br>경계: 12개 → 1쪽만<br>경계 직후: 13개 → 2쪽에 1개<br>비정상: `?page=abc` → 1쪽, `?page=99` → 마지막 쪽<br>누락: page 없음 → 1쪽 |
| 예시와 선정 근거 | 입력 빵 13개 + `?page=2` → 기대 1개. 선정 근거: 한 칸 어긋나는 조건(12 vs 13)을 잡는다 |
| 연계 기능 | F-BREAD-001 |
| 소스 | `bakerydemo/breads/models.py` · `bakerydemo/templates/includes/pagination.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 목록 쪽 표시의 「previous」 · 「next」는 쪽이 하나여도 보인다(원본 그대로) |

### F-BREAD-003 빵 상세

| 항목 | 내용 |
|---|---|
| 목적 | 빵의 이름 · 소개 · 원산지 · 종류를 보인다 |
| 사전 조건 | 예제 빵(bagel) |
| 입력 | `/breads/bagel/` |
| 실행 행동 | 빵을 연다 |
| 기대 결과(원본) | 제목 Bagel, 소개 「Though the origins of bagels are somewhat obscure…」, Origin 「Polish/Ashkenazi Jewish」, Type 「Yeast bread」가 보인다(원본 실측) |
| 필요한 데이터 | BreadPage + Country(원산지 하나, 제목에 「India Pakistan」처럼 여러 나라가 한 줄로 들어 있다) + BreadType + 재료(BreadIngredient) |
| 검증 커버리지 | 정상: bagel · bhakri · appam-hoppers · black-bread<br>누락: 재료가 화면에 보이는지는 원본에서 확인되지 않았다(보이지 않는 것으로 보인다) |
| 예시와 선정 근거 | 입력 `/breads/bhakri/` → 기대 Origin 「India Pakistan」. 선정 근거: 원산지는 단일 FK(Country.title)이고 여러 나라는 한 제목 글자다 |
| 연계 기능 | F-BREAD-001 · F-NAV-004 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/breads/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/breads/bread_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 없음 |

### F-LOC-001 매장 목록

| 항목 | 내용 |
|---|---|
| 목적 | 매장 6곳을 주소와 함께 보인다 |
| 사전 조건 | LocationsIndexPage와 매장 6곳 |
| 입력 | `/locations/` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | Akranes · Hof · Höfn · Reykjavik · Selfoss · Vik 여섯 곳과 주소가 보인다. 예: Akranes 「Skagabraut 43, 300 Akranes, Iceland」(원본 실측). 정렬은 코드 `locations/models.py:117`의 `order_by` |
| 필요한 데이터 | 매장 6곳 |
| 검증 커버리지 | 정상: 여섯 곳과 주소<br>경계: 이름에 비ASCII 문자(Höfn)가 있다 |
| 예시와 선정 근거 | 입력 `/locations/` → 기대 6곳. 선정 근거: 요청의 「매장」 |
| 연계 기능 | F-LOC-002 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/locations/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` · `bakerydemo/templates/locations/locations_index_page.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 목록 순서의 정확한 기준은 코드 `order_by` 인자를 더 읽어야 한다(미확인) |

### F-LOC-002 매장 상세의 영업시간

| 항목 | 내용 |
|---|---|
| 목적 | 요일별 영업시간을 보인다 |
| 사전 조건 | Akranes와 요일별 OperatingHours 7건 |
| 입력 | `/locations/akranes/` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | MON 9 a.m. - 6 p.m. · TUES 9 a.m. - 8 p.m. · WED 6 a.m. - 6 p.m. · THUR 9 a.m. - 10 p.m. · FRI 9 a.m. - 6 p.m. · SAT 9 a.m. - 1 p.m. · SUN Closed(원본 실측) |
| 필요한 데이터 | LocationOperatingHours 7건(요일 코드 MON…SUN, 열고 닫는 시각, closed 플래그) |
| 검증 커버리지 | 정상: 일곱 요일<br>경계: 정오 · 자정 표기(12 p.m. / midnight)가 있는 매장(미확인)<br>상태: closed=True인 날(SUN) |
| 예시와 선정 근거 | 입력 `/locations/akranes/` → 기대 7줄. 선정 근거: 시각 표기가 Django 포매팅에 기대 판이 바뀌면 달라질 수 있다 |
| 연계 기능 | F-LOC-003 |
| 소스 | `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/locations/models.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` · `bakerydemo/templates/locations/location_page.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 다른 다섯 매장의 영업시간은 확인하지 않았다 |

### F-LOC-003 영업 상태 문구(지금 열었나 / 닫았나)

| 항목 | 내용 |
|---|---|
| 목적 | 지금 시각에 따라 열림 · 닫힘 문구를 보인다 |
| 사전 조건 | 서버 시각(naive `datetime.now()`)이 고정되어 있다 |
| 입력 | 서버의 현재 요일 · 시각 |
| 실행 행동 | 매장 상세를 연다 |
| 기대 결과(원본) | `is_open()`이 참이면 「This location is currently open」, 아니면 「Sorry, this location is currently closed」. Akranes(WED 6 a.m.~6 p.m., MON 9 a.m.~6 p.m., SUN Closed)로 시각을 고정해 확인: WED 12:00 · 06:00 · 18:00 열림 / 05:59 · 18:01 닫힘 / SUN 12:00 닫힘 / MON 09:00 열림 · 08:59 닫힘 — 열고 닫는 시각 모두 포함 경계(원본 실측) |
| 필요한 데이터 | Akranes 영업시간 + 고정 시각. `datetime.now()`를 직접 부르므로 `django.utils.timezone.now` 고정으로는 안 고정된다 — `bakerydemo.locations.models.datetime`을 바꿔야 한다 |
| 검증 커버리지 | 정상: 수요일 12:00(WED 6 a.m.~6 p.m.) → 열림<br>경계: 정확히 6:00 · 18:00(`lte`/`gte` 포함) → 열림<br>경계 직후: 5:59 · 18:01 → 닫힘<br>상태: 일요일(SUN Closed) → 닫힘<br>비정상: 영업 정보가 없는 요일 |
| 예시와 선정 근거 | 입력 수요일 06:00 → 기대 열림 / 05:59 → 닫힘. 선정 근거: 포함 경계(`lte`/`gte`)의 한 칸 어긋남을 잡는다 |
| 연계 기능 | F-LOC-002 |
| 소스 | `bakerydemo/locations/models.py` · `bakerydemo/templates/locations/location_page.html` |
| 확인 상태 | 의심 버그 포함 |
| 의심 · 미확인 사항 | naive 시각이라 서버 시간대에 따라 결과가 달라진다 — 원본의 의심스러운 설계(버그로 보이지만 지킨다). 열린 상태의 문구는 시각을 고정해 원본에서 꺼내야 한다 |

### F-LOC-004 매장 상세의 지도 좌표

| 항목 | 내용 |
|---|---|
| 목적 | 위도 · 경도로 지도를 그린다 |
| 사전 조건 | lat_long 값이 있는 매장 |
| 입력 | `/locations/akranes/` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | Akranes 상세의 지도 스크립트에 `lat: 64.3214253`, `lng: -22.0674947`이 들어가고, 목록의 지도 링크는 `https://google.com/maps/?q=<위도>,<경도>`(원본 실측). DB의 lat_long이 비면(폼 검증은 빈 값을 막는다) 상세가 500이다(IndexError, 원본 실측) |
| 필요한 데이터 | lat_long 「위도,경도」 문자열 |
| 검증 커버리지 | 정상: 값 있음<br>누락: lat_long이 비었을 때 `split(',')[1]`에서 IndexError(코드, 의심 버그, 예제 데이터에는 없음) |
| 예시와 선정 근거 | 입력 `/locations/akranes/` → 기대 200과 좌표 값. 선정 근거: 코드에서만 아는 동작 |
| 연계 기능 | F-LOC-002 |
| 소스 | `bakerydemo/locations/models.py` · `bakerydemo/settings/base.py` · `bakerydemo/templates/locations/location_page.html` |
| 확인 상태 | 의심 버그 포함 |
| 의심 · 미확인 사항 | 빈 lat_long은 폼 검증이 막으므로 DB가 깨진 경우에만 생긴다(S2) |

### F-SEARCH-001 검색하면 맞는 글 · 빵 · 매장이 나온다

| 항목 | 내용 |
|---|---|
| 목적 | 낱말로 글 · 빵 · 매장을 찾는다 |
| 사전 조건 | 예제 데이터와 DB 검색 백엔드(`WAGTAILSEARCH_BACKENDS`) |
| 입력 | `/search/?q=bread` |
| 실행 행동 | 검색한다 |
| 기대 결과(원본) | 「Search results」에 빵 Black bread, 글 Bread and Circuses · The Great Icelandic Baking Show · The Joy of (Baking) Soda · The Greatest Thing Since Sliced Bread 다섯이 나온다(올린 뒤 기대값). 원본은 오탐 Bagel을 더해 여섯이었다(원본 실측). **[올린 뒤 변경 — 원본의 오탐이어서 새 엔진 결과를 받아들였다, `notes/decisions.md` 2026-12-10 「검색 차이」]**. 매장은 이 낱말에 맞는 것이 없다 |
| 필요한 데이터 | 검색 색인이 만들어진 예제 DB(색인은 DB 안에 있어, 테스트 DB에서는 색인을 만들어야 한다) |
| 검증 커버리지 | 정상: bread → 5건(원본 6건)<br>누락: 매장만 맞는 낱말(예: 매장 주소 낱말, 미확인)<br>비정상: 대소문자 · 복수형(Breads) 차이(미확인) |
| 예시와 선정 근거 | 입력 `q=bread` → 기대 5건(원본 6건). 선정 근거: 요청의 「검색하면 맞는 글 · 빵 · 매장이 나온다」 · 검색이 `modelsearch`로 분리된다 |
| 연계 기능 | F-SEARCH-002 · F-SEARCH-003 · F-BLOG-001 · F-BREAD-001 |
| 소스 | `bakerydemo/blog/models.py` · `bakerydemo/breads/models.py` · `bakerydemo/locations/models.py` · `bakerydemo/search/views.py` · `bakerydemo/settings/base.py` · `bakerydemo/templates/search/search_results.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 결과 순서는 DB 백엔드 점수에 달려 새 판에서 바뀔 수 있다(순서까지 지킬지 정해야 한다) |

### F-SEARCH-002 결과가 없거나 검색어가 없을 때

| 항목 | 내용 |
|---|---|
| 목적 | 빈 검색을 안전하게 처리한다 |
| 사전 조건 | 예제 데이터 |
| 입력 | `/search/` · `/search/?q=` · `/search/?q=zzzz` |
| 실행 행동 | 검색어 없이/없는 낱말로 연다 |
| 기대 결과(원본) | 검색어 없음 · 빈 q → 「Search results」 + 「You didn’t search for anything!」, 맞는 것이 없는 낱말 → 「Search results」 + 「No results found」, 결과 0건(원본 실측) |
| 필요한 데이터 | 예제 데이터 |
| 검증 커버리지 | 누락: q 없음 · 빈 문자열<br>비정상: 맞는 것이 없는 낱말 |
| 예시와 선정 근거 | 입력 `q=zzzz` → 기대 0건. 선정 근거: 분기 두 갈래(q 있음/없음) |
| 연계 기능 | F-SEARCH-001 |
| 소스 | `bakerydemo/search/views.py` · `bakerydemo/templates/search/search_results.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | - |

### F-SEARCH-003 검색 결과의 쪽 나누기(쪽당 10개)

| 항목 | 내용 |
|---|---|
| 목적 | 10개가 넘으면 쪽을 나눈다 |
| 사전 조건 | 맞는 결과가 N건 |
| 입력 | `/search/?q=…&page=n` |
| 실행 행동 | 쪽 번호를 바꿔 연다 |
| 기대 결과(원본) | 9건 → 1쪽 9건, 10건 → 1쪽 10건, 11건 → 1쪽 10건 + `page=2`에서 1건. `page=abc` → 1쪽, `page=99` → 마지막 쪽. 검색 결과 화면에는 쪽 이동 링크가 없다(템플릿에 쪽 표시가 없다, 원본 실측) |
| 필요한 데이터 | 경계 확인용으로 맞는 글 10개 · 11개를 만드는 팩토리 |
| 검증 커버리지 | 경계 직전: 9건 → 1쪽<br>경계: 10건 → 1쪽만<br>경계 직후: 11건 → 2쪽에 1건<br>비정상: `page=abc` · 범위 밖 |
| 예시와 선정 근거 | 입력 결과 11건 + `page=2` → 기대 1건. 선정 근거: 한 칸 어긋남(10 vs 11) |
| 연계 기능 | F-SEARCH-001 |
| 소스 | `bakerydemo/search/views.py` · `bakerydemo/templates/includes/pagination.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 쪽 나누기는 코드에 있지만 화면에 쪽 링크가 없어 유저가 2쪽에 갈 수 없다(S8). 원본의 결함이지만 지킨다 |

### F-CONTACT-001 문의 폼 표시

| 항목 | 내용 |
|---|---|
| 목적 | 문의 입력 폼을 보인다 |
| 사전 조건 | FormPage와 필드 정의(예제 데이터) |
| 입력 | `/contact-us/` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | 안내 글(「We'd love to hear from you! …」)과 입력 칸이 보인다: your_name · your_email · purpose · subject(필수 `*`) · body(원본 실측, 200) |
| 필요한 데이터 | FormPage 1건 + FormField 5건 |
| 검증 커버리지 | 정상: 다섯 칸과 필수 표시 |
| 예시와 선정 근거 | 입력 `/contact-us/` → 기대 칸 5개. 선정 근거: 폼 필드가 DB(FormField)에서 만들어진다 |
| 연계 기능 | F-CONTACT-002 · F-CONTACT-003 |
| 소스 | `bakerydemo/base/models.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/base/form_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 필수 칸이 어느 것인지(subject 외)는 확인하지 못했다 |

### F-CONTACT-002 문의를 보내면 감사 화면이 뜬다

| 항목 | 내용 |
|---|---|
| 목적 | 정상 제출을 저장하고 감사 화면을 보인다 |
| 사전 조건 | 테스트에서는 메일 백엔드를 메모리로 바꾼다(`django.core.mail.outbox`) |
| 입력 | 필수 칸을 모두 채운 POST |
| 실행 행동 | 폼을 보낸다 |
| 기대 결과(원본) | POST 200, 본문 「Contact Us Thanks! We've received your message and will get back to you shortly.」, 제출 1건 증가, 메일 1통(제목 「Contact message from Wagtail Demo site」). 이메일 최소 형식 `a@b.co` · 목적 Question도 같다(원본 실측) |
| 필요한 데이터 | 필수 칸 값(이름 · 이메일 · 목적 · 제목 · 본문). 저장 수 확인용 빈 DB |
| 검증 커버리지 | 정상: 모두 입력<br>경계: 이메일 형식(`a@b`)<br>누락: 필수 칸 비움(F-CONTACT-003)<br>데이터 상태: 제출 저장 수 0 → 1 |
| 예시와 선정 근거 | 입력 위 값 → 기대 감사 화면 + FormSubmission 1건 + 메일 1통. 선정 근거: 요청의 「문의를 보내면 감사 화면이 뜬다」 · `wagtail.contrib.forms`가 판마다 크게 바뀐다 |
| 연계 기능 | F-CONTACT-001 |
| 소스 | `bakerydemo/base/models.py` · `bakerydemo/settings/base.py` · `bakerydemo/templates/base/form_page_landing.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | - |

### F-CONTACT-003 필수 칸이 비면 오류를 보이고 저장하지 않는다

| 항목 | 내용 |
|---|---|
| 목적 | 잘못된 입력을 막는다 |
| 사전 조건 | 빈 DB |
| 입력 | 필수 칸이 빈 POST |
| 실행 행동 | 폼을 보낸다 |
| 기대 결과(원본) | subject · your_name · your_email · body가 비면(또는 subject가 공백만) 200으로 폼을 다시 보이고 제출 0건 · 메일 0통이다. 「This field is required.」 문구는 subject에만 보이고 나머지 칸에는 보이지 않는다(원본 실측) |
| 필요한 데이터 | 필수 칸 하나씩 비운 입력들(Parameterized) |
| 검증 커버리지 | 누락: subject · your_name 등 칸별<br>경계: 공백만 입력 |
| 예시와 선정 근거 | 입력 subject 비움 → 기대 오류 표시, 저장 0건. 선정 근거: 칸마다 같은 흐름이라 Parameterized로 늘린다 |
| 연계 기능 | F-CONTACT-002 |
| 소스 | `bakerydemo/base/models.py` · `bakerydemo/templates/base/form_page.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 오류 문구가 subject에만 나온다(S9). 원본 템플릿의 결함으로 보이며 지킨다 |

### F-API-001 페이지 목록 API

| 항목 | 내용 |
|---|---|
| 목적 | 외부 시스템이 JSON으로 페이지 목록을 읽는다 |
| 사전 조건 | 예제 데이터. 사이트 호스트 설정(`127.0.0.1:8000`) |
| 입력 | `GET /api/v2/pages/` |
| 실행 행동 | 요청한다 |
| 기대 결과(원본) | `meta.total_count` 30, `items` 20개, 항목 키 `id` · `meta` · `title`, 첫 항목 id 60(HomePage). `limit` 1 · 20은 200, 21 이상은 400 「limit cannot be higher than 20」, `limit=abc`는 400 「limit must be a positive integer」(원본 실측) |
| 필요한 데이터 | 예제 페이지 30개, 사이트 레코드의 호스트 · 포트 |
| 검증 커버리지 | 정상: 기본 목록<br>경계: `limit=1` · `limit=20` · `limit=21`(최대 한도는 설정, 미확인)<br>비정상: `limit=abc`(미확인) |
| 예시와 선정 근거 | 입력 `/api/v2/pages/` → 기대 total_count 30, 첫 항목 id 60. 선정 근거: 요청의 「/api/v2/pages/ 응답의 항목 이름과 값이 그대로」 · DRF가 3.15 → 3.18로 오른다 |
| 연계 기능 | F-API-002 · F-API-003 · F-DATA-001 |
| 소스 | `bakerydemo/api.py` · `bakerydemo/settings/base.py` · `bakerydemo/urls.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | `detail_url`의 주소가 요청 호스트가 아니라 사이트 설정에서 나온다 — 원본 동작으로 지킨다 |

### F-API-002 페이지 상세 API

| 항목 | 내용 |
|---|---|
| 목적 | 페이지 하나의 상세를 읽는다 |
| 사전 조건 | 홈 페이지 id 60 |
| 입력 | `GET /api/v2/pages/60/` |
| 실행 행동 | 요청한다 |
| 기대 결과(원본) | 키 `id` · `meta` · `title`. `meta`: `type` `base.HomePage` · `detail_url` · `html_url` · `slug` `home` · `show_in_menus` false · `seo_title` `Home` · `search_description` 빈 문자열 · `first_published_at` · `alias_of` null · `parent` null · `locale` `en`(원본 실측) |
| 필요한 데이터 | 홈 페이지 |
| 검증 커버리지 | 정상: id 60<br>비정상: 없는 id(404, 아래 F-API-006) |
| 예시와 선정 근거 | 입력 `/api/v2/pages/60/` → 기대 위 JSON. 선정 근거: 새 판은 `meta`에 키를 더하거나 뺄 수 있다(외부 시스템 호환) |
| 연계 기능 | F-API-001 |
| 소스 | `bakerydemo/api.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 새 판이 키를 더하면 「그대로」 기준을 어떻게 볼지 정해야 한다(예: 더하는 것은 허용) |

### F-API-003 페이지 API의 필터 · 정렬 · 검색 · 쪽

| 항목 | 내용 |
|---|---|
| 목적 | 유형 · 검색어 · 정렬 · 쪽으로 목록을 좁힌다 |
| 사전 조건 | 예제 데이터 |
| 입력 | `?type=breads.BreadPage` · `?search=bread` · `?order=title` · `?limit=3` |
| 실행 행동 | 각 쿼리로 요청한다 |
| 기대 결과(원본) | `type=breads.BreadPage` → total_count 11. `search=bread` → total_count 5(올린 뒤 기대값, 순서도 바뀜. 원본은 6건: Bagel · Black bread · Bread and Circuses · The Great Icelandic Baking Show · The Joy of (Baking) Soda · The Greatest Thing Since Sliced Bread). `type=breads.BreadPage&limit=3&order=title` → Anadama · Anpan · Appam. `type=blog.BlogPage` → 6건, 순서 Tracking Wild Yeast → Bread and Circuses → The Great Icelandic Baking Show → The Joy of (Baking) Soda → The Greatest Thing Since Sliced Bread → Desserts with Benefits(`/blog/`의 날짜순과 다르다)(원본 실측) |
| 필요한 데이터 | 예제 데이터. 검색 색인 |
| 검증 커버리지 | 정상: 위 네 쿼리<br>경계: `limit`의 상한 · `offset`(미확인)<br>비정상: 알 수 없는 type(미확인) |
| 예시와 선정 근거 | 입력 `?type=breads.BreadPage` → 기대 11. 선정 근거: 외부 시스템이 가장 많이 쓰는 질의 |
| 연계 기능 | F-API-001 · F-SEARCH-001 |
| 소스 | `bakerydemo/api.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 기본 정렬이 무엇인지(id? 트리?)는 코드 · 판에 달려 있다 |

### F-API-004 이미지 API

| 항목 | 내용 |
|---|---|
| 목적 | 이미지 목록과 항목을 읽는다 |
| 사전 조건 | 이미지 37개 |
| 입력 | `GET /api/v2/images/` |
| 실행 행동 | 요청한다 |
| 기대 결과(원본) | `meta.total_count` 37. 첫 항목은 id 8, `meta.type` `wagtailimages.Image`, `detail_url` `http://127.0.0.1:8000/api/v2/images/8/`, `tags` 빈 목록, `download_url` `/media/original_images/roberta_johnson.jpeg`, title `Roberta Johnson`(원본 실측). `/api/v2/images/1/`은 404(id 1이 없다) |
| 필요한 데이터 | 이미지 37개와 `bakerydemo/media/original_images/` 파일 |
| 검증 커버리지 | 정상: 목록<br>비정상: 없는 id → 404<br>경계: 첫 id가 1이 아니다 |
| 예시와 선정 근거 | 입력 `/api/v2/images/` → 기대 37 · 첫 항목 id 8. 선정 근거: Pillow가 9.5에서 올라 이미지 처리가 바뀐다 |
| 연계 기능 | F-DATA-001 · F-DATA-002 |
| 소스 | `bakerydemo/api.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 목록 첫 항목이 id 8인 것은 정렬 기준에 기대 — 새 판에서 달라질 수 있다 |

### F-API-005 문서 API

| 항목 | 내용 |
|---|---|
| 목적 | 문서 목록을 읽는다 |
| 사전 조건 | 문서 0개 |
| 입력 | `GET /api/v2/documents/` |
| 실행 행동 | 요청한다 |
| 기대 결과(원본) | `total_count` 0, `items` 빈 목록(원본 실측) |
| 필요한 데이터 | 문서 없음 |
| 검증 커버리지 | 경계: 0건 |
| 예시와 선정 근거 | 입력 `/api/v2/documents/` → 기대 0건. 선정 근거: 엔드포인트가 새 판에서도 열려 있는지 |
| 연계 기능 | F-DATA-001 |
| 소스 | `bakerydemo/api.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | - |

### F-API-006 API의 오류 응답

| 항목 | 내용 |
|---|---|
| 목적 | 잘못된 요청에 오류 JSON을 낸다 |
| 사전 조건 | 예제 데이터 |
| 입력 | `?fields=date_published,tags`(알 수 없는 필드) · 없는 id |
| 실행 행동 | 요청한다 |
| 기대 결과(원본) | 알 수 없는 필드 → 400 「unknown fields: date_published, tags」, 없는 페이지 → 404 「No Page matches the given query.」, 없는 이미지 → 404 「No Image matches the given query.」, 알 수 없는 쿼리 → 400 「query parameter is not an operation or a recognised field: nonexistent」, 알 수 없는 type → 400 「type doesn't exist」(원본 실측) |
| 필요한 데이터 | 예제 데이터 |
| 검증 커버리지 | 비정상: 알 수 없는 필드<br>비정상: 없는 id |
| 예시와 선정 근거 | 입력 `fields=date_published` → 기대 400과 위 문장. 선정 근거: 오류 문장은 외부 시스템이 읽을 수 있다 |
| 연계 기능 | F-API-001 |
| 소스 | `bakerydemo/api.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 오류 문장은 Wagtail 판에 따라 바뀔 수 있다(문장까지 지킬지 정해야 한다) |

### F-DATA-001 DB의 페이지와 이미지 수

| 항목 | 내용 |
|---|---|
| 목적 | 올리기 전후로 데이터가 사라지거나 늘지 않았음을 확인한다 |
| 사전 조건 | 원본 DB 복사본과 올린 DB |
| 입력 | `/api/v2/pages/`의 total_count · `/api/v2/images/`의 total_count |
| 실행 행동 | 올리기 전후에 같은 요청을 한다 |
| 기대 결과(원본) | 페이지 30개 · 이미지 37개 · 문서 0개(원본 실측) |
| 필요한 데이터 | 원본 DB(`bakerydemodb`) 복사본 |
| 검증 커버리지 | 정상: 30 · 37 · 0 |
| 예시와 선정 근거 | 입력 두 API → 기대 30 · 37. 선정 근거: 요청의 「DB의 페이지와 이미지가 그대로」 · 완료 조건 ③ |
| 연계 기능 | F-API-001 · F-API-004 |
| 소스 | `bakerydemo/base/fixtures/bakerydemo.json` · `bakerydemo/settings/base.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 원본 DB를 대상으로 한 확인이라 기준점의 테스트 DB가 아니라 DB 올리기 단계(4부)에서 실행한다 |

### F-DATA-002 이미지 파일 보존

| 항목 | 내용 |
|---|---|
| 목적 | 이미지 파일이 판 올리기로 사라지지 않는다 |
| 사전 조건 | `bakerydemo/media/original_images/`(git이 무시) |
| 입력 | 다운로드 주소 `/media/original_images/roberta_johnson.jpeg` |
| 실행 행동 | 파일을 요청한다 |
| 기대 결과(원본) | 이미지 37개의 `download_url` 파일이 예제 이미지 폴더(`base/fixtures/media`)에 모두 있다(missing 0, 원본 실측). 화면용 `bakerydemo/media/`는 이 테스트가 보지 않는다 |
| 필요한 데이터 | media 폴더의 실제 파일 |
| 검증 커버리지 | 정상: 존재<br>누락: 파일이 지워진 경우(미확인) |
| 예시와 선정 근거 | 입력 `/media/original_images/roberta_johnson.jpeg` → 기대 200. 선정 근거: DB에는 경로만 있어 파일이 지워져도 DB 테스트는 통과한다 |
| 연계 기능 | F-API-004 · F-GALLERY-001 |
| 소스 | `bakerydemo/settings/base.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | `bakerydemo/media/`의 파일은 git이 되돌리지 못한다(`notes/hole-check.md`) |

### F-DATA-003 페이지 주소(URL)가 그대로다

| 항목 | 내용 |
|---|---|
| 목적 | 올리기 전 페이지 주소가 올린 뒤에도 같다 |
| 사전 조건 | 예제 페이지 트리 |
| 입력 | 예제 페이지 30개의 주소 |
| 실행 행동 | 각 주소를 연다 |
| 기대 결과(원본) | API의 페이지 30개 주소가 모두 200이다(원본 실측) |
| 필요한 데이터 | 페이지 트리와 slug |
| 검증 커버리지 | 정상: 핵심 일곱 주소 · 상세 주소 샘플 |
| 예시와 선정 근거 | 입력 주소 목록 → 기대 모두 200. 선정 근거: 북마크 · 외부 링크가 깨지지 않게 |
| 연계 기능 | F-NAV-001 |
| 소스 | `bakerydemo/base/fixtures/bakerydemo.json` · `bakerydemo/urls.py` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | - |

### F-GALLERY-001 갤러리 화면의 이미지

| 항목 | 내용 |
|---|---|
| 목적 | 컬렉션의 이미지를 모아 보인다 |
| 사전 조건 | GalleryPage와 컬렉션의 이미지 |
| 입력 | `/gallery/` |
| 실행 행동 | 연다 |
| 기대 결과(원본) | 제목 「Gallery」, 소개 「Some of our best-baked images, from around the world.」, 이미지 이름 Breads 1~6 · Yeast · Bedouins · Ølandshvedebrød · Soda Bread · Sandwich Bread(원본 실측, `<img>` 11개) |
| 필요한 데이터 | GalleryPage + 컬렉션에 이미지 11개 |
| 검증 커버리지 | 정상: 11개<br>누락: 컬렉션이 비었을 때(미확인) |
| 예시와 선정 근거 | 입력 `/gallery/` → 기대 이미지 11개. 선정 근거: `gallery_tags`가 Pillow 렌더링을 쓴다 |
| 연계 기능 | F-DATA-002 |
| 소스 | `bakerydemo/base/models.py` · `bakerydemo/base/templatetags/gallery_tags.py` · `bakerydemo/base/templatetags/navigation_tags.py` · `bakerydemo/templates/base.html` · `bakerydemo/templates/base/gallery_page.html` · `bakerydemo/templates/includes/footer.html` · `bakerydemo/templates/includes/head.html` · `bakerydemo/templates/includes/header.html` · `bakerydemo/templates/tags/gallery.html` |
| 확인 상태 | 확인됨 |
| 의심 · 미확인 사항 | 이미지 크기 · 렌더링 결과의 세부는 지키지 않는다(Pillow 판이 올라 달라진다) |

## 5. 기능 간 연계 · 데이터 정합성

| 연계 | 내용 | 근거 |
|---|---|---|
| 블로그 목록 ↔ 검색 ↔ API | 같은 글 6개가 `/blog/`(날짜순) · `/search/?q=bread`(4건 포함) · `/api/v2/pages/?type=blog.BlogPage`(id순으로 보임)에 모두 나온다. 순서가 서로 다르다 | 원본 실측 |
| 빵 목록 ↔ 홈 | 홈의 대표 빵 4개(Anadama · Anpan · Appam · Arepa)가 `/breads/`의 빵에서 나온다 | 원본 실측(홈 본문), 목록 일치 |
| 이미지 API ↔ 이미지 파일 ↔ 갤러리 | API의 `download_url` 파일이 `bakerydemo/media/`에 있어야 갤러리 화면에 이미지가 보인다 | 원본 실측, 코드 `gallery_tags.py` |
| 페이지 수 ↔ API ↔ 사이트맵 | 페이지 30개가 API total_count와 같다. 사이트맵 항목 수와의 관계는 미확인 | 원본 실측 |
| 태그 ↔ 글 ↔ 목록 | 글 상세의 태그 링크와 `/blog/tags/<태그>/`의 글 목록이 서로 맞아야 한다 | 원본 실측(grain · fermentation) |
| 영업시간 ↔ 영업 상태 | 상세에 보이는 영업시간과 지금 열었는지 판정(`is_open`)이 같은 데이터를 쓴다 | 코드 `locations/models.py:180~199` |

## 6. 의심 버그 · 확인되지 않은 동작 (지키되 표시한다)

| 번호 | 내용 | 관련 기능 | 근거 | 처리 |
|---|---|---|---|---|
| S1 | `is_open`이 `datetime.now()`(서버 로컬, 시간대 없음)를 쓴다 | F-LOC-003 | `locations/models.py:185~187` | 「지금 동작」으로 지킨다. 테스트에서 `datetime`을 바꿔 시각을 고정한다 |
| S2 | `lat_long`이 비어 있으면 `split(',')[1]`에서 IndexError(500) | F-LOC-004 | `locations/models.py:203~204` | 지키고 표시만 한다(예제 데이터에는 없음) |
| S3 | 블로그 목록 정렬이 `date_published` 하나뿐이라 같은 날짜의 순서가 정해져 있지 않다 | F-BLOG-001 | `blog/models.py:173~174` | 예제 데이터에는 같은 날짜가 없다. 새 판에서 달라질 수 있다 |
| S4 | API 목록의 기본 정렬(id?)이 블로그 목록과 다르다 | F-API-003 | 원본 실측 | 정렬 기준을 정하고 지킨다 |
| S5 | `/blog/tags/<없는 태그>`(끝 슬래시 없음)가 301을 거쳐 목록으로 간다 | F-BLOG-004 | 원본 실측 301 | 지킨다 |
| S6 | API `detail_url`/`html_url`이 요청 주소가 아니라 사이트 레코드의 `127.0.0.1:8000`을 쓴다 | F-API-001 · F-API-002 | 원본 실측 | 지킨다(외부 시스템이 이 값을 읽는다) |
| S7 | 매장 주소(slug)가 이름과 다르다: Hof → `/locations/new-york/`, Selfoss → `/locations/wellington/`, Vik → `/locations/london/` | F-LOC-001 · F-DATA-003 | 원본 실측(테스트 T-LOC-001-FUNC-001) | 예제 데이터의 모습이다. 주소를 그대로 지킨다 |
| S8 | 검색 결과는 10건씩 나누지만 화면에 쪽 이동 링크가 없다 | F-SEARCH-003 | `search/views.py:48`, `templates/search/search_results.html` | 원본의 결함이지만 지킨다 |
| S9 | 문의 폼의 「This field is required.」가 subject 칸에만 보이고 다른 칸이 비어도 보이지 않는다 | F-CONTACT-003 | 원본 실측(T-CONTACT-003-FUNC-001) | 지킨다 |

확인되지 않고 남은 항목: 없음 — 모든 기능의 기대값을 원본에서 꺼냈다.

## 7. 기능 ↔ 테스트

테스트 ID는 각 테스트 첫 줄 docstring에 있고, `python3 harness/check_mapping.py sync-tests`로 `harness/mapping.json`에 옮긴다. 한 테스트가 여러 기능을 검증하면 다대다로 적는다.

| 기능 ID | 테스트 ID | 파일 |
|---|---|---|
| F-NAV-001 | T-NAV-001-FUNC-001 | tests/test_nav.py |
| F-NAV-002 | T-NAV-002-FUNC-002<br>T-NAV-002-FUNC-001 | tests/browser/test_nav_menu.py<br>tests/test_nav.py |
| F-NAV-003 | T-NAV-003-FUNC-001 | tests/test_nav.py |
| F-NAV-004 | T-NAV-004-FUNC-001 | tests/test_nav.py |
| F-PAGE-001 | T-PAGE-001-FUNC-001 | tests/test_page.py |
| F-PAGE-002 | T-PAGE-002-FUNC-001 | tests/test_page.py |
| F-PAGE-003 | T-PAGE-003-FUNC-001 | tests/test_page.py |
| F-PAGE-004 | T-PAGE-004-INT-001<br>T-PAGE-004-FUNC-001 | tests/test_integration.py<br>tests/test_page.py |
| F-BLOG-001 | T-BLOG-001-FUNC-001<br>T-BLOG-001-INT-001 | tests/test_blog.py<br>tests/test_integration.py |
| F-BLOG-002 | T-BLOG-002-FUNC-001 | tests/test_blog.py |
| F-BLOG-003 | T-BLOG-003-FUNC-001 | tests/test_blog.py |
| F-BLOG-004 | T-BLOG-004-FUNC-001 | tests/test_blog.py |
| F-BREAD-001 | T-BREAD-001-FUNC-001 | tests/test_bread.py |
| F-BREAD-002 | T-BREAD-002-FUNC-001 | tests/test_bread.py |
| F-BREAD-003 | T-BREAD-003-FUNC-001 | tests/test_bread.py |
| F-LOC-001 | T-LOC-001-FUNC-001 | tests/test_loc.py |
| F-LOC-002 | T-LOC-002-FUNC-001 | tests/test_loc.py |
| F-LOC-003 | T-LOC-003-FUNC-001 | tests/test_loc.py |
| F-LOC-004 | T-LOC-004-FUNC-001<br>T-LOC-004-REG-001 | tests/test_loc.py |
| F-SEARCH-001 | T-BLOG-001-INT-001<br>T-SEARCH-001-FUNC-001 | tests/test_integration.py<br>tests/test_search.py |
| F-SEARCH-002 | T-SEARCH-002-FUNC-001 | tests/test_search.py |
| F-SEARCH-003 | T-SEARCH-003-FUNC-001 | tests/test_search.py |
| F-CONTACT-001 | T-CONTACT-001-FUNC-001 | tests/test_contact.py |
| F-CONTACT-002 | T-CONTACT-002-FUNC-001 | tests/test_contact.py |
| F-CONTACT-003 | T-CONTACT-003-FUNC-001 | tests/test_contact.py |
| F-API-001 | T-API-001-FUNC-001<br>T-PAGE-004-INT-001 | tests/test_api.py<br>tests/test_integration.py |
| F-API-002 | T-API-002-FUNC-001 | tests/test_api.py |
| F-API-003 | T-API-003-FUNC-001<br>T-BLOG-001-INT-001 | tests/test_api.py<br>tests/test_integration.py |
| F-API-004 | T-API-004-FUNC-001 | tests/test_api.py |
| F-API-005 | T-API-005-FUNC-001 | tests/test_api.py |
| F-API-006 | T-API-006-FUNC-001 | tests/test_api.py |
| F-DATA-001 | T-DATA-001-FUNC-001 | tests/test_data.py |
| F-DATA-002 | T-DATA-002-FUNC-001 | tests/test_data.py |
| F-DATA-003 | T-DATA-003-FUNC-001<br>T-PAGE-004-INT-001 | tests/test_data.py<br>tests/test_integration.py |
| F-GALLERY-001 | T-GALLERY-001-FUNC-001 | tests/test_gallery.py |

- 같은 흐름의 케이스는 `tests/scenarios.py`의 Parameterized 표에 행을 더해 늘린다(예: 빵 쪽 나누기 15케이스, 영업 상태 8케이스).
- 기능-코드-테스트 매핑과 선별 실행: `harness/mapping.json` · `harness/check_mapping.py`. 기준: `harness/TEST_STANDARDS.md`

## 8. 최종 검토

`python3 harness/check_mapping.py --strict`로 이 문서의 기능 ID와 `harness/mapping.json`의 기능 ID가 같은지, ID 형식 · 도메인 사전 · 중복 · 소스 경로 · 테스트 연결이 맞는지 검사한다.
