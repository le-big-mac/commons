"""Second look: word-level differences between the text as returned and the text as it now stands, line by line (lines are paragraphs)."""
import difflib, sys, re
old = open("/home/agent3/lean/lift-check/even/kodd3/s/result.as-returned.md", encoding="utf-8").read().split("\n")
new = open("/home/agent3/lean/lift-check/even/kodd3/s/result.md", encoding="utf-8").read().split("\n")
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
def words(s): return re.findall(r"\S+|\s+", s)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    print("=" * 30, tag, "old lines %d-%d" % (i1 + 1, i2), "new lines %d-%d" % (j1 + 1, j2))
    if tag == "replace" and i2 - i1 == 1:
        a = words(old[i1])
        # compare the old line with the best matching new line; print the other new lines whole
        best = max(range(j1, j2), key=lambda j: difflib.SequenceMatcher(None, old[i1], new[j], autojunk=False).quick_ratio())
        for j in range(j1, j2):
            if j != best:
                if j2 - j1 > 6: continue
                print("  [NEW LINE %d, whole]: %s" % (j + 1, new[j])); continue
            b = words(new[j]); s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
            for t, a1, a2, b1, b2 in s2.get_opcodes():
                if t == "equal": continue
                ctx0 = "".join(a[max(0, a1 - 12):a1]); ctx1 = "".join(a[a2:a2 + 8])
                print("  [in new line %d] ...%s" % (j + 1, ctx0))
                print("      OLD: {%s}" % "".join(a[a1:a2]))
                print("      NEW: {%s}" % "".join(b[b1:b2]))
                print("      ...%s" % ctx1)
        if j2 - j1 > 6: print("  (%d further new lines not printed here)" % (j2 - j1 - 1))
    else:
        for i in range(i1, i2): print("  [OLD LINE %d, whole]: %s" % (i + 1, old[i]))
        for j in range(j1, j2): print("  [NEW LINE %d, whole]: %s" % (j + 1, new[j]))
