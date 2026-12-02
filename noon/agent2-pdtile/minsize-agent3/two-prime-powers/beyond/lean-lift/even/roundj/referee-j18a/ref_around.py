# what stands before and after each quoted block of my part in its final text (is the block cut?)
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
D = {"T18": "round19/t18/", "R14a": "rows18/r14a/", "R10": "rows18/r10/", "R8": "rows18/r8/"}
fin = {k: flat(d + "result.final.md") for k, d in D.items()}
J = open(ROOT + "roundj/j18/result.as-returned.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(J):
    if l.startswith("> ") and (i + 1) in (62, 64, 88, 92, 94, 98, 106, 110, 114, 116, 120, 124, 126, 128):
        b = " ".join(l[2:].split())
        for k in fin:
            j = fin[k].find(b)
            if j >= 0:
                print("BLOCK line %d in %s (count %d): BEFORE: …%s ⟦BLOCK %d words⟧ AFTER: %s…" % (i + 1, k, fin[k].count(b), fin[k][max(0, j - 420):j], len(b.split()), fin[k][j + len(b):j + len(b) + 750]))
                print()
