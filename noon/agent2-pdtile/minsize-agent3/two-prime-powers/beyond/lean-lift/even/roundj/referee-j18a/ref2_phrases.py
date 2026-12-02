# second look, referee j18a: the phrases between curly marks that are new in the revised text (outside the tables that
# programs put in), held against the files; for each, the files in which it stands.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
src = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md",
       "N1": "nine/n1/result.final.md", "N2": "nine/n2/result.final.md", "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md", "T14": "fifteen/t14/result.final.md",
       "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md", "T17": "seventeen/t17/result.final.md",
       "Q3": "quarter/three/result.md", "Q1": "quarter/one/result.md", "Q2": "quarter/two/result.md",
       "report t18b-2": "round19/report-referee-t18b-2.md", "report t18c": "round19/report-referee-t18c.md",
       "report j18b": "roundj/report-referee-j18b.md", "brief19": "round19/brief-nineteen-COMMON.md", "briefJ": "roundj/brief-j-COMMON.md",
       "note35 (author's cut)": "roundj/j18/note35.txt"}
txt = {k: flat(p) for k, p in src.items()}
new = flat("roundj/j18/result.as-at-second-look.md"); old = flat("roundj/j18/result.as-returned.md")
seen = []; n = 0; nowhere = []
for m in re.finditer(r"“([^“”]+)”", new):
    p = m.group(1).strip()
    if p in seen: continue
    seen.append(p)
    if ("“" + p + "”") in old or " … " in p: continue
    n += 1
    where = ["%s:%d" % (k, t.count(p)) for k, t in txt.items() if p in t]
    ctx = new[max(0, m.start() - 110):m.start()]
    if not where: nowhere.append(p)
    print("NEWPH %d | %s | “%s” | said after: …%s" % (n, ",".join(where) or "NOWHERE", p[:150], ctx[-110:]))
print("new phrases:", n, "; in none of the %d files:" % len(txt), len(nowhere))
for p in nowhere: print("NOWHERE:", p[:300])
