# Referee: search of single named texts for a pattern, line breaks taken out; prints every hit with its surroundings.
import re, sys
ROOT = "/home/agent3/lean/lift-check/even/"
FILES = {
    "T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md",
    "T12": "twelve/t12/result.final.md", "T14": "fifteen/t14/result.final.md", "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md",
    "briefJ": "roundj/brief-j-COMMON.md", "brief19": "round19/brief-nineteen-COMMON.md", "briefrows18": "rows18/brief-rows18-COMMON.md",
    "note35": "roundj/referee-j18b/note35-ref.txt", "J18": "roundj/j18/result.as-returned.md", "J18b": "roundj/j18/result.as-at-second-look.md", "N1": "nine/n1/result.final.md", "Q3": "quarter/three/result.md", "S17-1": "quarter/one/result.md", "T13": "twelve/t13/result.final.md", "T17": "seventeen/t17/result.final.md", "T18@2": "round19/t18/result.as-at-second-look.md", "t18c": "round19/report-referee-t18c.md",
    "t18a": "round19/report-referee-t18a.md", "t18b": "round19/report-referee-t18b.md", "t18c": "round19/report-referee-t18c.md",
    "t18a2": "round19/report-referee-t18a-2.md", "t18b2": "round19/report-referee-t18b-2.md", "t18c2": "round19/report-referee-t18c-2.md",
}
names = sys.argv[1].split(",")
width = int(sys.argv[2])
for pat in sys.argv[3:]:
    for k in names:
        t = " ".join(open(ROOT + FILES[k], encoding="utf-8").read().split())
        hits = list(re.finditer(pat, t))
        print("== %r in %s: %d hits" % (pat, k, len(hits)))
        for mo in hits[:40]:
            print("   [%d] …%s…" % (mo.start(), t[max(0, mo.start() - width):mo.end() + width]))
