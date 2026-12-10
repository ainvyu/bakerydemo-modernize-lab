#!/usr/bin/env python3
"""기능-소스코드-테스트 매핑 검사 · 영향 테스트 선별 도구 (표준 라이브러리만 쓴다).

    python3 harness/check_mapping.py                 # 매핑 검사: ID 형식 · 중복 · 누락 · 끊어진 참조
    python3 harness/check_mapping.py --strict        # 테스트 없는 기능도 오류로 본다
    python3 harness/check_mapping.py select --base legacy-start      # git diff로 영향받는 테스트를 고른다
    python3 harness/check_mapping.py select --files bakerydemo/breads/models.py
    python3 harness/check_mapping.py select --base legacy-start --run --python .venv/bin/python
    python3 harness/check_mapping.py select --all    # 전체 회귀(최종 통합 전)
    python3 harness/check_mapping.py sync-tests      # 테스트 docstring에서 mapping.json의 테스트 목록을 갱신

규칙은 CLAUDE.md 「프로젝트 공통 컨벤션」과 harness/TEST_STANDARDS.md에 있다. 이 도구는 파일을 고치지 않는다.
"""

import argparse
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAPPING = ROOT / "harness" / "mapping.json"
CHECKLIST = ROOT / "notes" / "FEATURE_CHECKLIST.md"
TEST_ID = re.compile(r"T-[A-Z]+-\d{3}-[A-Z]+-\d{3}")
FEATURE_ID = re.compile(r"F-[A-Z]+-\d{3}")
CODE_SUFFIXES = (".py", ".html", ".js", ".css", ".json", ".txt")


def load():
    return json.loads(MAPPING.read_text(encoding="utf-8"))


def test_files_on_disk():
    """tests/ 아래 테스트 파일과 그 안에 적힌 테스트 ID."""
    found = {}
    tests_dir = ROOT / "tests"
    if tests_dir.exists():
        for path in sorted(tests_dir.rglob("test*.py")):
            ids = sorted(set(TEST_ID.findall(path.read_text(encoding="utf-8"))))
            found[str(path.relative_to(ROOT))] = ids
    return found


