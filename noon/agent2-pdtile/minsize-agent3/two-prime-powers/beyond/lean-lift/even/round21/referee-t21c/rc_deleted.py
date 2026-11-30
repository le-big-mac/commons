# Referee, second look: every stretch DELETED or REPLACED from the text as returned (old words), with its line; and whether it has a digit.
import sys, difflib, re
old = open(sys.argv[1], encoding="utf-8").read().split("\n")
new = open(sys.argv[2], encoding="utf-8").read().split("\n")
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
n_del = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ("equal", "insert"):
        continue
    if tag == "delete":
        for i in range(i1, i2):
            if old[i].strip():
                n_del += 1
                print("old line %d deleted whole: %s" % (i + 1, old[i][:200]))
        continue
    n = min(i2 - i1, j2 - j1)
    for k in range(n):
        a, b = old[i1 + k].split(" "), new[j1 + k].split(" ")
        s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t in ("delete", "replace"):
                gone = " ".join(a[a1:a2])
                came = " ".join(b[b1:b2])
                n_del += 1
                print("old line %d [%s]%s: OLD {%s} NEW {%s}" % (i1 + k + 1, t, " DIGIT" if re.search(r"\d", gone) else "", gone[:160], came[:160]))
    for i in range(i1 + n, i2):
        if old[i].strip():
            n_del += 1
            print("old line %d deleted whole: %s" % (i + 1, old[i][:200]))
print("stretches of the text as returned that were deleted or replaced:", n_del)
