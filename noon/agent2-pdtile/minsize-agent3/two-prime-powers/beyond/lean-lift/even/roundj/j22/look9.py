import re, sys, os, glob
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
files = {}
for r in ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]:
    files[r.upper()] = "round22/%s/result.final.md" % r
files.update({"N22": "round23/n22/result.final.md", "T18": "round19/t18/result.final.md", "T20": "round20/t20/result.final.md",
              "R16a": "round20/r16a/result.final.md", "brief22": "round22/brief-twenty-two-COMMON.md", "briefJ": "roundj/brief-j-COMMON.md"})
for k in ["1", "2", "3"]:
    for suf in ["", "-2"]:
        p = "round22/report-referee-r18a%s%s.md" % (k, suf)
        if os.path.exists(EVEN + p):
            files["rep-r18a%s%s" % (k, suf)] = p
for nm in ["r1444a", "r1444b", "r1066a", "r1066b", "t22a", "t22b", "t22c"]:
    for suf in ["", "-2"]:
        p = "round22/report-referee-%s%s.md" % (nm, suf)
        if os.path.exists(EVEN + p):
            files["rep-%s%s" % (nm, suf)] = p
T = {k: flat(p) for k, p in files.items()}
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
a = note.index("\n## 41. ")
T["note41"] = re.sub(r"\s+", " ", note[a:note.index("\n## 42. ", a)])
print("=== the numbers of the referees' own sums and of mine: in which of %d files do they stand?" % len(T))
for s in ["21722", "66838", "79322", "836820", "1014", "131510", "131804", "131714", "131496", "130986", "836822", "69168", "246402", "1464", "88230", "40012", "16128", "581"]:
    hits = ["%s: %d" % (k, len(re.findall(r"(?<![0-9])" + s + r"(?![0-9])", t))) for k, t in T.items() if re.search(r"(?<![0-9])" + s + r"(?![0-9])", t)]
    print("   %-8s %s" % (s, "; ".join(hits) or "no hit"))
def show(name, pat, before=0, after=500, maxn=2):
    t = T[name]
    ms = list(re.finditer(re.escape(pat), t))
    print("=== %s :: %s :: %d hit(s)" % (name, pat[:80], len(ms)))
    for m in ms[:maxn]:
        print("   …%s…" % t[max(0, m.start() - before):m.start() + after])
    print()
show("rep-r18a3", "r22cond", 300, 300, 2)
show("rep-r18a3", "all near the record", 300, 200, 2)
show("R18A", "131804", 400, 250, 2)
show("rep-r18a1-2", "130986", 500, 100, 1)
show("R18B", "131496", 300, 100, 1)
T14 = flat("fifteen/t14/result.final.md")
for m in list(re.finditer(r"WRITTEN OUT AS A STATEMENT", T14))[:2]:
    print("=== T14 :: …%s…" % T14[max(0, m.start() - 160):m.start() + 420])
show("R886", "**but not, by this argument, without both**", 0, 300, 1)
show("R1066", "\"Remark N16′ holds on my reading of its proof and of case (C).\"", 0, 420, 2)
show("R1444", "The second read the signings of II with unequal sums and the assembly", 0, 200, 1)
show("R1066", "(`ff66.py`)", 200, 200, 2)
show("R18A", "**9. Lemma L5", 0, 300, 1)
show("R18A", "**1. Proposition 1", 0, 200, 1)
