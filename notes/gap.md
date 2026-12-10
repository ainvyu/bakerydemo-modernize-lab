# 차이 분석 — 지금 판과 목표(Wagtail 8.1 · Django 6 · Python 3.12) 사이

코드는 고치지 않았고 아무것도 설치하지 않았다. 근거는 이 저장소의 파일(파일:줄), `../setup/lock-2022.txt`, PyPI의 `wagtail 8.1` 메타데이터(2026-12-10에 `https://pypi.org/pypi/wagtail/8.1/json`으로 읽음), 원본 서버(8040)의 화면이다.
직접 확인하지 못한 것은 「추측」이라고 적었다. 「위험(지킬 기능)」 칸은 `notes/keep.md`의 기능 이름이다.

## 지금 판

| 구성 | 지금 | 근거 |
|---|---|---|
| Python | 3.10.22 | `.venv/bin/python --version` |
| Wagtail · Django | 2.16.3 · 4.0.10 | `.venv/bin/python -c "import wagtail,django…"` 출력 `2.16.3 4.0.10` |
| 의존성 목록 | `Django>=4.0,<4.1` · `wagtail>=2.16,<2.17` · `wagtailfontawesome>=1.1.3,<1.2` · `django-debug-toolbar>=3.2,<4` | `requirements/base.txt:1~5` |
| 설치된 판(38개) | `lock-2022.txt` | 위 요구에서 푼 판. 아래 표의 판 번호는 모두 이 파일 |
| 테스트 | 0개 | `find . -name 'test*.py' -not -path './.venv/*'`가 0줄 |

## 목표 판이 요구하는 것 (wagtail 8.1 `requires_dist`)

`requires_python >=3.11`, `Django>=5.2`, `django-modelcluster>=6.5,<7`, `django-taggit>=5.0,<7`, `django-treebeard>=4.8,<6`, `djangorestframework>=3.18,<4`, `draftjs_exporter>=7.3,<8`, `beautifulsoup4>=4.13.3,<5`, `Willow[heif]>=1.11,<2`, `Pillow>=9.1.0`, `django-filter>=23.3`, `telepath>=0.3.1,<1`, 새로 생기는 것: `django-permissionedforms` · `django-ninja` · `pydantic` · `laces` · `django-tasks` · `modelsearch>=1.3.2,<1.4` · `swapper`. 빠진 것(2.16 때는 있었다): `l18n`, `html5lib`, `pytz`.
Django 6이 8.1과 함께 쓸 수 있는지는 요구에 `Django>=5.2`만 적혀 있어 메타데이터로는 6의 지원 여부를 알 수 없다. 공식 「Upgrading Wagtail」 지원 표를 봐야 한다 (추측).

## 표

