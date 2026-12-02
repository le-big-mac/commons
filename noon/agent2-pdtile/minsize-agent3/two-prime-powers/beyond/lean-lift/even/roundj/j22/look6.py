# Look-ups at the sources for the revision after the two referees' reports (single files named in the texts or the reports).
import re, sys
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
def show(name, t, pat, before=0, after=700, maxn=3, regex=False):
    ms = list(re.finditer(pat if regex else re.escape(pat), t))
    print("=== %s :: %s :: %d hit(s)" % (name, pat[:70], len(ms)))
    for m in ms[:maxn]:
        print("   …%s…" % t[max(0, m.start() - before):m.start() + after])
    print()
T20 = flat("round20/t20/result.final.md")
show("T20", T20, "Corollary B20.**", 30, 1500, 1)
show("T20", T20, "Theorem A20 (the table).**", 30, 1300, 1)
show("T20", T20, "Remark 18 (", 30, 1500, 2)
show("T20", T20, "β(18) = 14401/65536 as the brief gives it", 200, 400, 2)
show("T20", T20, "(R2)", 100, 400, 2)
show("T20", T20, "For a class size r let O(r)", 0, 500, 1)
T18 = flat("round19/t18/result.final.md")
show("T18", T18, "Theorem A18 (the table)", 30, 1300, 1)
show("T18", T18, "written once and read by nobody", 400, 400, 2)
show("T18", T18, r"\*\*\d+[a-z′]*\. Lemma (P106|P88|L153)[^*]{0,120}\*\*", 0, 600, 4, regex=True)
