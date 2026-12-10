# bakerydemo 현대화 챌린지

Wagtail 공식 예제 사이트 bakerydemo(2022-04-11 원본)를 현행 판으로 올린다. 판을 올리는 동안 유저가 쓰는 기능은 그대로여야 한다.

## 목표

- Wagtail 8.1 · Django 6 · Python 3.12로 올린다. 지금 판: Wagtail 2.16.3 · Django 4.0.10 · Python 3.10.22(`.venv`)
- 지킬 것은 `notes/request.md`의 「유지할 기능」이다. 유저가 쓰는 화면과 외부 연동 API(`/api/v2/pages/`)만 다룬다. 관리 화면(`/admin/`)은 범위 밖이다.
- 완료 조건: ① 목표 판으로 돈다 ② 기능 중심 테스트가 모두 통과하고 화면이 원본과 같다 ③ API 응답과 DB의 페이지 · 이미지 수가 그대로다 ④ 기준점과 올린 결과가 커밋돼 있다

## 실행 환경

가상환경을 활성화하지 않고 앱 Python을 경로로 부른다. 명령은 `bakerydemo` 폴더(저장소 맨 위)에서 실행한다.

| 하는 일 | 명령 (macOS · Linux) |
|---|---|
| 앱 Python (원본) | `.venv/bin/python` — 원본 가상환경은 바꾸지 않는다 |
| 서버 | `.venv/bin/python manage.py runserver 8040` → http://127.0.0.1:8040/ |
| 테스트 | `.venv/bin/python manage.py test` |
| 경고까지 보며 테스트 | `.venv/bin/python -Wa manage.py test` |
| Django 점검 | `.venv/bin/python manage.py check` |
| 빠진 마이그레이션 | `.venv/bin/python manage.py makemigrations --check --dry-run` |
| 새 가상환경(키트 Python 3.12) | `../.tools/python/cpython-3.12.16-*/bin/python3 -m venv .venv312` |
| 판 확인 | `.venv312/bin/python -m pip show wagtail django` |
| DB 복사 · 되돌리기 | `cp bakerydemodb ../bakerydemodb.before` · `cp ../bakerydemodb.before bakerydemodb` |

- 새 가상환경으로 올린 뒤에는 이 표의 `.venv`를 `.venv312`로 바꾼다.
- 가상환경에 설치하기 전에 서버를 끈다.
- 이 저장소 밖에 파일을 만들지 않는다. 단 DB 백업(`../bakerydemodb.before`)은 예외다.
- 답과 보고는 한국어로 쓴다.

## 폴더 규칙

| 폴더 · 파일 | 역할 | Claude 권한 |
|---|---|---|
| `notes/` | 메모: 요청 · 체크리스트(`keep.md` · `FEATURE_CHECKLIST.md`) · 차이 분석(`gap.md`) · 문제(`problems.md`) · 판단(`decisions.md`) · 점검(`hole-check.md`) | 묻지 않고 쓴다 |
| `harness/` | 검증 기준(`CONTRACT.md`) · 테스트 표준(`TEST_STANDARDS.md`) · 기능-코드-테스트 매핑(`mapping.json`) · 매핑 검사 · 선별 실행 도구(`check_mapping.py`) | 기준점 커밋 전에 만들고 고친다. 그 뒤로는 묻고 고친다 |
| `tests/expected/` | 기능 중심 테스트의 기대값 | 고치지 않는다 |
| `tests/` 그 밖 | 기능 중심 테스트 | 기준점 커밋 전에만 쓴다. 그 뒤로 고치지 않는다 |
| `requirements/` · `.claude/` | 의존성 목록 · 스킬 · 권한 설정 | 고칠 때마다 묻는다 |
| `bakerydemo/` · `manage.py` | 앱 코드 | 올리는 단계에서 필요한 만큼 고친다 |
| `.venv/` · `bakerydemodb` | 원본 가상환경 · 예제 DB | 고치지 않는다(DB는 올리는 단계에서만, 복사본을 만든 뒤) |

## 공통 규칙

- 목표 판으로 한 번에 올린다. 새 가상환경에 목표 판을 설치하고, 테스트가 모두 통과할 때까지 고친다.
- 테스트가 실패하면 테스트와 기대값은 그대로 두고 멈춘다. 무엇이 깨졌는지 원인부터 보고한다. 원인을 확인하기 전에 고치지 않는다.
- 기대값은 지금 사이트(2022년 원본)가 실제로 내는 결과다. 맞춰 고치지 않는다.
- 새 판이 원본의 버그를 고쳐 결과가 달라지면 임의로 정하지 않고 사람에게 묻는다. 정한 판단은 `notes/decisions.md`에 까닭과 함께 한 줄씩 적는다.
- 패키지 설치(`pip`) · 의존성 파일 수정은 실행 전에 묻는다.
- 커밋과 태그는 참여자가 한다. 요청받지 않으면 `git commit` · `git tag` · `git push`를 하지 않는다. git은 가상환경과 DB를 되돌리지 않는다.
- 원인에 직접 관련된 코드만, 어떤 입력에도 맞는 일반적인 코드로 고친다. 테스트 데이터에 맞춘 분기나 상수는 테스트를 속이는 것이다.

## 프로젝트 공통 컨벤션

- **기능 ID**: `F-{DOMAIN}-{NNN}` (예 `F-BLOG-001`). **테스트 ID**: `T-{DOMAIN}-{NNN}-{TYPE}-{NNN}` (예 `T-BLOG-001-FUNC-001`). 대문자 영문과 3자리 숫자를 쓴다. 테스트 ID의 `{DOMAIN}-{NNN}`은 주 검증 대상 기능과 같다.
- **승인된 용어 사전**: DOMAIN = `NAV`(메뉴 · 푸터) · `PAGE`(홈 · 소개 · 404 · 사이트맵) · `BLOG` · `BREAD` · `LOC`(매장) · `SEARCH` · `CONTACT` · `API` · `DATA` · `GALLERY`. TYPE = `FUNC`(기능) · `INT`(기능 간 연계) · `REG`(회귀 · 원본 버그 고정) · `PERF`(성능). 사전에 없는 말은 사람이 승인하기 전에 쓰지 않는다(`harness/mapping.json`의 `dictionary`).
- **ID는 한 번 붙이면 불변이다.** 리팩터링 · 파일 이동 · 함수명 변경에도 유지하고, 삭제한 ID는 `harness/mapping.json`의 `retired_ids`에 옮겨 다시 쓰지 않는다.
- 모든 테스트는 검증하는 기능 ID를 적는다. 한 테스트가 여러 기능을 검증하면 다대다로 `harness/mapping.json`에 기록한다.
- 기능 · 테스트를 더하거나 바꾸거나 지우면 `harness/mapping.json`과 `notes/FEATURE_CHECKLIST.md`를 함께 고친다. ID 중복 · 형식 위반 · 누락 · 끊어진 참조는 `harness/check_mapping.py`가 잡는다.
- 테스트 표준(Given–When–Then · Fixture · Factory · Parameterized · 선별 실행)은 `harness/TEST_STANDARDS.md`를 따른다. 여기에 다시 적지 않는다.

## 보고 형식

1. 결론 한 줄
2. 근거가 있는 표: 구분 | 항목 | 결과 | 근거(파일:줄 또는 명령 출력)
3. 사람이 판단할 것 1~3줄

- 명령 출력의 요약 줄은 그대로 옮긴다. 직접 확인하지 못한 것은 「추측」이라고 쓴다.
