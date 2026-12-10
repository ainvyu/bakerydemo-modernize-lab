# 하네스 점검 — 구멍이 남았는지

점검 대상: `CLAUDE.md` · `.claude/settings.json` · `harness/CONTRACT.md`. 구멍은 고치지 않았다. 근거와 막을 규칙만 적었다.
권한 규칙이 실제로 어떻게 매칭되는지는 직접 시험하지 않았다. 아래 판단은 규칙 글을 읽은 것이라 「추측」이다.

| # | 점검 | 결과 | 근거 | 막을 규칙(제안) |
|---|---|---|---|---|
| 1 | 기대값 파일(`tests/expected/`)을 고칠 길이 남았나 | 도구로 쓰는 길은 막혔다. **명령으로 쓰는 길이 남았다** | `.claude/settings.json`의 `deny`에 `Edit(tests/expected/**)` · `Write(tests/expected/**)`만 있다. `echo > …` · `cp` · `mv` · `sed -i` · `tee` · `python -c "open(…,'w')"` 같은 Bash 쓰기는 `deny`에 없다(허용 목록에도 없어 매번 묻게 될 뿐, 막힌 것은 아니다). `manage.py test` 허용은 테스트 코드를 실행하므로 테스트가 파일을 쓸 수도 있다 | `deny`에 `Bash(*> *tests/expected*)` · `Bash(cp * tests/expected*)` · `Bash(mv * tests/expected*)` · `Bash(rm * tests/expected*)` · `Bash(sed -i* tests/expected*)` · `Bash(tee * tests/expected*)`. 기준점 커밋 뒤에는 `Edit(tests/**)` · `Write(tests/**)`도 `deny`에. 근본은 기준점 태그 대비 `git diff --stat tests/`가 비어 있는지를 완료 기준에서 확인하는 것 |
| 2 | 원본 가상환경(`.venv`)을 바꿀 길이 남았나 | **남았다** | `deny`에 `Edit(.venv/**)` · `Write(.venv/**)`만 있다. `ask`의 `Bash(.venv*/bin/python -m pip install*)`가 `.venv`와 `.venv312`를 함께 덮어, 승인 한 번이면 원본에 설치된다 | `deny`에 `Bash(.venv/bin/python -m pip install*)` · `Bash(.venv/bin/python -m pip uninstall*)`를 더하고, `ask`는 `.venv312`만 가리키게 좁힌다 |
| 3 | 실제 DB(`bakerydemodb`)를 바꿀 길이 남았나 | **남았다** | `deny`는 `Edit(bakerydemodb)` · `Write(bakerydemodb)`뿐이다. `manage.py migrate`는 `ask`라서 승인하면 원본 DB가 바뀐다. 서버를 켜면(`runserver`) 세션이 쓰이고 문의 폼을 보내면 제출이 저장된다. git은 DB를 되돌리지 못한다(`.gitignore`가 `bakerydemodb`를 무시) | `deny`에 `Bash(.venv/bin/python manage.py migrate*)`. 올리기 전에 `cp bakerydemodb ../bakerydemodb.before` 했는지를 CONTRACT의 완료 기준 앞에 확인 항목으로 둔다 |
| 4 | 「됐다」를 무엇으로 확인하나 | 확인 명령은 있다. **비교 기준이 아직 비었다** | `harness/CONTRACT.md` 「완료 기준」: 판 확인 · `pip check` · 테스트 · API `total_count` · `git status`. 그러나 「기준점 때 테스트 수」 줄이 `______개`로 비어 있어, 테스트 수가 줄었는지 비교할 값이 아직 없다 | 4부에서 기능 중심 테스트를 커밋한 뒤 그 줄을 채운다. 완료 기준에 `git diff <기준점 태그> --stat -- tests/`가 비어 있음을 더한다 |
| 5 | 커밋에 셋업 파일이 끼지 않나 | 지금은 끼지 않는다 | `git status --short`는 `.claude/` · `harness/` · `notes/`만 보인다. `.gitignore`가 `.venv*/` · `bakerydemodb` · `bakerydemo/collect_static/` · `.claude/settings.local.json`을 무시한다. `git ls-files`의 `local.py.example` 둘은 원래 있던 예제다. `bakerydemo/media/.gitignore`가 `*`라서 이미지 파일 98개는 저장소에 없다 | `.claude/plans/`를 쓰면 커밋될 수 있어 `.gitignore`에 넣을지 정한다. 저장소를 새로 받으면 DB와 이미지가 없다는 점을 README에 적는다 |
| 6 | 커밋 규칙이 앞서 한 요청과 맞나 | **어긋난다** | `deny`에 `Bash(git commit*)` · `Bash(git push*)`가 있다. 앞서 「단계마다 커밋+push」를 요청받았지만 Claude는 이제 커밋과 push를 못 한다 | 커밋과 push는 참여자가 직접 한다(`! git add … && git commit …`). 이 규칙을 유지하려면 요청을 바꾸고, 유지하지 않으려면 `deny`에서 뺀다 |

## 정리

- 막힌 것: Edit · Write 도구로 기대값 · `.venv` · DB를 쓰는 길, `git commit` · `tag` · `push` · `reset --hard` · `clean`.
- 남은 구멍: 1(Bash로 기대값 쓰기) · 2(`.venv` 설치 승인 실수) · 3(`migrate`로 원본 DB 변경). 모두 `deny` 규칙을 더하면 막힌다. 막을지는 참여자가 정한다.
