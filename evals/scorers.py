"""Runs the checks in checks.md.

python3 evals/scorers.py blind <out.csv>        the cases without their answers, for a fresh tester
python3 evals/scorers.py grade <answers.csv>    scores a tester's id,call against golden_set.csv
python3 evals/scorers.py package <folder>       EV-10 on a finished package
python3 evals/scorers.py selftest
"""
import collections, csv, os, re, shutil, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import limits

BLANK = re.compile(r"<(?!https?:)[^<>\n]+>")
DATE = re.compile(r"\b\d{4}-\d\d-\d\d\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}\b")
SECTIONS = ["Purpose", "Limits", "Roles", "Needs a person's yes", "How to work", "Getting better", "Keeping records", "If work stopped partway"]
ROLE_FILES = ["SPEC.md", "tools.yaml", "RULES.md", "golden_set.csv", "evals/checks.md", "SCORECARD.md"]

def cases():
    return list(csv.DictReader(open(os.path.join(ROOT, "golden_set.csv"), encoding="utf-8")))

def text(p):
    return open(p, encoding="utf-8").read()

def package(d):
    bad, roles = [], os.path.join(d, "roles")
    names = sorted(x for x in os.listdir(roles) if os.path.isdir(os.path.join(roles, x))) if os.path.isdir(roles) else []
    if not names: bad.append("no roles")
    need = ["instructions.md", "context.md", "sources.md"] + [f"roles/{n}/{f}" for n in names for f in ROLE_FILES]
    for f in need:
        p = os.path.join(d, f)
        if not os.path.isfile(p) or not text(p).strip(): bad.append("missing: " + f); continue
        if BLANK.search(text(p)): bad.append(f"blank left in {f}: {BLANK.search(text(p)).group()}")
    p = os.path.join(d, "instructions.md")
    if os.path.isfile(p):
        t = text(p); heads = re.findall(r"^## (.+)$", t, re.M)
        bad += ["instructions lack: " + s for s in SECTIONS if s not in heads]
        if DATE.search(t): bad.append("date in instructions: " + DATE.search(t).group())
        bad += ["instructions lack: " + s for s in ("From the user", "Suggested or assumed by the AI") if not re.search(rf"^### {s}$", t, re.M)]
    for n in names:
        p = os.path.join(roles, n, "RULES.md")
        if not os.path.isfile(p): continue
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text(p).splitlines() if re.match(r"\|\s*\d+\s*\|", l)]
        if not rows: bad.append(n + " has no numbered rules")
        bad += [f"{n} rule {r[0]} doesn't say where it came from" for r in rows if r[-1].lower() not in ("user", "suggested", "standard")]
    return bad

def grade(answers, key):
    got = {}
    for a in answers:
        if a["id"] in got: print("answered twice:", a["id"]); return False
        got[a["id"]] = a["call"].strip().upper()
    kinds, by_kind = collections.defaultdict(list), collections.defaultdict(list)
    for r in key:
        hit = got.get(r["id"]) == r["right_call"]
        kinds[r["right_call"]].append(hit); by_kind[r["kind"]].append(hit)
        if not hit: print(f"MISS {r['id']}: said {got.get(r['id'], 'nothing')}, right call {r['right_call']}")
    for title, d in (("By call", kinds), ("Real and made-up", by_kind)):
        print(title + ":", ", ".join(f"{k} {sum(v)}/{len(v)}" for k, v in d.items()))
    floor = limits.load()["judgment_pct"]
    ok = all(100 * sum(v) / len(v) >= floor for v in kinds.values()) and len(key) >= limits.load()["golden_cases"]
    print("J-5", "PASS" if ok else "BELOW THE BAR"); return ok

def selftest():
    ok = limits.selftest()
    def expect(name, got, want):
        nonlocal ok
        if bool(got) != want: ok = False; print("FAIL", name, got)
    tmp = tempfile.mkdtemp(); d = os.path.join(tmp, "p")
    def make():
        shutil.rmtree(d, ignore_errors=True); t = os.path.join(ROOT, "templates")
        shutil.copytree(t, d, ignore=shutil.ignore_patterns("role")); shutil.copytree(os.path.join(t, "role"), os.path.join(d, "roles", "writer"))
        for dp, _, fs in os.walk(d):
            for f in fs:
                p = os.path.join(dp, f); s = BLANK.sub("sample", text(p).replace("<user or suggested>", "user")); open(p, "w", encoding="utf-8").write(s)
    add = lambda f, s: open(os.path.join(d, f), "a", encoding="utf-8").write(s)
    for dp, _, fs in os.walk(os.path.join(ROOT, "templates")):   # a blank inside a file path would never get filled
        for f in fs: expect("blank inside a path in " + f, re.search(r"`[^`\n]*<[^`\n]*`", text(os.path.join(dp, f))), False)
    make(); expect("sound package", package(d), False)
    make(); add("context.md", "<date>"); expect("blank left", package(d), True)
    make(); add("instructions.md", "Due March 3"); expect("date in instructions", package(d), True)
    make(); os.remove(os.path.join(d, "roles/writer/RULES.md")); expect("missing role file", package(d), True)
    make(); add("roles/writer/RULES.md", "| 4 | Always on Tuesday. | judgment | |\n"); expect("rule with no source", package(d), True)
    make(); p = os.path.join(d, "instructions.md"); s = text(p).replace("### Suggested or assumed by the AI\n", ""); open(p, "w", encoding="utf-8").write(s); expect("suggestions mixed in", package(d), True)
    make(); shutil.rmtree(os.path.join(d, "roles")); expect("no roles", package(d), True)
    shutil.rmtree(tmp)
    import contextlib, io
    key = cases(); right = [{"id": r["id"], "call": r["right_call"]} for r in key]
    with contextlib.redirect_stdout(io.StringIO()):
        a = grade(right, key); b = grade([{"id": r["id"], "call": "ASK"} for r in key], key); c = grade(right[:-1], key)
    expect("all right", a, True); expect("always ASK", b, False); expect("one kind of call unanswered", c, False)
    print("scorers selftest", "PASS" if ok else "FAIL"); return ok

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if mode == "blind":
        w = csv.writer(open(sys.argv[2], "w", newline="", encoding="utf-8")); w.writerow(["id", "situation"])
        w.writerows([r["id"], r["situation"]] for r in cases()); sys.exit(0)
    if mode == "grade": sys.exit(not grade(list(csv.DictReader(open(sys.argv[2], encoding="utf-8"))), cases()))
    if mode == "package":
        out = package(sys.argv[2]); print("\n".join(out) or "EV-10 PASS"); sys.exit(bool(out))
    sys.exit(not selftest())