def validate(strict=False):
    m = load()
    errors, warnings = [], []
    fpat, tpat = re.compile(m["id_patterns"]["feature"]), re.compile(m["id_patterns"]["test"])
    domains, types = set(m["dictionary"]["domains"]), set(m["dictionary"]["types"])
    retired = set(m.get("retired_ids", []))

    # 1) 기능
    seen = set()
    for f in m["features"]:
        fid = f["id"]
        if not fpat.match(fid):
            errors.append(f"[형식 위반] 기능 ID {fid}")
            continue
        if fid in seen:
            errors.append(f"[중복] 기능 ID {fid}")
        seen.add(fid)
        if fid in retired:
            errors.append(f"[재사용 금지] 삭제된 ID {fid}를 다시 썼다")
        dom = fid.split("-")[1]
        if dom not in domains:
            errors.append(f"[사전에 없는 도메인] {fid}의 {dom}")
        if f.get("domain") != dom:
            errors.append(f"[불일치] {fid}의 domain 필드 {f.get('domain')}와 ID의 {dom}")
        for src in f["sources"]:
            if not (ROOT / src).exists():
                errors.append(f"[끊어진 참조] {fid}의 소스 {src}가 없다")
        for dep in f.get("depends_on", []):
            if dep not in {x["id"] for x in m["features"]}:
                errors.append(f"[끊어진 참조] {fid}의 depends_on {dep}가 없다")
    fset = seen

    # 2) 체크리스트 문서와 동기화
    if CHECKLIST.exists():
        doc = set(re.findall(r"^### (F-[A-Z]+-\d{3}) ", CHECKLIST.read_text(encoding="utf-8"), flags=re.M))
        for fid in sorted(fset - doc):
            errors.append(f"[누락] {fid}가 notes/FEATURE_CHECKLIST.md에 없다")
        for fid in sorted(doc - fset):
            errors.append(f"[누락] {fid}가 harness/mapping.json에 없다")
    else:
        errors.append("[누락] notes/FEATURE_CHECKLIST.md가 없다")

    # 3) 테스트
    tseen, mapped_features = set(), set()
    disk = test_files_on_disk()
    for t in m["tests"]:
        tid = t["id"]
        if not tpat.match(tid):
            errors.append(f"[형식 위반] 테스트 ID {tid}")
            continue
        if tid in tseen:
            errors.append(f"[중복] 테스트 ID {tid}")
        tseen.add(tid)
        if tid in retired:
            errors.append(f"[재사용 금지] 삭제된 ID {tid}를 다시 썼다")
        _, dom, num, typ, _ = tid.split("-")
        if dom not in domains:
            errors.append(f"[사전에 없는 도메인] {tid}")
        if typ not in types:
            errors.append(f"[사전에 없는 TYPE] {tid}의 {typ}")
        if f"F-{dom}-{num}" not in fset:
            errors.append(f"[끊어진 참조] {tid}의 주 기능 F-{dom}-{num}이 없다")
        if not t.get("features"):
            errors.append(f"[누락] {tid}가 검증하는 기능을 적지 않았다")
        for fid in t.get("features", []):
            if fid not in fset:
                errors.append(f"[끊어진 참조] {tid}가 없는 기능 {fid}를 가리킨다")
            mapped_features.add(fid)
        path = t.get("file", "")
        if path not in disk:
            errors.append(f"[끊어진 참조] {tid}의 파일 {path}가 없다")
        elif tid not in disk[path]:
            errors.append(f"[끊어진 참조] {path} 안에 {tid}가 적혀 있지 않다")
    for path, ids in disk.items():
        for tid in ids:
            if tid not in tseen:
                errors.append(f"[누락] {path}의 {tid}가 harness/mapping.json에 없다")
    for f in m["features"]:
        listed = f.get("tests", [])
        for tid in listed:
            if tid not in tseen:
                errors.append(f"[끊어진 참조] {f['id']}의 tests {tid}가 없다")
        if f["id"] not in mapped_features and not listed:
            (errors if strict else warnings).append(f"[테스트 없음] {f['id']} {f['name']}")

    return m, errors, warnings


def affected_tests(m, changed):
    """바뀐 파일 → (영향받는 테스트 파일 집합, 전체 실행이 필요한 이유 또는 None, 설명 줄들)."""
    notes = []
    triggers = m["full_run_triggers"]
    code_changed = []
    for path in changed:
        if any(fnmatch.fnmatch(path, pat) or path == pat for pat in triggers):
            return None, f"전체 실행 대상 파일이 바뀌었다: {path}", notes
        if path.endswith(CODE_SUFFIXES) and not path.startswith(("notes/", "docs/", ".claude/")) and not path.endswith(".md"):
            code_changed.append(path)

    tests_by_id = {t["id"]: t for t in m["tests"]}
    direct = set()
    test_files = set()
    for path in code_changed:
        if path.startswith("tests/"):
            hit = [t for t in m["tests"] if t["file"] == path]
            if not hit:
                return None, f"매핑에 없는 테스트 파일이 바뀌었다: {path}", notes
            test_files.add(path)
            notes.append(f"{path} → 테스트 파일이 직접 바뀜")
            continue
        hit = [f["id"] for f in m["features"] if path in f["sources"]]
        if not hit:
            return None, f"어느 기능에도 매핑되지 않은 파일이 바뀌었다: {path}", notes
        notes.append(f"{path} → {', '.join(hit)}")
        direct.update(hit)

    # 직접 영향받은 기능에 바로 기대는 기능(depends_on 역방향, 한 단계만)도 함께 고른다.
    # 단계를 이어 가면 연계가 양방향으로 적혀 있어 거의 모든 기능이 골라지므로 한 단계로 멈춘다.
    affected = set(direct)
    for f in m["features"]:
        if set(f.get("depends_on", [])) & direct:
            affected.add(f["id"])
    if affected - direct:
        notes.append("연계 기능으로 확대(한 단계): " + ", ".join(sorted(affected - direct)))

    for t in m["tests"]:
        if set(t["features"]) & affected:
            test_files.add(t["file"])
    for f in m["features"]:
        if f["id"] in affected:
            for tid in f.get("tests", []):
                if tid in tests_by_id:
                    test_files.add(tests_by_id[tid]["file"])
    return test_files, None, notes


