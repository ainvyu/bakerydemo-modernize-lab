# 올리기 코드 리뷰 (기준점 `baseline-tests` → `774d243`)

`review-diff` 스킬이 이 대화를 모르는 눈으로 읽은 결과다. 리뷰 시각: 2026-12-10.

## 필수 수정

| # | 내용 | 처리 |
|---|---|---|
| 1 | 사람이 승인해 바꾼 기대값 4케이스(`tests/expected/SEARCH.json` q-bread · q-upper · q-plural, `API.json` query-search-bread)가 `notes/keep.md` · `FEATURE_CHECKLIST.md` · `problems.md`와 `harness/CONTRACT.md`(F5)에는 옛 값으로 남아 있었다 | `notes/`의 세 파일은 새 값과 「원본의 오탐이어서 받아들였다」를 적어 고쳤다. `harness/CONTRACT.md`(F5 · 「변경 범위」의 예외 문구)는 harness 파일이라 사람에게 묻고 고친다 |

## 확인한 결과(요약)

- 범위: 바뀐 파일은 앱 코드 · 설정 · 마이그레이션 · 예제 데이터 · 템플릿 · `static/vendor` · `requirements/base.txt` · `notes/` · `tests/expected/` 2개뿐이다. `tests/` 그 밖 · `harness/` · `.claude/` · `bakerydemo/media/` · `runtime.txt` · `manage.py`와 원본 `.venv`(Wagtail 2.16.3 · Django 4.0.10)는 그대로다.
- 목표 판: `.venv312` Python 3.12.16 · Wagtail 8.1.1 · Django 6.0.11, `pip check` 이상 없음.
- 기능: 매핑 검사 `[결과] 통과 · 경고 0개`, `Ran 39 tests … OK`(건너뜀 0), `manage.py check` 이슈 없음.
- 데이터: API 페이지 30 · 이미지 37, `makemigrations` 변경 없음, 검색어 기록 4 · 4건이 새 테이블에 있다.
- 커밋: `baseline-tests`(3aaf2ec) · HEAD `774d243` · 남은 변경 없음.

## 참고

| # | 내용 | 처리 |
|---|---|---|
| 1 | `runtime.txt`가 아직 `python-3.10.2`다 | 사람에게 묻고 3.12로 맞출지 정한다 |
| 2 | 운영 설정(`settings/production.py`)과 `requirements/production.txt`는 이번 판에서 돌지 않을 수 있다(elasticsearch5 백엔드 없음, `STORAGES` 설정 변경, 옛 고정 패키지). 완료 조건(개발 서버) 밖이다 | 이번 범위 밖으로 두고 `notes/decisions.md`에 적는다 |
| 3 | 검색어 기록은 손 SQL로 옮겼다(저장소 코드가 아니다) | 절차를 `notes/decisions.md`에 남겼다 |
| 4 | 원본 `.venv`로 기준점 기대값 회귀는 이번 리뷰에서 돌리지 않았다 | `baseline-tests`를 꺼내 돌린 결과는 최종 보고에 적는다(아래) |
| 5 | FontAwesome 직접 포함 뒤 아이콘이 원본과 같은지 대조 기록이 없었다 | 푸터 · 빵부스러기 아이콘의 CSS가 같은 FontAwesome 4.7이고 새 판에서 글꼴이 로드됨을 확인했다(`document.fonts` 상태 loaded). 원본 화면과의 픽셀 대조는 하지 않았다(추측: 같다) |

## 확인하지 못한 것

- 8040 서버 화면의 원본과의 전체 대조(아이콘 · ☰ 메뉴는 개별로 확인).
- 운영 배포 설정의 동작.
