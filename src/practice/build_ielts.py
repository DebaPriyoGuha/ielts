"""Build data.js for the IELTS Practice App from the content modules."""
import importlib, json, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
_HERE = Path(__file__).resolve().parent
_CANDIDATES = [_HERE.parent / "IELTS Practice App", _HERE.parent.parent / "practice", _HERE.parent]  # local layout, repo layout (src/practice), fallback
OUT = next(p for p in _CANDIDATES if (p / "index.html").exists()) / "data.js"

def load(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError:
        return None

problems = []
from american import MAP as BR2US
US2BR = {v: k for k, v in BR2US.items()}

def add_british(items):
    """Accept British spellings too for typed answers (content uses American spelling)."""
    for it in items:
        if it["kind"] != "gap":
            continue
        extra = []
        for a in it["ans"]:
            words = a.split()
            br = " ".join(US2BR.get(w.lower(), w) for w in words)
            if br.lower() != a.lower() and br not in it["ans"] and br not in extra:
                extra.append(br)
        it["ans"] = list(dict.fromkeys(it["ans"] + extra))

def number_test(tid, parts):
    """Give every item an id and its question number; check 40 marks per test."""
    n = 1
    for p in parts:
        for g in p["groups"]:
            for it in g["items"]:
                it["id"] = f"{tid}_{n}"
                it["n"] = n
                n += 2 if it["kind"] == "multi2" else 1
                if it["kind"] == "match" and not g.get("options"):
                    problems.append(f"{tid} Q{it['n']}: match item without options")
                if it["kind"] == "match" and it["ans"][0] not in [o[0] for o in g["options"]]:
                    problems.append(f"{tid} Q{it['n']}: answer {it['ans']} not in options")
                if it["kind"] in ("mcq", "multi2") and any(a not in [o[0] for o in it["opts"]] for a in it["ans"]):
                    problems.append(f"{tid} Q{it['n']}: answer not in options")
    add_british([it for p in parts for g in p["groups"] for it in g["items"]])
    if n - 1 != 40:
        problems.append(f"{tid}: {n - 1} marks (expected 40)")
    return n - 1

data = dict(listening=[], reading=dict(ac=[], gt=[]), writing=dict(ac1=[], gt1=[], t2=[]), speaking=[])
for k in range(1, 21):
    mod = load(f"listening_t{k}")
    if mod:
        t = dict(id=f"L{k}", title=f"Test {k}", parts=mod.PARTS)
        number_test(t["id"], t["parts"]); data["listening"].append(t)
    for m in ("ac", "gt"):
        mod = load(f"reading_{m}_t{k}")
        if mod:
            t = dict(id=f"R{m.upper()}{k}", title=f"Test {k}", parts=mod.PARTS)
            number_test(t["id"], t["parts"]); data["reading"][m].append(t)
w = load("writing")
if w:
    data["writing"] = dict(ac1=list(w.AC1), gt1=list(w.GT1), t2=list(w.T2))
wx = load("writing_extra")
if wx:
    data["writing"]["ac1"] += wx.AC1; data["writing"]["gt1"] += wx.GT1; data["writing"]["t2"] += wx.T2
s = load("speaking")
if s:
    data["speaking"] = list(s.SETS)
sx = load("speaking_extra")
if sx:
    data["speaking"] += sx.SETS
wm = load("writing_more")
if wm:
    data["writing"]["ac1"] += wm.AC1; data["writing"]["gt1"] += wm.GT1; data["writing"]["t2"] += wm.T2
sm = load("speaking_more")
if sm:
    data["speaking"] += sm.SETS

txt = json.dumps(data, ensure_ascii=False, indent=0)
if chr(0x2014) in txt:
    problems.append("em-dash found")
OUT.write_text("window.IELTS = " + txt + ";\n", encoding="utf-8")
print("listening tests:", len(data["listening"]), "| reading ac:", len(data["reading"]["ac"]), "gt:", len(data["reading"]["gt"]),
      "| writing:", sum(len(v) for v in data["writing"].values()), "| speaking:", len(data["speaking"]))
print("problems:", problems or "none")