def git_changed(base):
    def run(*args):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    names = set(run("diff", "--name-only", base))
    names |= set(run("ls-files", "-o", "--exclude-standard"))
    return sorted(n for n in names if n)


def label_of(path):
    return path[:-3].replace("/", ".")


DOC_RE = re.compile(r'"""(T-[A-Z]+-\d{3}-[A-Z]+-\d{3}) — (.*?) \(((?:F-[A-Z]+-\d{3}(?:, )?)+)\)"""')


def cmd_sync(_args):
    """tests/ 아래 테스트의 첫 줄 docstring(`T-… — 설명 (F-…, F-…)`)에서 테스트 목록을 읽어 mapping.json의 tests · 기능별 tests를 맞춘다."""
    m = load()
    found = []
    for path in sorted((ROOT / "tests").rglob("test*.py")):
        for tid, summary, feats in DOC_RE.findall(path.read_text(encoding="utf-8")):
            found.append({"id": tid, "file": str(path.relative_to(ROOT)), "summary": summary, "features": feats.split(", ")})
    m["tests"] = found
    by_feature = {}
    for t in found:
        for fid in t["features"]:
            by_feature.setdefault(fid, []).append(t["id"])
    for f in m["features"]:
        f["tests"] = sorted(by_feature.get(f["id"], []))
    MAPPING.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[동기화] 테스트 {len(found)}개 · 테스트가 있는 기능 {sum(1 for f in m['features'] if f['tests'])}/{len(m['features'])}개")
    return 0


def cmd_select(args):
    m, errors, _ = validate()
    if errors:
        print("매핑 검사에 오류가 있어 선별하지 않고 전체 실행으로 본다:", *errors[:5], sep="\n  ")
        files, reason = None, "매핑 오류"
        notes = []
    elif args.all:
        files, reason, notes = None, "--all(최종 통합 전 전체 회귀)", []
    else:
        changed = args.files or git_changed(args.base)
        if not changed:
            print("바뀐 파일이 없다. 실행할 테스트가 없다.")
            return 0
        files, reason, notes = affected_tests(m, changed)
    for line in notes:
        print("  ·", line)
    if files is None:
        print(f"[전체 실행] {reason}")
        labels = []
    else:
        labels = sorted(label_of(p) for p in files)
        print(f"[선별 실행] 테스트 파일 {len(labels)}개: {' '.join(labels) if labels else '(없음)'}")
    cmd = [args.python, "manage.py", "test", *labels]
    print("명령:", " ".join(cmd))
    if args.run:
        return subprocess.run(cmd, cwd=ROOT).returncode
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    p.add_argument("--strict", action="store_true", help="테스트 없는 기능도 오류로 본다")
    sub.add_parser("sync-tests", help="테스트 파일의 docstring에서 mapping.json의 테스트 목록을 맞춘다")
    s = sub.add_parser("select", help="git diff로 영향받는 테스트 선별")
    s.add_argument("--base", default="HEAD", help="비교할 커밋 · 태그(기본 HEAD)")
    s.add_argument("--files", nargs="*", help="git 대신 바뀐 파일을 직접 준다")
    s.add_argument("--all", action="store_true", help="전체 회귀")
    s.add_argument("--run", action="store_true", help="고른 테스트를 실행한다")
    s.add_argument("--python", default=".venv/bin/python")
    args = p.parse_args()
    if args.cmd == "select":
        return cmd_select(args)
    if args.cmd == "sync-tests":
        return cmd_sync(args)
    m, errors, warnings = validate(args.strict)
    print(f"[매핑 검사] 기능 {len(m['features'])}개 · 테스트 {len(m['tests'])}개")
    for w in warnings:
        print("  경고", w)
    for e in errors:
        print("  오류", e)
    print("[결과]", "통과" if not errors else f"오류 {len(errors)}개", f"· 경고 {len(warnings)}개")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
