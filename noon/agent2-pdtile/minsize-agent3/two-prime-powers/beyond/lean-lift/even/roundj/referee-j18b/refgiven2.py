# Referee: the 'Given' paragraphs of part 1 of the three row texts, the sentences that name a statement of T18.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md"}
pats = [r"\bTool[s]? [12]", r"\bA13\b", r"\bK6\b", r"E666", r"Theorem M\b", r"P106", r"N18′", r"\bFact E\b(?!16)", r"\(R[0-6]\)", r"Lemma 666"]
for k, p in F.items():
    raw = open(ROOT + p, encoding="utf-8").read()
    para = [q for q in raw.split("\n\n") if q.lstrip().startswith("**Given** (by name and place")][0]
    gl = " ".join(para.split())
    print("=====", k)
    for pat in pats:
        for mo in re.finditer(pat, gl):
            print("  %-22r …%s…" % (pat, gl[max(0, mo.start() - 230):mo.end() + 200]))