| 구분 | 무엇이 막나 · 깨질 수 있나 | 근거 (파일:줄 · 출력) | 위험(지킬 기능) |
|---|---|---|---|
| 패키지 · 막음 | Python 3.10으로는 Wagtail 8.1을 설치할 수 없다. 3.11 이상이 필요하다 | wagtail 8.1 `requires_python >=3.11` / 지금 `runtime.txt:1` `python-3.10.2` | 모든 기능 |
| 패키지 · 막음 | Django 4.0.10은 8.1의 `Django>=5.2`에 맞지 않는다. Django 4.0 → 6은 한 번에 건너기에 크다(4.1 · 4.2 · 5.0 · 5.1 · 5.2 · 6.0 사이의 제거된 기능) | `requirements/base.txt:1` `Django>=4.0,<4.1` / 8.1 `Django>=5.2` | 모든 기능 |
| 패키지 · 막음 | `wagtail>=2.16,<2.17`이 Wagtail 자체를 2.16에 묶는다. 이 줄을 바꾸지 않으면 올릴 수 없다 | `requirements/base.txt:3` | 모든 기능 |
| 패키지 · 막음 | 8.1이 요구하는 판이 설치된 판보다 높다: django-taggit 2.1.0 → ≥5.0 · djangorestframework 3.15.1 → ≥3.18 · beautifulsoup4 4.9.3 → ≥4.13.3 · draftjs-exporter 2.1.7 → ≥7.3 · django-modelcluster 5.3 → ≥6.5 · django-treebeard 4.7.1 → ≥4.8 · willow 1.4.1 → ≥1.11 | `../setup/lock-2022.txt`의 해당 줄 / 8.1 `requires_dist` | 블로그(태그) · API · 모든 화면 |
| 패키지 · 막음 | Pillow 9.5.0은 Python 3.12용 설치 파일이 없다(8.1은 `Pillow>=9.1.0`이라 판 자체는 맞지만 3.12에서는 더 높은 판이 필요하다). 그리고 2.16.3이 Pillow를 10 아래로 묶는다 | `../setup/lock-2022.txt` `pillow==9.5.0` / 교안 7장의 설명 (직접 `pip`으로 풀어 보지 않았다 — 추측) | 데이터(이미지 37개) · 갤러리 |
| 패키지 · 막음 | 8.1이 새로 요구하는 패키지가 많다(modelsearch · django-ninja · pydantic · django-tasks · laces · swapper · django-permissionedforms). 설치에서 막히는 판 충돌이 없는지는 새 가상환경에 설치해 `pip check`를 돌려 봐야 안다 | 8.1 `requires_dist` | 모든 기능 (추측) |
| 패키지 · 위험 | `wagtailfontawesome`(1.1.4)이 8.1 · Django 6에서 되는지 모른다. 이 이름의 패키지가 계속 나오는지, 대체가 필요한지는 확인하지 못했다 | `requirements/base.txt:4` · `settings/base.py:65` · `templates/includes/head.html:30~31` | 아이콘 (추측) |
| 패키지 · 위험 | `django-debug-toolbar>=3.2,<4`(3.8.1), `django-dotenv==1.4.1`이 Django 5.2+ · 6에서 되는지 모른다. debug toolbar는 `urls.py:5,24`와 설정에 걸려 있어 안 되면 서버가 안 뜬다 | `requirements/base.txt:2,5` · `settings/base.py:66,78` · `bakerydemo/urls.py:5,24` | 모든 기능 (추측) |
| 패키지 · 위험 | `setuptools==81.0.0`을 일부러 붙여 둔 이유(2022 서버가 뜨려면 필요)가 새 판에서도 필요한지는 모른다 | `../setup/lock-2022.txt:2~3` 주석 | 서버 시작 (추측) |
| 코드 · 막음 | `wagtail.core` 패키지가 없어졌다(Wagtail 3.0에서 `wagtail`로 옮김). `wagtail.core.models` · `wagtail.core.fields` · `wagtail.core.blocks` · `wagtail.core.urls`를 전부 옮겨야 한다 | `bakerydemo/urls.py:9` · `blog/models.py:14,15` · `breads/models.py:10,11` · `locations/models.py:9,11` · `base/models.py:16,17` · `base/blocks.py:3` · `search/views.py:5` · `base/templatetags/navigation_tags.py:3` · `base/management/commands/load_initial_data.py:8` · 설정 `settings/base.py:60` `'wagtail.core'` | 모든 기능 (옮김 사실은 Wagtail 릴리스 노트 기준 — 추측) |
| 코드 · 막음 | `wagtail.admin.edit_handlers` · `wagtail.images.edit_handlers` · `wagtail.snippets.edit_handlers`가 `wagtail.admin.panels`로 옮겨졌고, `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel` · `PageChooserPanel`은 `FieldPanel`로 합쳐졌다 | `blog/models.py:13,16,18,83` · `breads/models.py:7~8,14,128` · `locations/models.py:10,13` · `base/models.py:8,19` (옮김 사실은 릴리스 노트 기준 — 추측) | 블로그 · 빵 · 매장 · 문의 |
| 코드 · 막음 | `wagtail.contrib.modeladmin`이 Wagtail 본체에서 빠졌다(별도 패키지 `wagtail-modeladmin`으로 갔다). 설정에 켜져 있고 훅 파일이 import한다 | `settings/base.py:57` · `base/wagtail_hooks.py:1` (관리 화면용이지만 설정에서 빼야 서버가 뜬다) | 서버 시작 (추측) |
| 코드 · 막음 | `wagtail.contrib.search_promotions` · `wagtail.search.models.Query`가 8.1에서 그대로 있는지 모른다. 검색 화면이 `Query.get(...).add_hit()`을 부른다 | `settings/base.py:44` · `search/views.py:6,38,41` | 검색 (추측) |
| 코드 · 막음 | 검색 엔진이 `modelsearch` 패키지로 분리됐다(8.1의 새 요구). `Page.objects.live().search(...)`와 DB 검색 백엔드 설정이 그대로 되는지 모른다 | `search/views.py:21,26,29,32` · `settings/base.py:179~181` `WAGTAILSEARCH_BACKENDS … 'wagtail.search.backends.database'` | 검색 (추측) |
| 코드 · 위험 | `StreamField`가 JSON 저장으로 바뀌었다. 모델 일곱 곳이 `use_json_field` 없이 선언돼 있고 DB에는 옛 형식 본문이 들어 있다 | `blog/models.py:70` · `breads/models.py:101` · `base/models.py:124,174,306,350` · `locations/models.py:142` | 데이터(본문) · 블로그 · 빵 · 매장 (추측) |
| 코드 · 위험 | `USE_L10N` 설정이 Django 5.0에서 없어졌다 | `settings/base.py:152` `USE_L10N = True` | 서버 시작 (Django 릴리스 노트 기준 — 추측) |
| 코드 · 위험 | 마이그레이션 16개 중 8개가 옛 Wagtail 모듈 경로(`wagtail.core…` · `wagtail.admin.edit_handlers`)를 참조한다. 모델을 옮긴 뒤 `makemigrations --check`와 DB 올리기가 깨끗한지 확인해야 한다 | `bakerydemo/{base,blog,breads,locations}/migrations/0*.py` 16개 중 `grep -l`로 8개 | 데이터 (추측) |
| 코드 · 위험 | 태그: `ClusterTaggableManager`를 쓰고, django-taggit이 2.1.0에서 ≥5.0으로 오른다 | `blog/models.py:7,74` | 블로그(태그 글 목록) (추측) |
| 코드 · 위험 | 외부 연동 API의 `meta.detail_url` · `html_url`이 사이트 설정의 주소(`http://127.0.0.1:8000/`)로 나오는 동작이 판마다 같은지 모른다. 항목 이름이 바뀌면 외부 시스템이 깨진다 | `bakerydemo/api.py:1~4` / 화면 `/api/v2/pages/` | 외부 연동 API (추측) |
| 템플릿 · 위험 | 템플릿 태그와 템플릿 변수가 새 판에서 같은 값을 내는지 확인이 필요하다. 이미지를 쓰는 줄이 18곳 | `bakerydemo/templates` (`{% image %}` · `.get_rendition` · `.image.` 18줄) | 빵 · 블로그 · 매장 · 갤러리 화면 (추측) |
| 템플릿 · 위험 | 블록 템플릿이 StreamField 렌더링 방식에 기댄다 | `templates/blocks/heading_block.html` · `base/blocks.py:1~3` | 블로그 · 빵 본문 (추측) |
| 프런트 · 막음 | jQuery 1.12.4 · bootstrap.js 3.3.7에 ☰ 메뉴 접기가 기댄다(`data-toggle="collapse"`). 둘 다 고친 판이 더 나오지 않는다 | `templates/base.html:42~43` · `templates/includes/header.html:8,23` · `static/js/jquery-1.12.4.min.js` · `bootstrap.min.js` / 브라우저 확인: 접힘 → 클릭하면 `navbar-collapse collapse in` | 메뉴(☰) |
| 프런트 · 위험 | IE8용 `html5shiv` · `respond`를 그대로 불러온다 | `templates/includes/head.html:46~47` · `static/js/html5shiv.min.js` · `respond.min.js` | 모든 화면(동작에는 영향이 없을 것 — 추측) |
| 프런트 · 위험 | 아이콘을 `wagtailfontawesome`의 FontAwesome 글꼴로 그린다. 그 패키지가 바뀌면 아이콘이 네모로 보일 수 있다 | `templates/includes/head.html:30~31` · `templates/includes/footer.html:9~11` | 아이콘 (추측) |
| 프런트 · 위험 | 부트스트랩 3 CSS · 마크업(`navbar-toggle`, `collapse`)이 그대로 남는다. 새 판에서 CSS를 바꿀 이유는 없다 | `templates/includes/head.html:27` | 메뉴 · 레이아웃 |
| 데이터 · 위험 | DB(`bakerydemodb`)는 옛 Wagtail의 마이그레이션 기록을 갖고 있다. 새 판의 마이그레이션(Wagtail · 이 앱의 16개)이 돌아야 한다. 되돌리려면 복사본이 필요하다 | `settings/base.py:119` · 키트 DB `bakerydemodb` | 데이터(페이지 30 · 이미지 37) |
| 데이터 · 위험 | 이미지 파일은 DB 밖 `bakerydemo/media/`에 있고(`MEDIA_ROOT`), DB에는 파일 경로만 있다. 판을 올려도 이 폴더는 그대로 둬야 한다 | `settings/base.py:172~173` · `bakerydemo/media/` | 데이터(이미지 37개) |
| 테스트 | 테스트가 하나도 없다. 올리다 깨져도 알려 줄 것이 없다 | `find`가 0줄 | 모든 기능 |
| 보안 | 설치된 판에 알려진 취약점이 많다는 교안의 설명이 있지만, 이 환경에서 취약점 검사 도구로 센 값은 없다. 교안은 「100건 넘게, 그 절반이 Pillow」라고 적었다(2026-12-05 기준) | 교안 7장 (직접 세지 않았다 — 추측) | 보안 |
| 보안 | 개발용 `SECRET_KEY`가 저장소에 그대로 있다(예제 사이트의 원래 모습이다) | `settings/base.py:23` | 올리기와 무관 — 참고 |

## 읽는 법

- 「막음」: 이것을 풀지 않으면 목표 판이 설치되거나 서버가 뜨지 않는다.
- 「위험」: 올리면 지킬 기능의 결과가 달라질 수 있다. 테스트로 지켜야 한다.
- 이 표의 「추측」은 새 가상환경에 설치해 `manage.py check` · `makemigrations --check` · 테스트를 돌려 봐야 가려진다.
