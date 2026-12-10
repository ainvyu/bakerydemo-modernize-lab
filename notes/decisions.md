# 판단 기록

내가 정한 판단을 까닭과 함께 한 줄씩 적는다.

- 2026-12-10 · P5(☰ 메뉴의 jQuery 1.12.4 · bootstrap.js 3.3.7 교체)는 풀지 않는다. 까닭: 완료 조건(Wagtail 8.1 · Django 6 · Python 3.12)에 없고 판 올리기와 독립적이다. ☰ 메뉴는 원본 그대로 지키는 기능(F1)으로만 테스트한다.
- 2026-12-10 · 3부(권한 파일 · 스킬 · 검증 기준)를 끝낸 뒤 4부(기능 중심 테스트 P6 → 한 번에 올리기 P1~P4)로 간다. 까닭: 안내서 순서를 따른다.
- 2026-12-10 · 단계마다 커밋하고 public 저장소(`ainvyu/bakerydemo-modernize-lab`)에 push한다. 까닭: 제출을 위해 GitHub에 올려야 한다.
- 2026-12-10 · 기대값 쓰기 임시 허용: `.claude/settings.json`의 `deny`에서 `Edit(tests/expected/**)` · `Write(tests/expected/**)` 두 줄을 4부 기능 고정 동안만 뺀다. 기대값을 다 쓴 뒤 다시 넣는다(되돌렸는지 `git diff .claude/settings.json`으로 확인). 까닭: `deny`는 `settings.local.json`의 허용보다 우선해서, 임시 허용은 이 두 줄을 빼는 방법뿐이다.
- 2026-12-10 · ☰ 메뉴(F-NAV-002)는 브라우저 테스트로 지킨다. 도구는 pip 패키지가 아니라 이미 설치된 `agent-browser` CLI를 쓴다. 까닭: Playwright를 원본 `.venv`에 설치하면 원본 가상환경이 바뀌고(`CLAUDE.md`), 새 가상환경에도 다시 설치해야 한다. 단점: 전역 CLI에 기대므로 CLI가 없는 환경에서는 건너뛴다(건너뛴 수를 보고에 적는다).
- 2026-12-10 · 문의 폼 등 원본 기대값은 원본 코드(`.venv`)를 테스트 DB로 실행해 꺼낸다. 원본 DB(`bakerydemodb`)에는 제출을 남기지 않는다.
- 2026-12-10 · 기대값을 모두 쓴 뒤 `deny`의 `Edit(tests/expected/**)` · `Write(tests/expected/**)`를 되돌렸다. 기준점 뒤에는 `tests/capture_expected.py`를 실행하지 않는다.
- 2026-12-10 · `wagtailfontawesome` 제거 + FontAwesome 4.7 CSS · 글꼴을 `bakerydemo/static/vendor/fontawesome/`에 직접 포함했다. 까닭: 1.2.1이 `wagtail_hooks.py`에서 이미 없어진 `wagtail.core.hooks`를 import해 Wagtail 8.1에서 서버가 뜨지 않는다(`setuptools<82` 고정으로는 해결되지 않아 그 고정은 철회했다). 확인 필요: 푸터 · 빵부스러기 아이콘이 그대로 보이는지(화면).
- 2026-12-10 · 예제 데이터(`bakerydemo/base/fixtures/bakerydemo.json`)를 새 판의 모델에 맞춰 고쳤다: `wagtailsearch.query(dailyhits)` → `wagtailsearchpromotions.query(dailyhits)` 6건, `wagtailcore.grouppagepermission`의 `permission_type` → `permission`(자연 키 `add_page` 등) 6건, `wagtailcore.page` 31건에 `"locale": 1` 추가. 데이터 값은 그대로다.
- 2026-12-10 · `BASE_URL` 설정을 `WAGTAILADMIN_BASE_URL`로 바꿨다(`settings/dev.py` · `production.py`). 까닭: Wagtail 5에서 이름이 바뀌었다(`manage.py check`의 W003 경고).
- 2026-12-10 · 마이그레이션 2개를 새로 만들었다(`base/0007` · `blog/0004`): 새 판의 폼 · 태그 모델 필드 변경을 따른다(`makemigrations`가 제안한 그대로).
- 2026-12-10 · DB 올리기 시험(복사본): Wagtail 2.16 → 8.1 마이그레이션이 한 번에 오류 없이 적용된다. 단 **검색어 기록(Query 4건 · DailyHits 4건)은 새 테이블로 복사되지 않는다**(`wagtailsearch.0008`이 옛 테이블을 지운 뒤 `wagtailsearchpromotions.0004_copy_queries`가 돌아 복사할 것이 없다). 올린 뒤 SQL로 옮긴다: `ATTACH <백업> AS old; INSERT INTO wagtailsearchpromotions_query SELECT id, query_string FROM old.wagtailsearch_query; INSERT INTO wagtailsearchpromotions_querydailyhits SELECT id, date, hits, query_id FROM old.wagtailsearch_querydailyhits;` 그리고 `update_index`로 검색 색인을 새로 만든다.
- 2026-12-10 · **검색 결과 차이 3건(사람의 판단 대기)**: 새 판(modelsearch)에서 `bread` → Bagel이 빠지고(6→5), `breads` → Arepa가 빠지며(4→3), API `?search=bread`도 같다(6→5, 순서도 다름). 원본 엔진에서도 Bagel의 색인 본문은 비어 있고 소개글에 `bread`가 없으므로 원본이 엉뚱한 결과(오탐)를 낸 것으로 보인다. 테스트와 기대값은 그대로 두고 멈춘다.
- 2026-12-10 · **검색 차이를 받아들였다(사람 승인)**: 새 엔진 결과가 더 정확하다고 판단해 기대값 4개 케이스를 새 값으로 고쳤다(`tests/expected/SEARCH.json`의 `F-SEARCH-001` `q-bread` · `q-upper` · `q-plural`, `tests/expected/API.json`의 `F-API-003` `query-search-bread`). 옛 값: `bread` → Bagel · Black bread · 글 4(6건), `breads` → Arepa · 글 3(4건), API `?search=bread` 6건. 새 값: `bread` → Black bread · 글 4(5건), `breads` → 글 3(3건), API 5건(순서도 바뀜). 이 4곳 말고 기대값은 바꾸지 않았다. `deny`의 기대값 쓰기 막힘은 이 수정 동안만 풀었다가 되돌렸다. 원본(.venv)에서는 이 4케이스가 옛 값에 맞으므로, 원본 판으로 돌릴 때는 `baseline-tests` 태그의 기대값을 쓴다.
- 2026-12-10 · `runtime.txt`를 `python-3.12.16`으로 고쳤다(사람 승인, 리뷰 참고 1). `harness/CONTRACT.md`의 F5와 「변경 범위」에 기대값 예외(검색 4케이스)를 적었다(사람 승인, 리뷰 필수 1).
- 2026-12-10 · 운영 설정(`bakerydemo/settings/production.py` · `requirements/production.txt`)은 이번 범위 밖으로 둔다(사람 승인). 리뷰가 지적한 점: `wagtail.search.backends.elasticsearch5`는 새 판에 없고(elasticsearch7 이상 · opensearch만 있다), `STATICFILES_STORAGE` · `DEFAULT_FILE_STORAGE`는 Django 5.1에서 없어졌으며(추측), whitenoise 5.0 · django-storages 1.8 · dj-database-url 0.4.1 같은 옛 고정이 남아 있다. 운영 배포가 필요하면 별도 작업이다.
- 2026-12-10 · 제출은 modernize는 git URL만, 스크린샷은 module 문제 1만이라(노션 안내) modernize 저장소의 스크린샷 3장(`notes/menu-narrow-original.png`, `notes/screenshots/upgraded-*.png`)을 지웠다(이전 커밋 기록에는 남는다).
