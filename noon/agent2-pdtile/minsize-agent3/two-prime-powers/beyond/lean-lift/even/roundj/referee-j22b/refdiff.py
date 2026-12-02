# Referee j22b: the line of a numbered statement in the three copies of a text (as returned, as at the second looks,
# final), compared piece by piece (pieces cut at ". ", "; ", ": " and at brackets).
# usage: refdiff.py <path of the round's role folder under even/> <regular expression for the head of the line> [...]
import re, sys, difflib

EVEN = "/home/agent3/lean/lift-check/even/"
folder = sys.argv[1]
for pat in sys.argv[2:]:
    got = {}
    for nm in ("result.as-returned.md", "result.as-at-second-look.md", "result.final.md"):
        L = open(EVEN + folder + "/" + nm, encoding="utf-8").read().split("\n")
        hits = [l for l in L if re.match(pat, l)]
        got[nm] = hits
    print("=== %s  %s : lines found: %s" % (folder, pat, {k: len(v) for k, v in got.items()}))

    def pieces(s):
        return [p for p in re.split(r"(?<=[.;:)])\s+|\s+(?=\()", s) if p]

    for a, b in (("result.as-returned.md", "result.final.md"), ("result.as-at-second-look.md", "result.final.md")):
        if not got[a] or not got[b]:
            print("  %s -> %s: one of them has no such line" % (a, b))
            continue
        pa, pb = pieces(got[a][0]), pieces(got[b][0])
        sm = difflib.SequenceMatcher(None, pa, pb, autojunk=False)
        nd = 0
        print("  --- %s -> %s" % (a, b))
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            nd += 1
            print("    [%s]" % op)
            for p in pa[i1:i2]:
                print("      - " + p)
            for p in pb[j1:j2]:
                print("      + " + p)
        print("  differences: %d blocks" % nd)
