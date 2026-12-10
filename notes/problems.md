# 풀 문제 — 초안

`notes/gap.md`의 차이 분석에서, 올리기를 막는 줄과 `notes/keep.md`의 기능을 깨뜨릴 수 있는 줄만 문제로 올렸다. 무엇을 풀지는 참여자가 고른다(이 초안은 코드를 고치지 않고 쓴 것이다).
판 번호 · 화면 값은 2026-12-10에 원본 서버에서 읽은 것이고, 「추측」은 설치해 돌려 봐야 가려진다.

> 문제 P1~P4는 서로 얽혀 있어 한 번에 함께 풀어야 한다. 한 패키지의 판 범위가 다른 패키지를 못 올리게 막고(Wagtail ↔ Django ↔ Python), 코드 이전(P2)은 새 판이 설치돼야 돌려 볼 수 있다.

## 문제 목록

### P1. 설치할 수 없다 — Python · Django · Wagtail 판과 묶인 패키지
- 무엇이 막나: Python 3.10으로는 Wagtail 8.1(`requires_python >=3.11`)을 깔 수 없다. `requirements/base.txt`가 Django(`>=4.0,<4.1`) · Wagtail(`>=2.16,<2.17`)을 옛 판에 묶고, 8.1이 요구하는 판이 설치된 판보다 높다(taggit · DRF · beautifulsoup4 · draftjs-exporter · modelcluster · treebeard · willow).
- 근거: `gap.md` 「패키지 · 막음」 다섯 줄, `requirements/base.txt:1~5`, `runtime.txt:1`, `../setup/lock-2022.txt`, wagtail 8.1 `requires_dist`
- 완료 상태: 새 가상환경이 Python 3.12이고 `pip show wagtail django`가 Wagtail 8.1 · Django 6(Django는 8.1이 허용하는 최신 판)이며 `pip check`가 충돌을 알리지 않는다. `requirements/`가 같은 판을 적는다.
- 확인 방법: `.venv312/bin/python --version` · `.venv312/bin/python -m pip show wagtail django` · `.venv312/bin/python -m pip check`
- 얽힘: P2 · P3 · P4와 함께 푼다(설치만으로는 서버가 뜨지 않는다). `wagtailfontawesome` · `django-debug-toolbar` · `django-dotenv`가 새 판에서 되는지(추측)도 여기서 가려진다.

### P2. 서버가 뜨지 않는다 — 옛 Wagtail 코드 경로
- 무엇이 막나: `wagtail.core.*`(9개 파일) · `edit_handlers` · `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` · `wagtail.contrib.modeladmin` · `USE_L10N`이 새 판에 없다(추측 — 릴리스 노트 확인 필요).
- 근거: `gap.md` 「코드 · 막음」 · 「코드 · 위험」 — `bakerydemo/urls.py:9` · `blog/models.py:13~18` · `breads/models.py:7~14` · `locations/models.py:9~13` · `base/models.py:8~21` · `base/blocks.py:1~3` · `base/wagtail_hooks.py:1` · `settings/base.py:44,57,60,152`
- 완료 상태: 새 가상환경에서 `manage.py check`가 오류 없이 끝나고 서버가 뜬다. 코드가 새 모듈 경로(`wagtail`, `wagtail.admin.panels`)를 쓴다.
- 확인 방법: `.venv312/bin/python manage.py check` · `.venv312/bin/python -Wa manage.py check`(지원 중단 경고)
- 얽힘: P1(새 판이 있어야 돌려 본다), P3

### P3. 데이터가 깨질 수 있다 — StreamField · 마이그레이션 · DB
- 무엇이 막나/깨질 수 있나: StreamField 일곱 곳이 옛 저장 형식이고, 옛 모듈 경로를 참조하는 마이그레이션 8개(전체 16개)가 있다. DB의 본문(블로그 · 빵 · 매장)이 올린 뒤에도 같은 내용으로 보이는지 모른다(추측).
- 근거: `gap.md` 「코드 · 위험」 StreamField · 마이그레이션, 「데이터」 — `blog/models.py:70` · `breads/models.py:101` · `base/models.py:124,174,306,350` · `locations/models.py:142` · `bakerydemo/*/migrations/`(8개) · `settings/base.py:119,172`
- 완료 상태: 복사해 둔 DB로 `migrate`가 끝나고, `makemigrations --check --dry-run`이 「No changes」이다. `/api/v2/pages/` total_count 30 · `/api/v2/images/` total_count 37이 올리기 전과 같다. `bakerydemo/media/`는 그대로다.
- 확인 방법: `.venv312/bin/python manage.py migrate` · `.venv312/bin/python manage.py makemigrations --check --dry-run` · API 두 주소의 `total_count`와 블로그 · 빵 · 매장 본문을 화면에서 견준다
- 얽힘: P1 · P2 뒤에 푼다. 실제 DB를 올리기 전에 DB를 복사해 둔다.

