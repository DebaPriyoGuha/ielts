"""Write the current number of IELTS tests into every page and README (run after build_ielts.py, before publish)."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "IELTS Practice App" / "data.js").read_text(encoding="utf-8")[len("window.IELTS = "):].rstrip().rstrip(";"))
N = len(D["listening"]); NA = len(D["reading"]["ac"]); NG = len(D["reading"]["gt"])
W = sum(len(v) for v in D["writing"].values()); S = len(D["speaking"])
WORDS = {4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
         15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty"}
assert N == NA == NG, (N, NA, NG)
num = r"(?:\d+|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)"

def sub(path, pairs):
    p = ROOT / path
    if not p.exists():
        return
    s = p.read_text(encoding="utf-8"); o = s
    for a, b in pairs:
        s = re.sub(a, b, s)
    if s != o:
        p.write_text(s, encoding="utf-8"); print("updated", path)

page = [(rf"\b{num} full tests of Listening", f"{N} full tests of Listening")]
sub("IELTS Practice App/index.html", page)
sub("github/ielts/practice/index.html", page)
sub("github/ielts/index.html", page + [(rf"<span>{num} full tests</span>", f"<span>{WORDS[N]} full tests</span>"), (rf"app with {num} full tests", f"app with {WORDS[N]} full tests"),
     (r"<b>\d+</b><span>Listening questions", f"<b>{N * 40}</b><span>Listening questions"),
     (r"<b>\d+</b><span>Reading questions", f"<b>{(NA + NG) * 40}</b><span>Reading questions"),
     (r"<b>\d+</b><span>Writing tasks", f"<b>{W}</b><span>Writing tasks"), (r"<b>\d+</b><span>Speaking sets", f"<b>{S}</b><span>Speaking sets")])
sub("github/ielts/README.md", [(rf"{num} full tests of Listening", f"{WORDS[N]} full tests of Listening"),
     (r"\| Listening \| \d+ tests, \d+ questions", f"| Listening | {N} tests, {N * 40} questions"),
     (r"\| Reading \| \d+ Academic \+ \d+ General Training tests, \d+ questions", f"| Reading | {NA} Academic + {NG} General Training tests, {(NA + NG) * 40} questions"),
     (r"\| Writing \| \d+ tasks", f"| Writing | {W} tasks"), (r"\| Speaking \| \d+ sets", f"| Speaking | {S} sets")])
print("tests", N, "writing", W, "speaking", S)
