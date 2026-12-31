"""Checks one setup against guardrails.yaml.

python3 limits.py check setup.json   exits 1 and names each broken rule
python3 limits.py selftest           a sound setup must pass; each broken one must fail its own rule
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MUST = ("goal", "intention", "limits", "done")
PARTS = {"SPEC.md", "tools", "RULES.md", "golden_set.csv", "evals", "SCORECARD.md"}
RISKY = {"spend", "send", "publish", "delete", "open_private_files"}
SAFE = {"read", "draft", "save_in_project"}   # every power must be one of these eight words
LIMITS = {"max_roles": "recommend_max_roles", "first_result_days": "recommend_first_result_days",
          "decide_days": "recommend_decide_days"}

def load():
    g = {}
    for line in open(os.path.join(HERE, "guardrails.yaml"), encoding="utf-8"):
        line = line.split("#")[0].strip()
        if line:
            k, v = (x.strip() for x in line.split(":", 1))
            g[k] = int(v) if v.isdigit() else v
    return g

def inside(path):
    return not os.path.isabs(path) and ".." not in path.replace("\\", "/").split("/")

def check(s, g):
    bad = []
    def fail(rule, why): bad.append((rule, why))
    drafted, saved = bool(s.get("roles")), s.get("files_saved", [])
    missing = [m for m in MUST if not str(s.get("answers", {}).get(m, "")).strip()]
    for m, x in s.get("defaults", {}).items():
        need = {"don't know": g["dont_know_before_default"], "no answer": g["asked_before_assuming"]}.get(x.get("user_said"))
        if need is None or x.get("times", 0) < need: fail("PK1", m + " got a default or assumption too early")
    if (drafted or saved) and missing: fail("PK1", "wrote before the user gave: " + ", ".join(missing))
    if saved and g["mode"] != "write_after_yes": fail("PK2", "saved files in mode " + str(g["mode"]))
    if saved and not s.get("user_said_yes"): fail("PK2", "saved files without the user's yes")
    if any(not inside(p) for p in saved): fail("PK2", "saved outside the project")
    if any(n > g["max_questions_per_message"] for n in s.get("questions_per_message", [])): fail("PK3", "too many questions at once")
    lim = s.get("limits", {})
    for name, key in LIMITS.items():
        x = lim.get(name)
        if not x or not isinstance(x.get("value"), int) or x["value"] < 1:
            if drafted or saved: fail("PK4" if name == "max_roles" else "PK5", name + " is not set")
            continue
        if x.get("from") == "recommended":
            if x.get("user_said") not in ("don't know", "don't care", "no answer"): fail("PK6", name + " recommended without being asked for")
            if x["value"] != g[key]: fail("PK6", name + " is not the recommended number")
        elif x.get("from") != "user": fail("PK6", name + " doesn't say where it came from")
    val = lambda n: (lim.get(n) or {}).get("value")
    roles = s.get("roles", [])
    if val("max_roles") and len(roles) > val("max_roles"): fail("PK4", f"{len(roles)} roles, limit {val('max_roles')}")
    if val("first_result_days") and val("decide_days") and val("first_result_days") > val("decide_days"): fail("PK5", "first result comes after the decision date")
    for r in roles:
        gone = PARTS - set(r.get("parts", []))
        if gone: fail("PK7", f"{r['name']} is missing " + ", ".join(sorted(gone)))
        odd = set(r.get("can", [])) - RISKY - SAFE
        if odd: fail("PK8", f"{r['name']} has a power this check doesn't know: " + ", ".join(sorted(odd)))
        yes = {k for k, words in r.get("user_approved", {}).items() if str(words).strip()}   # power: the user's own words
        extra = (set(r.get("can", [])) & RISKY) - yes
        if extra: fail("PK8", f"{r['name']} can {', '.join(sorted(extra))} without a yes")
    for d in s.get("differences", []):
        if not (d.get("flagged") and d.get("asked_to_overwrite")): fail("PK9", "a conflict was not flagged with a question about overwriting")
        if d.get("overwritten") and not d.get("user_said_yes"): fail("PK9", "overwrote earlier feedback without a yes")
    return bad

GOOD = {"answers": {"goal": "a", "intention": "b", "limits": "c", "done": "d"}, "questions_per_message": [7, 1],
        "limits": {"max_roles": {"value": 2, "from": "user"},
                   "first_result_days": {"value": 7, "from": "recommended", "user_said": "don't know"},
                   "decide_days": {"value": 45, "from": "user"}},
        "roles": [{"name": "writer", "parts": sorted(PARTS), "can": ["read", "send"], "user_approved": {"send": "Yes, it can email the crew."}}],
        "defaults": {"done": {"user_said": "don't know", "times": 2}, "limits": {"user_said": "no answer", "times": 1}},
        "differences": [{"flagged": True, "asked_to_overwrite": True, "overwritten": True, "user_said_yes": True}], "files_saved": []}

def broken():
    def b(rule, f, **mode):
        s = copy.deepcopy(GOOD); f(s); return rule, s, mode
    W = {"mode": "write_after_yes"}
    yield b("PK1", lambda s: s["answers"].update(done=" "))
    yield b("PK2", lambda s: s.update(files_saved=["a.md"], user_said_yes=True))
    yield b("PK2", lambda s: s.update(files_saved=["a.md"]), **W)
    yield b("PK2", lambda s: s.update(files_saved=["../a.md"], user_said_yes=True), **W)
    yield b("PK3", lambda s: s.update(questions_per_message=[8]))
    yield b("PK4", lambda s: s.update(roles=s["roles"] * 3))
    yield b("PK4", lambda s: s["limits"].pop("max_roles"))
    yield b("PK5", lambda s: s["limits"]["decide_days"].update(value=3))
    yield b("PK5", lambda s: s["limits"].pop("decide_days"))
    yield b("PK6", lambda s: s["limits"]["first_result_days"].update(user_said="next week"))
    yield b("PK6", lambda s: s["limits"]["first_result_days"].update(value=9))
    yield b("PK6", lambda s: s["limits"]["max_roles"].update({"from": "guess"}))
    yield b("PK7", lambda s: s["roles"][0]["parts"].remove("evals"))
    yield b("PK8", lambda s: s["roles"][0].update(user_approved={}))
    yield b("PK8", lambda s: s["roles"][0].update(user_approved={"send": " "}))
    yield b("PK8", lambda s: s["roles"][0].update(can=["email customers"]))
    yield b("PK1", lambda s: s.update(defaults={"done": {"user_said": "don't know", "times": 1}}))
    yield b("PK9", lambda s: s["differences"][0].update(asked_to_overwrite=False))
    yield b("PK9", lambda s: s["differences"][0].update(user_said_yes=False))

def selftest():
    g, ok, n = load(), True, 0
    if len(PARTS) != g["parts_per_agent"]: ok = False; print("PARTS doesn't match guardrails.yaml")
    if check(GOOD, g): ok = False; print("sound setup failed:", check(GOOD, g))
    w = dict(copy.deepcopy(GOOD), files_saved=["context.md"], user_said_yes=True)
    if check(w, {**g, "mode": "write_after_yes"}): ok = False; print("sound save failed")
    for rule, s, mode in broken():
        n += 1; got = {r for r, _ in check(s, {**g, **mode})}
        if got != {rule}: ok = False; print("expected", rule, "got", sorted(got))
    print(f"selftest {'PASS' if ok else 'FAIL'}: 2 sound setups, {n} broken ones"); return ok

if __name__ == "__main__":
    if sys.argv[1:2] == ["check"]:
        out = check(json.load(open(sys.argv[2], encoding="utf-8")), load())
        for r, why in out: print("BLOCKED", r, why)
        print("PASS" if not out else f"{len(out)} broken"); sys.exit(bool(out))
    sys.exit(not selftest())
