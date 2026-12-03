"""Puts result.md together for the revision: the prose of text_f.src.md with the quotations of quotes_f.json
and the numbers of arith_f.json. {{q:KEY}} a quotation cut by quote_f.py; {{n:PATH}} a number of arith_f.py;
{{f:KEY|words}} words that are asserted to stand in the quotation KEY, or (KEY = T:NAME) in the text NAME."""
import json, re, subprocess
EV = "/home/agent3/lean/lift-check/even/"
Q = json.load(open("quotes_g.json", encoding="utf-8"))
A = json.load(open("arith_g.json", encoding="utf-8"))
TX = dict(R="below/r/result.final.md", T200="below/t200/result.final.md", N="below/n1/result.final.md",
          L1="below/l1/result.final.md", T24="round24e/t24/result.final.md", T26="below/t26/result.final.md",
          R3="root/three/result.md", L2a="below/l2a/result.final.md", L2b="below/l2b/result.final.md",
          BRIEF="below/brief-below-e.md", SA="below/sa/result.final.md", BR="root/brief-root.md",
          MSG="below/message-e-after-referees.txt", MSG2="below/message-e-last.txt", EB2="below/report-referee-eb-2.md", EA2="below/report-referee-ea-2.md", EA="below/report-referee-ea.md", EB="below/report-referee-eb.md",
          AB1="below/report-referee-l2ab.md", BB1="below/report-referee-l2bb.md")
FT = {}
def flat(path):
    with open(path, encoding="utf-8") as f:
        return re.sub(r"\s+", " ", f.read())
def num(path):
    v = A
    for p in path.split("."):
        v = v[p]
    if isinstance(v, list):
        return ", ".join(str(x) for x in v) if v else "none"
    if isinstance(v, dict):
        return ", ".join(f"{k}: {x}" for k, x in v.items())
    return str(v)
missing = []
def rq(m):
    if m.group(1) not in Q:
        missing.append("q:" + m.group(1)); return "??"
    return str(Q[m.group(1)])
def rn(m):
    try:
        return num(m.group(1))
    except Exception:
        missing.append("n:" + m.group(1)); return "??"
def rf(m):
    key, frag = m.group(1), m.group(2)
    if key.startswith("T:"):
        k = key[2:]
        if k not in FT:
            FT[k] = flat(EV + TX[k])
        ok = re.sub(r"\s+", " ", frag) in FT[k]
    else:
        ok = key in Q and frag in str(Q[key])
    if not ok:
        missing.append("f:" + key + "|" + frag[:50])
    return frag
Q["now"] = subprocess.run(["date", "-u", "+%H:%M UTC on %Y-%m-%d"], capture_output=True, text=True).stdout.strip()
src = open("text_g.src.md", encoding="utf-8").read()
def fill(line):
    row = line.startswith("|")
    esc = (lambda v: v.replace("|", "\\|")) if row else (lambda v: v)
    line = re.sub(r"\{\{f:([A-Za-z0-9_:]+)\|(.+?)\}\}", lambda m: esc(rf(m)), line)
    line = re.sub(r"\{\{q:([A-Za-z0-9_]+)\}\}", lambda m: esc(rq(m)), line)
    line = re.sub(r"\{\{n:([A-Za-z0-9_.]+)\}\}", lambda m: esc(rn(m)), line)
    return line
out = "\n".join(fill(l) for l in src.split("\n"))
print("RESULT missing:", missing)
assert not missing
assert "{{" not in out, out[out.index("{{"):out.index("{{") + 80]
open("result.md", "w", encoding="utf-8").write(out)
print("RESULT result.md written; words:", len(out.split()), "; places filled:", len(re.findall(r"\{\{", src)))
