import re, os
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
def show(p, pat, before=350, after=300, maxn=3):
    t = flat(p)
    ms = list(re.finditer(r"(?<![0-9])" + re.escape(pat) + r"(?![0-9])", t))
    print("=== %s :: %s :: %d hit(s)" % (p, pat, len(ms)))
    for m in ms[:maxn]:
        print("   …%s…" % t[max(0, m.start() - before):m.start() + after])
    print()
show("round22/report-referee-r18a3.md", "131510")
show("round22/report-referee-r18a3-2.md", "131510")
show("round22/report-referee-r1444a.md", "581")
show("round22/report-referee-t22b-2.md", "1464")
show("round22/r18a/result.final.md", "131496", 250, 200, 3)
show("round22/r1444/result.final.md", "581", 200, 200, 3)
