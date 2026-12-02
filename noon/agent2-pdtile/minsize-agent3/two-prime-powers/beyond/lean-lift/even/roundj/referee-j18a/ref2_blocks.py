# second look, referee j18a: the blocks that lemmas18.py parses, held against their sources (line breaks taken out)
import json, sys
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
q = json.load(open(ROOT + "roundj/j18/quotes.json"))
src = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md",
       "N1": "nine/n1/result.final.md", "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md", "T14": "fifteen/t14/result.final.md",
       "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md", "T17": "seventeen/t17/result.final.md",
       "Q3": "quarter/three/result.md", "Q1": "quarter/one/result.md"}
txt = {k: flat(p) for k, p in src.items()}
keys = sys.argv[1:]
print("blocks in quotes.json:", len(q), "; fields of one entry:", sorted(next(iter(q.values())).keys()))
for k in keys:
    v = q[k]; b = " ".join(v["block"].split())
    where = [(n, t.count(b)) for n, t in txt.items() if b in t]
    print("KEY %s | said text: %s | stands whole in: %s | %d words" % (k, v.get("text"), where or "NO SOURCE AMONG THE THIRTEEN", len(b.split())))
    print("    ", b[:1800])
    for n, c in where:
        j = txt[n].find(b)
        print("     [%s] before: …%s ⟦⟧ after: %s…" % (n, txt[n][max(0, j - 200):j], txt[n][j + len(b):j + len(b) + 160]))
