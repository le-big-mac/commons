"""Puts result.md together: the prose of text_e.src.md with the quotations of quotes_e.json,
the numbers of arith_e.json and the heads of the six referees' required changes (cut here)."""
import json, re, subprocess, sys

EV = "/home/agent3/lean/lift-check/even/"
Q = json.load(open("quotes_e.json", encoding="utf-8"))
A = json.load(open("arith_e.json", encoding="utf-8"))

def flat(path):
    with open(path, encoding="utf-8") as f:
        return re.sub(r"\s+", " ", f.read())

# the heads of the required changes, report by report
REP = {k: EV + f"below/report-referee-l2{k}.md" for k in ("aa", "ab", "ac", "ba", "bb", "bc")}
heads = {}
for k, p in REP.items():
    lines = open(p, encoding="utf-8").read().split("\n")
    st = [i for i, l in enumerate(lines) if l.startswith("## Required changes")]
    assert len(st) == 1, (k, st)
    hs = []
    for l in lines[st[0] + 1:]:
        if l.startswith("## ") or l.startswith("**Offered"):
            break
        m = re.match(r"^(\d+)\. \*\*(.+?)\*\*", l)
        if m:
            hs.append(m.group(2).rstrip(".").strip())
    assert hs, k
    heads[k] = hs
    Q[f"req_{k}"] = "; ".join(f"({i+1}) {h}" for i, h in enumerate(hs))
    Q[f"nreq_{k}"] = str(len(hs))

def rcut(name, k, start, end=None):
    t = flat(REP[k])
    assert t.count(start) == 1, (name, t.count(start))
    if end is None:
        Q[name] = start; return
    i = t.index(start); j = t.find(end, i + max(0, len(start) - len(end)))
    assert j >= 0, name
    Q[name] = t[i:j + len(end)]

rcut("rep_bc_b", "bc", "Its b(1), …, b(17) equal the list of T24's final \"Given\", which I typed independently")
rcut("rep_ba_col", "ba", "That the third column of the circ file is sa's NP°(m) at the 80 even sizes that T200's text does not print rests on T200's program and the file's header.")
rcut("rep_aa_N", "aa", "(G-N) or 3.2: one clause that N's N′(B) (bad at some e > 1 prime to 3, sum not 0) is R's N(B) \\ F_0(B).")
rcut("rep_bb_N", "bb", "N's N′ is R's N′ only by the one-line identity (offered).")
rcut("rep_ab_join", "ab", "For the joining nothing is needed beyond T200 (I°) (a) as its final text states it.", "required change 1.")
rcut("rep_bb_join", "bb", "The joining with T200's (I°) (a) for the 88 even sizes from 26 to 200 needs nothing that (G1) to (G4) do not carry in substance,", "(change 4).")
rcut("rep_ab_b17", "ab", "The seventeen numbers b(1), …, b(17) are printed in none of T200's final text, R's final text or this text.")
rcut("rep_ba_os", "ba", "os(15), os(17) are not in (I°) (a), (b).", "(required 4).")
rcut("rep_ab_nogap", "ab", "There is no gap: no size and no row of my part is left open.")

def num(path):
    v = A
    for p in path.split("."):
        v = v[p] if isinstance(v, dict) else v[int(p)]
    if isinstance(v, list):
        return ", ".join(str(x) for x in v) if v else "none"
    if isinstance(v, dict):
        return ", ".join(f"{k}: {x}" for k, x in v.items())
    return str(v)

Q["now"] = subprocess.run(["date", "-u", "+%H:%M UTC on %Y-%m-%d"], capture_output=True, text=True).stdout.strip()
src = open("text_e.src.md", encoding="utf-8").read()
missing = []
def rq(m):
    k = m.group(1)
    if k not in Q:
        missing.append("q:" + k); return "??"
    return str(Q[k])
def rn(m):
    try:
        return num(m.group(1))
    except Exception:
        missing.append("n:" + m.group(1)); return "??"
TX = dict(R="below/r/result.final.md", T200="below/t200/result.final.md", N="below/n1/result.final.md",
          L1="below/l1/result.final.md", T24="round24e/t24/result.final.md", T26="below/t26/result.final.md",
          R3="root/three/result.md", L2a="below/l2a/result.as-returned.md", L2b="below/l2b/result.as-returned.md",
          BRIEF="below/brief-below-e.md", SA="below/sa/result.final.md")
FT = {}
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
        missing.append("f:" + key + "|" + frag[:40])
    return frag
def fill(line):
    row = line.startswith("|")
    esc = (lambda v: v.replace("|", "\\|")) if row else (lambda v: v)
    line = re.sub(r"\{\{f:([A-Za-z0-9_:]+)\|(.+?)\}\}", lambda m: esc(rf(m)), line)
    line = re.sub(r"\{\{q:([A-Za-z0-9_]+)\}\}", lambda m: esc(rq(m)), line)
    line = re.sub(r"\{\{n:([A-Za-z0-9_.]+)\}\}", lambda m: esc(rn(m)), line)
    return line
out = "\n".join(fill(l) for l in src.split("\n"))
assert not missing, missing
assert "{{" not in out, out[out.index("{{"):out.index("{{") + 60]
open("result.md", "w", encoding="utf-8").write(out)
words = len(out.split())
print("RESULT result.md written; words:", words, "; quotations and numbers filled:", len(re.findall(r"\{\{", src)))
for k in heads:
    print("RESULT required changes, referee l2" + k + ":", len(heads[k]))
