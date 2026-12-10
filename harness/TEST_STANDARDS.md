# 테스트 표준 — 기능 중심 테스트의 공통 기준

4부에서 기능 중심 테스트를 만들 때 따르는 기준이다. ID 규칙 · 용어 사전은 `CLAUDE.md`의 「프로젝트 공통 컨벤션」, 기능 목록과 데이터는 `notes/FEATURE_CHECKLIST.md`, 기능-코드-테스트 매핑은 `harness/mapping.json`이 정한다. 이 문서는 그 위에서 테스트를 어떻게 쓰고 늘리는지만 적는다.

## 0. 기술 스택과 기존 구조 (조사 결과)

| 항목 | 지금 | 근거 |
|---|---|---|
| 테스트 도구 | Django 테스트 러너(`manage.py test`, unittest). pytest · factory_boy · parameterized 패키지는 설치돼 있지 않다 | `../setup/lock-2022.txt`에 없음 |
| 기존 테스트 | 0개 | `find . -name 'test*.py' -not -path './.venv/*'` |
| 예제 데이터 | `bakerydemo/base/fixtures/bakerydemo.json`(페이지 30 · 이미지 37) + 이미지 파일 `bakerydemo/base/fixtures/media/` | `base/management/commands/load_initial_data.py` |
| 판 올리기 | 같은 테스트를 원본(`.venv`)과 새 가상환경(`.venv312`)에서 돌린다 | `harness/CONTRACT.md` |

- **새 패키지를 들이지 않는다.** 올리는 판과 충돌할 수 있고 설치는 묻고 해야 하므로, 표준 라이브러리(`unittest` · `subTest`)와 Django가 주는 것(`TestCase` · `override_settings` · `mail.outbox`)만 쓴다. 이 결정을 바꾸려면 사람이 승인한다(`notes/decisions.md`).
- 테스트는 두 판(원본 · 목표)에서 모두 돌아야 하므로 `wagtail.core`처럼 판에 묶인 import를 테스트 코드에 쓰지 않는다. 화면 · API 응답으로만 확인한다.

## 1. 테스트 설계 원칙

1. **기능 ID가 먼저다.** 테스트는 기능 하나(또는 연계된 몇 개)를 가리킨다. 기능에 ID가 없으면 먼저 `notes/FEATURE_CHECKLIST.md`와 `harness/mapping.json`에 기능을 더한다.
2. **Given–When–Then**. 모든 테스트는 세 구간으로 쓰고 주석 한 줄로 구간을 나눈다.
   ```python
   def test_page_boundary_13(self):
       """T-BREAD-002-FUNC-001 — 빵 13개에서 2쪽에 1개 (F-BREAD-002)"""
       # Given: 빵 13개
       make_breads(13)
       # When: 2쪽을 연다
       page = self.get_page("/breads/?page=2")
       # Then: 1개만 보인다
       self.assertEqual(page.bread_names(), ["…"])
   ```
3. **관측 가능한 동작만 검증한다.** 유저가 보는 글 · 순서 · 링크 · 상태 코드, API의 JSON 키와 값만 본다. 내부 함수 · 클래스 · 쿼리 모양 · HTML의 세부 속성은 보지 않는다(판이 바뀌어도 깨지지 않게).
4. **기대값은 원본이 낸 출력이다.** 「옳은 동작」이 아니라 「지금 동작」을 지킨다. 원본의 버그도 지키되 `notes/FEATURE_CHECKLIST.md` 6절 번호(S1…)를 테스트에 적어 표시한다. 기대값은 `tests/expected/`에 한 번만 쓴다.
5. **테스트 ID 표기**: 테스트 메서드의 첫 줄 docstring 맨 앞에 `T-{DOMAIN}-{NNN}-{TYPE}-{NNN}`을 적는다(Python 이름에는 `-`를 못 쓰기 때문이다). `check_mapping.py`가 파일 안의 ID와 `harness/mapping.json`을 맞춰 본다.

## 2. Fixture (환경 준비 · 정리 공통화)

위치(제안): `tests/base.py`의 `BakeryTestCase`와 `tests/fixtures.py`.

| 책임 | 기준 |
|---|---|
| 테스트 DB 초기화 | `django.test.TestCase`로 테스트마다 트랜잭션을 되돌린다. 테스트끼리 데이터를 공유하지 않는다 |
| 예제 데이터 | `setUpTestData`에서 `bakerydemo.json`을 한 번 넣는다(클래스 안에서 공유). 테스트가 바꾼 것은 트랜잭션과 함께 사라진다 |
| 시각 고정 | 영업 상태(`F-LOC-003`)처럼 시각에 기대는 기능용 `frozen_now(...)`. `LocationPage.is_open`은 `datetime.now()`를 직접 부르므로 `bakerydemo.locations.models.datetime`을 바꿔 끼운다. `timezone.now` 고정만으로는 안 고정된다 |
| 메일 | Django 테스트 러너가 메모리 백엔드로 바꾼다(`mail.outbox`). 문의 기능에서 발송 확인 |
| 미디어 | 테스트마다 임시 `MEDIA_ROOT`. 원본 `bakerydemo/media/`를 쓰지 않는다 |
| 검색 색인 | 예제 데이터를 넣은 뒤 색인을 만든다(방법은 4부에서 원본으로 확인) |
| 독립성 · 재현성 | 테스트 순서에 기대지 않는다. 시각 · 난수 · 외부 네트워크에 기대지 않는다 |

