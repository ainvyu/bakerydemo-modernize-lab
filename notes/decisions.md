# 판단 기록

내가 정한 판단을 까닭과 함께 한 줄씩 적는다.

- 2026-12-10 · P5(☰ 메뉴의 jQuery 1.12.4 · bootstrap.js 3.3.7 교체)는 풀지 않는다. 까닭: 완료 조건(Wagtail 8.1 · Django 6 · Python 3.12)에 없고 판 올리기와 독립적이다. ☰ 메뉴는 원본 그대로 지키는 기능(F1)으로만 테스트한다.
- 2026-12-10 · 3부(권한 파일 · 스킬 · 검증 기준)를 끝낸 뒤 4부(기능 중심 테스트 P6 → 한 번에 올리기 P1~P4)로 간다. 까닭: 안내서 순서를 따른다.
- 2026-12-10 · 단계마다 커밋하고 public 저장소(`ainvyu/bakerydemo-modernize-lab`)에 push한다. 까닭: 제출을 위해 GitHub에 올려야 한다.
- 2026-12-10 · 기대값 쓰기 임시 허용: `.claude/settings.json`의 `deny`에서 `Edit(tests/expected/**)` · `Write(tests/expected/**)` 두 줄을 4부 기능 고정 동안만 뺀다. 기대값을 다 쓴 뒤 다시 넣는다(되돌렸는지 `git diff .claude/settings.json`으로 확인). 까닭: `deny`는 `settings.local.json`의 허용보다 우선해서, 임시 허용은 이 두 줄을 빼는 방법뿐이다.
- 2026-12-10 · ☰ 메뉴(F-NAV-002)는 브라우저 테스트로 지킨다. 도구는 pip 패키지가 아니라 이미 설치된 `agent-browser` CLI를 쓴다. 까닭: Playwright를 원본 `.venv`에 설치하면 원본 가상환경이 바뀌고(`CLAUDE.md`), 새 가상환경에도 다시 설치해야 한다. 단점: 전역 CLI에 기대므로 CLI가 없는 환경에서는 건너뛴다(건너뛴 수를 보고에 적는다).
- 2026-12-10 · 문의 폼 등 원본 기대값은 원본 코드(`.venv`)를 테스트 DB로 실행해 꺼낸다. 원본 DB(`bakerydemodb`)에는 제출을 남기지 않는다.
- 2026-12-10 · 기대값을 모두 쓴 뒤 `deny`의 `Edit(tests/expected/**)` · `Write(tests/expected/**)`를 되돌렸다. 기준점 뒤에는 `tests/capture_expected.py`를 실행하지 않는다.
