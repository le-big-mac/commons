# Referee b: Corollary R20-T (statement, "Given", proof) in R16a's copies: as returned, as at the second looks,
# after the last replacements (the copy that the third look read), final.
import re
EV = "/home/agent3/lean/lift-check/even/round20/r16a/"
def flat(p):
    return " ".join(open(p, encoding="utf-8").read().split())
C = {k: flat(EV + f) for k, f in [("as returned", "result.as-returned.md"), ("as at the second looks", "result.as-at-second-look.md"),
                                   ("after the last replacements", "result.after-last-replacements.md"), ("final", "result.final.md")]}
fin = C["final"]
i = fin.index("**Corollary R20-T (the row GIVEN")
cor = fin[i:fin.index("**Remark B (this text", i)]
stmt = cor[cor.index("Then **Hypothesis H holds"):cor.index("**Standing of what is given")].strip()
given = cor[cor.index("*Given: Theorem R20 (i)"):cor.index("Then **Hypothesis H holds")].strip()
j = fin.index("**Proof of Corollary R20-T.**")
proof = fin[j:fin.index("**On Remark B.**", j)].strip()
def sents(s):
    return [x.strip() for x in re.split(r"(?<=[.;:∎])\s+", s) if len(x.strip()) >= 12]
for name, blk in (("the statement (from 'Then Hypothesis H holds' to 'for every other multiset of the row.')", stmt), ("the 'Given'", given), ("the proof", proof)):
    print("==", name, "; %d characters" % len(blk))
    for k, t in C.items():
        whole = blk in t
        ps = sents(blk)
        missing = [p for p in ps if p not in t]
        print("   %-28s whole: %-5s pieces not there: %d of %d" % (k, whole, len(missing), len(ps)))
        if 0 < len(missing) <= 6 and k != "as returned":
            for p in missing:
                print("        - %s" % (p[:330] + ("..." if len(p) > 330 else "")))