### P4. 검색과 API가 달라질 수 있다 — 검색 엔진 분리 · 응답
- 무엇이 막나/깨질 수 있나: 검색이 `Query`(`wagtail.search.models`)와 DB 검색 백엔드를 쓰는데 8.1은 검색을 `modelsearch` 패키지로 분리했다. 외부 연동 API는 항목 이름 · 값이 그대로여야 한다(`meta.detail_url`의 주소까지).
- 근거: `gap.md` 「코드 · 막음」 검색 두 줄, 「코드 · 위험」 API — `search/views.py:5,6,21~41` · `settings/base.py:44,179~181` · `bakerydemo/api.py:1~4` · 화면 `/api/v2/pages/`
- 완료 상태: `/search/?q=bread`가 5개(빵 1 · 글 4)를 보이고(원본의 6개에서 오탐 Bagel이 빠진 것을 사람이 받아들였다 — `notes/decisions.md`), `/api/v2/pages/` 항목의 키와 값(`id` · `meta` · `title`, 첫 항목 id 60 · HomePage)이 같다.
- 확인 방법: 위 주소를 새 서버에서 열어 `notes/keep.md`의 값과 견준다
- 얽힘: P2(코드 이전 뒤에 서버가 떠야 한다)

### P5. 지원이 끝난 프런트에 ☰ 메뉴가 기댄다 — jQuery 1.12.4 · bootstrap.js 3.3.7
- 무엇이 막나/깨질 수 있나: 좁은 화면의 ☰ 접기가 `data-toggle="collapse"`로 jQuery와 bootstrap.js에 기댄다. 둘 다 고친 판이 나오지 않는다.
- 근거: `gap.md` 「프런트 · 막음」 — `templates/base.html:42~43` · `templates/includes/header.html:8,23` · 브라우저 확인: 폭 420에서 접힘 → 클릭하면 `navbar-collapse collapse in`(펼침, 여섯 항목)
- 완료 상태: 지원되는 방식(jQuery 없이 또는 지원되는 판)으로도 폭 420에서 ☰를 누르면 메뉴가 열리고 위 여섯 항목(Breads · Locations · Blog · Gallery · Contact Us · About)이 보인다. 메뉴 화면은 원본과 같다.
- 확인 방법: 브라우저에서 폭을 420으로 좁혀 ☰를 눌러 본다
- 얽힘: 독립적으로 풀 수 있다. 이번 챌린지의 완료 조건에는 들어 있지 않다.
- **결정(2026-12-10): 풀지 않는다.** 까닭은 `notes/decisions.md`. ☰ 메뉴는 원본 그대로 지키는 기능으로만 테스트한다.

### P6. 테스트가 하나도 없다
- 무엇이 막나: 올리다 깨져도 무엇이 깨졌는지 알려 줄 것이 없다.
- 근거: `gap.md` 「테스트」 — `find . -name 'test*.py' -not -path './.venv/*'`가 0줄
- 완료 상태: `notes/keep.md`의 기능이 기능 중심 테스트로 있고, 지금 판(원본)에서 모두 통과하며, 일부러 넣은 버그가 FAIL을 낸다. 기준점 커밋 뒤로 테스트와 기대값을 고치지 않는다.
- 확인 방법: `.venv/bin/python manage.py test` → 모두 통과, 테스트 수 기록
- 얽힘: 4부에서 P1~P4를 풀기 **전에** 먼저 푼다(기준점).

## 올리지 않은 줄

| 줄 | 이유 |
|---|---|
| 보안 — 알려진 취약점 100건 넘음 · Pillow가 절반 | 직접 세지 못했고(교안 7장 설명), 판을 올리면(P1) 함께 해소된다. 별도 문제로 풀지 않는다 |
| 보안 — 저장소의 개발용 `SECRET_KEY` | 예제 사이트의 원래 모습이고 판 올리기와 무관하다 |
| 프런트 — IE8용 `html5shiv` · `respond` | 동작에는 영향이 없을 것으로 보이고(추측) 완료 조건에 없다. P5를 풀 때 함께 볼 수 있다 |
| 프런트 — 아이콘(FontAwesome 글꼴) | 패키지 호환(P1)에서 가려진다. 되면 문제가 아니다 |
| 프런트 — 부트스트랩 3 CSS · 마크업 | 바꿀 이유가 없다(P5를 풀 때 마크업만 맞춘다) |
| 템플릿 — 이미지 태그 18줄 · 블록 템플릿 | 새 판에서 같은 값을 내는지는 테스트(P6)로 지켜 보면 된다. 따로 풀 줄이 아니다 |
| 패키지 — `setuptools==81.0.0` 고정 | 2022 서버를 위한 것이다. 새 가상환경에서 필요한지는 설치할 때(P1) 드러난다 |

## 풀 순서(제안)

P6(테스트·기준점) → P1 · P2 · P3 · P4(한 번에, 새 가상환경). P5는 풀지 않는다.