## 3. Factory (데이터 생성 공통화)

위치(제안): `tests/factories/` 아래 도메인별 파일(`blog.py` · `breads.py` · `locations.py` · `images.py` · `contact.py`). 패키지 없이 함수로 만든다.

- 기본값을 모두 갖춘 한 줄 생성 함수를 둔다: `make_bread(name="Test bread", origin=["Japan"], bread_type="Sweet bun", **overrides)`.
- 속성 재정의는 키워드 인자로 한다. 의존 데이터(원산지 · 종류 · 부모 페이지)는 없으면 만들고 있으면 재사용한다.
- 복수 생성은 `make_breads(n)`처럼 감싸 두고 중복 슬러그 · 정렬 충돌(같은 `first_published_at`)이 나지 않게 값을 만든다.
- 예제 데이터로 못 보는 경계(빵 12 · 13개, 검색 결과 10 · 11건, 영업 시각 경계)는 Factory로 만든다.
- 같은 기능의 두 번째 테스트부터는 새 데이터를 만들기 전에 **기존 Factory를 먼저 찾는다.** 같은 일을 하는 Factory가 둘 생기면 리뷰에서 막는다.

## 4. Parameterized Testing (입력과 기대값 늘리기)

- 실행 · 검증 흐름이 같고 입력과 기대 결과만 다르면 한 테스트에서 표를 돌린다: `unittest`의 `subTest`.
- 입력 표의 한 행은 `(case_id, 입력, 기대 결과, 분류)`이고, 분류는 `정상` · `경계` · `직전` · `직후` · `비정상` · `누락` · `상태`다.
  ```python
  CASES = [
      ("T-BREAD-002-FUNC-001/c1", 11, 1, "직전"),
      ("T-BREAD-002-FUNC-001/c2", 12, 1, "경계"),
      ("T-BREAD-002-FUNC-001/c3", 13, 2, "직후"),
  ]
  for case_id, bread_count, pages, kind in CASES:
      with self.subTest(case_id, kind=kind):
          ...
  ```
- 케이스를 늘릴 때는 **표에 행을 더하는 것만으로** 끝나야 한다. 새 테스트 메서드를 복사하지 않는다.
- 표는 테스트 파일 위쪽에 두고, 기대값이 원본 출력이면 `tests/expected/`의 파일에서 읽는다.
- 경계 기능은 결과가 바뀌는 값과 한 칸 넘은 값을 모두 넣는다. 한쪽만 있으면 조건이 한 칸 어긋난 코드가 통과한다.

## 5. 기능-코드-테스트 매핑과 선별 실행

1. `harness/mapping.json`이 기능 → 소스코드(`sources`) · 연계(`depends_on`) · 테스트(`tests`)의 다대다 관계를 가진다. 한 테스트가 여러 기능을 검증하면 `features`에 모두 적는다.
2. 코드 · 테스트 · 기능을 바꾸면 같은 변경에서 `mapping.json`과 `notes/FEATURE_CHECKLIST.md`를 갱신한다. 어긋남은 `python3 harness/check_mapping.py`가 오류로 알린다(ID 중복 · 형식 위반 · 사전에 없는 말 · 누락 · 끊어진 참조 · 삭제된 ID 재사용).
3. 변경 영향 선별: `python3 harness/check_mapping.py select --base <기준점 태그>`가 `git diff`로 바뀐 파일을 찾고, 직접 맞는 기능 + 그 기능에 바로 기대는 기능(한 단계)의 테스트만 고른다. `--run`을 붙이면 실행한다.
4. **영향 범위를 확정할 수 없으면 전체 실행**: 어느 기능에도 매핑되지 않은 코드 파일이 바뀌었거나, `full_run_triggers`(의존성 · 설정 · 마이그레이션 · 예제 데이터 · 공통 Fixture/Factory · `mapping.json`)가 바뀌었거나, 매핑 검사가 오류이면 전체를 돌린다.
5. **최종 통합 전에는 항상 전체 회귀**: `select --all --run`(또는 `manage.py test`). 판 올리기는 매핑에 없는 파일이 많이 바뀌므로 선별이 아니라 전체 실행이 기본이다.
6. 기준점 커밋 뒤에는 `tests/`와 기대값을 고치지 않는다. 테스트가 틀려 보이면 멈추고 사람에게 묻는다(`CLAUDE.md` 「공통 규칙」).

## 6. 리뷰 · 하네스 점검 대상

리뷰(`review-diff`)와 `check_mapping.py`가 다음을 본다.

- 테스트에 기능 ID · 테스트 ID가 없거나 `mapping.json`과 어긋난다
- Given–When–Then 구간이 없다, 내부 구현(쿼리 · 함수 이름 · HTML 세부)을 검증한다
- 같은 일을 하는 Fixture · Factory가 새로 생겼다(재사용 우선 위반)
- 같은 흐름의 테스트 메서드를 복사했다(Parameterized로 늘려야 한다)
- 기대값 파일이 기준점 뒤에 바뀌었다
