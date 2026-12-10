# 검증 기준 — bakerydemo를 Wagtail 8.1 · Django 6 · Python 3.12로 올린다

올리기가 끝났을 때 참이어야 하는 것과, 그것을 확인하는 명령이다. 이 문서는 올리기 전에 쓰고, 기준점 커밋 뒤에는 「변경 범위」의 표시한 부분 말고는 고치지 않는다.
근거: `notes/request.md` · `notes/keep.md` · `notes/FEATURE_CHECKLIST.md`(기능 ID) · `notes/gap.md` · `notes/problems.md`. 테스트 작성 기준은 `harness/TEST_STANDARDS.md`, 기능-코드-테스트 매핑은 `harness/mapping.json`

## 목표

| 구성 | 지금(원본, `.venv`) | 목표(새 가상환경 `.venv312`) |
|---|---|---|
| Python | 3.10.22 | 3.12.16 |
| Wagtail | 2.16.3 | 8.1 |
| Django | 4.0.10 | 6(Wagtail 8.1이 허용하는 판. 8.1 메타데이터는 `Django>=5.2` — 6 지원 여부는 공식 지원 표로 확인, 추측) |

- 풀 문제: `notes/problems.md`의 P1 · P2 · P3 · P4(한 번에 함께), P6(테스트, 먼저). P5(☰ 메뉴 프런트)는 이번에 풀지 않는다(`notes/decisions.md`).

## 유지할 기능

`notes/keep.md`의 줄이 기준이다. 4부에서 줄마다 테스트가 붙는다. 기대값은 원본이 실제로 낸 출력이다.

| 번호 | 기능(유저가 하는 일 → 보이는 결과) |
|---|---|
| F1 | 메뉴: 홈과 위 메뉴(Breads · Locations · Blog · Gallery · Contact Us · About)로 화면에 간다. 좁은 화면에서 ☰ 단추로 메뉴가 열린다 |
| F2 | 블로그: `/blog/` 글 6개의 순서가 그대로이고, `/blog/tags/<태그>`가 그 태그의 글만 보인다 |
| F3 | 빵: `/breads/`에 빵 11개와 빵마다 원산지 · 종류가 보인다 |
| F4 | 매장: `/locations/` 6곳과 상세의 영업시간 · 영업 상태 문구가 보인다(시각 고정) |
| F5 | 검색: `/search/?q=bread`가 빵 1 · 글 4를 낸다(원본은 오탐 Bagel을 더해 6개였고, 올린 뒤 새 결과를 사람이 받아들였다 — `notes/decisions.md`) |
| F6 | 문의: `/contact-us/`에서 보내면 감사 화면이 뜬다 |
| F7 | 외부 연동 API: `/api/v2/pages/`의 항목 이름과 값이 그대로다 |
| F8 | 데이터: 페이지 30개 · 이미지 37개가 그대로다 |

## 완료 기준

완료 조건 넷이 모두 참이면 끝이다. 아래 명령은 `bakerydemo` 폴더에서 친다(macOS · Linux).

| 완료 조건 | 확인 명령 | 기대하는 결과 |
|---|---|---|
| 목표 판으로 돈다 | `.venv312/bin/python --version` · `.venv312/bin/python -m pip show wagtail django` · `.venv312/bin/python -m pip check` | Python 3.12.x · Wagtail 8.1 · Django 6 · `pip check`가 충돌 없음 |
| 유저 기능이 그대로다 | `python3 harness/check_mapping.py`(기능-테스트 매핑 검사) · `.venv312/bin/python manage.py test` · `.venv312/bin/python manage.py check` | 매핑 검사가 오류 없이 통과하고(`[결과] 통과`), 테스트가 모두 통과하며 테스트 수가 기준점 때보다 줄지 않았다. 최종 통합 전에는 선별이 아니라 전체 회귀를 돌린다. 새 서버(8040)에서 `notes/keep.md`의 화면이 원본과 같다 |
| API · 데이터가 그대로다 | 같은 테스트 · `/api/v2/pages/` · `/api/v2/images/`의 `total_count` | 30 · 37, 올리기 전과 같다. `makemigrations --check --dry-run`이 「No changes」 |
| 기준점과 올린 결과가 커밋돼 있다 | `git log --oneline` · `git status` · `git tag` | 기준점 태그와 올린 커밋이 있고 남은 변경이 없다 |

- 기준점 때 테스트 수: **39개**(`.venv/bin/python manage.py test` 요약 줄 `Ran 39 tests … OK`, 원본에서 2026-12-10 확인). 이 가운데 브라우저 테스트 1개(`T-NAV-002-FUNC-002`)는 `agent-browser` CLI가 없으면 건너뛰므로, 건너뛴 수는 보고에 적고 새 판에서는 건너뛰지 않았는지 확인한다. 이 줄은 기준점 커밋 때 적었고 이후 고치지 않는다.
- 원본 서버(`.venv`)에서도 같은 테스트가 모두 통과해야 한다(테스트는 원본의 기능을 지킨다).

## 변경 범위

| 구분 | 경로 | 비고 |
|---|---|---|
| 고쳐도 된다(올리는 단계) | `bakerydemo/` 아래의 앱 코드 · 템플릿 · 설정 · 마이그레이션 · `manage.py` | 필요한 만큼만. `bakerydemo/media/`의 파일은 그대로 |
| 고쳐도 된다(묻고) | `requirements/` · `runtime.txt` | 의존성 파일은 고칠 때마다 묻는다 |
| 쓰기만 한다 | `notes/` · `harness/CONTRACT.md`의 「완료 기준」 테스트 수 줄 | 묻지 않고 쓴다 |
| 고치지 않는다 | `tests/expected/` | 기준점 커밋 뒤로 고치지 않는다. 예외 두 번: 4부 기능 고정 때 기대값을 쓴 것, 올린 뒤 사람이 승인해 고친 검색 4케이스(`SEARCH.json` q-bread · q-upper · q-plural, `API.json` query-search-bread — `notes/decisions.md`) |
| 고치지 않는다 | `tests/` 그 밖 | 기준점 커밋 뒤로 고치지 않는다 |
| 고치지 않는다 | `.venv/` · `bakerydemodb`(올리기 전) | 원본 가상환경과 원본 DB. DB는 복사해 둔 뒤 실제 DB 올리기에서만 바꾼다 |
| 커밋하지 않는다 | `.venv*/` · `bakerydemodb` · `.claude/settings.local.json` · `bakerydemo/collect_static/` | `.gitignore`가 이미 무시한다 |

## 하네스 점검 — 구멍이 남았는지 (알림용, 고치지 않았다)

점검 결과와 막을 규칙은 `notes/hole-check.md`에 적었다.
