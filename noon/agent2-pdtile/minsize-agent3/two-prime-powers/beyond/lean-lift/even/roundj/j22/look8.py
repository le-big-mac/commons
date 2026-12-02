import re, sys, os
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
def show(name, t, pat, before=0, after=700, maxn=2, regex=False):
    ms = list(re.finditer(pat if regex else re.escape(pat), t))
    print("=== %s :: %s :: %d hit(s)" % (name, pat[:80], len(ms)))
    for m in ms[:maxn]:
        print("   …%s…" % t[max(0, m.start() - before):m.start() + after])
    print()
R16a = flat("round20/r16a/result.final.md")
show("R16a", R16a, "Read as new by a referee other than the one who drew it", 0, 900, 1)
show("R16a", R16a, "Remark E20′", 150, 350, 3)
for nm in ["report-referee-r18a3.md", "report-referee-r18a3-2.md", "report-referee-r18a1.md", "report-referee-r18a1-2.md"]:
    p = "round22/" + nm
    if os.path.exists(EVEN + p):
        t = flat(p)
        show(nm, t, "R22″", 200, 420, 6)
        show(nm, t, "836928", 150, 250, 3)
        show(nm, t, "the changed step is right as written", 300, 150, 1)
    else:
        print("no file", p)
T14 = flat("fifteen/t14/result.final.md")
show("T14", T14, "Statement N12⁺ (", 30, 600, 1)
R14a = flat("rows18/r14a/result.final.md")
show("R14a", R14a, "Statement 10⁺ (", 30, 600, 2)
R8 = flat("rows18/r8/result.final.md")
show("R8", R8, "Remark P86′ (208)", 400, 200, 2)
N22 = flat("round23/n22/result.final.md")
show("N22", N22, "836930", 200, 250, 4)
show("N22", N22, "836928", 200, 250, 3)
B22 = flat("round22/brief-twenty-two-COMMON.md")
show("brief22", B22, "836928 on Z_8505", 120, 200, 1)
