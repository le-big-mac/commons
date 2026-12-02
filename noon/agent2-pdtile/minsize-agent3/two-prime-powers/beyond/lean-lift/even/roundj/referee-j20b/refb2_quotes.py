# Referee b, second look: every quoted block and every short quotation (curly quotes) of the revised text that is not
# in the text as returned, held against the files it can come from (line breaks out).
import re, os
EV = "/home/agent3/lean/lift-check/even/"
SRC = {"T20": "round20/t20/result.final.md", "R16a": "round20/r16a/result.final.md", "R16b": "round20/r16b/result.final.md",
       "R866": "round20/r866/result.final.md", "R884": "round20/r884/result.final.md", "R1244": "round20/r1244/result.final.md",
       "R1064": "round20/r1064/result.final.md", "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md",
       "T14": "fifteen/t14/result.final.md", "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md",
       "T17": "seventeen/t17/result.final.md", "T18": "round19/t18/result.final.md", "T19": "round19/t19/result.final.md",
       "N1": "nine/n1/result.final.md", "R10": "rows18/r10/result.final.md", "R14a": "rows18/r14a/result.final.md", "R8": "rows18/r8/result.final.md",
       "jbrief": "roundj/brief-j-COMMON.md", "brief-rows20": "round20/brief-rows20-COMMON.md", "brief-twenty": "round20/brief-twenty-COMMON.md",
       "rep-j20a": "roundj/report-referee-j20a.md", "rep-t20c": "round20/report-referee-t20c.md", "rep-t20b": "round20/report-referee-t20b.md",
       "rep-r866b": "round20/report-referee-r866b.md", "J20-as-returned": "roundj/j20/result.as-returned.md"}
def flat(s): return " ".join(s.split())
TXT = {}
for k, p in SRC.items():
    if os.path.exists(EV + p):
        TXT[k] = flat(open(EV + p, encoding="utf-8").read())
    else:
        print("no file:", p)
TXT["note36"] = flat(open("refb_sec36.txt", encoding="utf-8").read())
new = open(EV + "roundj/j20/result.as-at-second-look.md", encoding="utf-8").read().split("\n")
old = TXT["J20-as-returned"]
nb = nbnew = 0
print("== quoted blocks not in the text as returned")
for i, line in enumerate(new, 1):
    if line.startswith("> ") and flat(line[2:]):
        nb += 1
        body = flat(line[2:])
        if body in old:
            continue
        nbnew += 1
        where = {k: TXT[k].count(body) for k in TXT if k != "J20-as-returned" and body in TXT[k]}
        print("  line %d: %s ... : %s" % (i, body[:80], where if where else "NOT FOUND WHOLE"))
print("blocks: %d; new: %d" % (nb, nbnew))
print("== short quotations not in the text as returned")
tot = totnew = miss = 0
for i, line in enumerate(new, 1):
    if line.startswith("> "):
        continue
    for q in re.findall(r"“([^”]*)”", line):
        tot += 1
        qf = flat(q)
        if "“" + qf + "”" in old:
            continue
        totnew += 1
        where = [k for k in TXT if k != "J20-as-returned" and qf in TXT[k]]
        if not where:
            miss += 1
        print("  line %d: “%s” : %s" % (i, qf if len(qf) < 130 else qf[:127] + "...", where if where else "NOT FOUND"))
print("short quotations: %d; new: %d; new and found in none of my sources: %d" % (tot, totnew, miss))
