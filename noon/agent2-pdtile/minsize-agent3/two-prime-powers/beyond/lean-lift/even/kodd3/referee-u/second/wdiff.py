# word-level differences between the text as returned and the text at the second look, paragraph by paragraph
import difflib, sys, re
a = open("/home/agent3/lean/lift-check/even/kodd3/u/result.as-returned.md").read().split("\n")
b = open("/home/agent3/lean/lift-check/even/kodd3/u/result.md").read().split("\n")
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    if tag == "replace" and i2 - i1 == j2 - j1:
        for k in range(i2 - i1):
            wa = re.findall(r"\S+|\s+", a[i1 + k]); wb = re.findall(r"\S+|\s+", b[j1 + k])
            s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            print("=== old line %d -> new line %d (%d -> %d chars)" % (i1 + k + 1, j1 + k + 1, len(a[i1 + k]), len(b[j1 + k])))
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t == "equal": continue
                n += 1
                ctx = "".join(wa[max(0, x1 - 12):x1])
                print("  [%d] %s | after: ...%s" % (n, t, ctx[-90:]))
                if x2 > x1: print("      OLD: " + "".join(wa[x1:x2]))
                if y2 > y1: print("      NEW: " + "".join(wb[y1:y2]))
    else:
        print("=== %s old lines %d-%d -> new lines %d-%d" % (tag, i1 + 1, i2, j1 + 1, j2))
        for k in range(i1, i2): print("      OLD LINE %d: %s" % (k + 1, a[k][:300]))
        for k in range(j1, j2): print("      NEW LINE %d (%d chars): %s" % (k + 1, len(b[k]), b[k][:160]))
