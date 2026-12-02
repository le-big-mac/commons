# Referee b: every quoted block ("> ") and every short quotation (curly quotes) of my part of J20's text,
# held against the files that it can come from (line breaks and runs of blanks taken out; bold marks kept and, in a
# second pass, dropped).
import re, sys, json
EV = "/home/agent3/lean/lift-check/even/"
SRC = {
    "T20": EV + "round20/t20/result.final.md",
    "R16a": EV + "round20/r16a/result.final.md",
    "R16b": EV + "round20/r16b/result.final.md",
    "R866": EV + "round20/r866/result.final.md",
    "R884": EV + "round20/r884/result.final.md",
    "R1244": EV + "round20/r1244/result.final.md",
    "R1064": EV + "round20/r1064/result.final.md",
    "note36": "refb_sec36.txt",
    "jbrief": EV + "roundj/brief-j-COMMON.md",
    "brief-rows20": EV + "round20/brief-rows20-COMMON.md",
    "brief-twenty": EV + "round20/brief-twenty-COMMON.md",
    "rep-t20c": EV + "round20/report-referee-t20c.md",
    "T18": EV + "round19/t18/result.final.md",
}
def flat(s):
    return " ".join(s.split())
def nob(s):
    return s.replace("**", "").replace("*", "")
TXT = {k: flat(open(p, encoding="utf-8").read()) for k, p in SRC.items()}
TXTN = {k: nob(v) for k, v in TXT.items()}
J = open(EV + "roundj/j20/result.as-returned.md", encoding="utf-8").read().split("\n")
MY = set(list(range(1, 28)) + list(range(72, 91)) + [191] + list(range(195, 212)) + list(range(240, 252)) +
         list(range(253, 256)) + list(range(264, 268)) + [281, 283, 285, 286, 293] + list(range(302, 338)))
nblocks = nb_ok = 0
print("== quoted blocks of my part (line of J20's text; first words; the final texts in which the whole line stands)")
for i, line in enumerate(J, 1):
    if i in MY and line.startswith("> "):
        body = flat(line[2:])
        if not body:
            continue
        nblocks += 1
        where = [k for k in TXT if body in TXT[k]]
        where2 = [k for k in TXT if nob(body) in TXTN[k]]
        cnt = {k: TXT[k].count(body) for k in where}
        nb_ok += bool(where)
        print("  line %d: %s ... : whole in %s%s" % (i, body[:70], cnt, "" if where else "  (bold marks aside: %s)" % where2))
print("blocks: %d, found whole in some source: %d" % (nblocks, nb_ok))
print()
print("== short quotations (curly quotes) of my part")
tot = miss = 0
res = []
for i, line in enumerate(J, 1):
    if i not in MY or line.startswith("> "):
        continue
    for q in re.findall(r"“([^”]*)”", line):
        tot += 1
        qf = flat(q)
        where = [k for k in TXT if qf in TXT[k]]
        where2 = [k for k in TXT if nob(qf) in TXTN[k]]
        if not where:
            miss += 1
        res.append((i, qf, where, where2))
        print("  line %d: “%s” : %s%s" % (i, qf if len(qf) < 150 else qf[:147] + "...", where, "" if where else "  NOT FOUND (bold marks aside: %s)" % where2))
print("short quotations: %d; not found in any of the %d sources (bold marks kept): %d" % (tot, len(TXT), miss))
# straight-quoted phrases inside my part that are said to be a text's words: listed for reading
print()
print("== 'β(20)' in J20's text: every place, with 80 characters before it")
allj = flat("\n".join(J))
for m in re.finditer(r"β\(20\)", allj):
    print("   ...%s[β(20)]%s" % (allj[max(0, m.start() - 110):m.start()], allj[m.end():m.end() + 50]))
