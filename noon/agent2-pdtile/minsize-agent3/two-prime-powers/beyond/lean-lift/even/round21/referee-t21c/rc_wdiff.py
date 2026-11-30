# Referee, second look: word-level differences between the text as returned and the text at the second look,
# line pair by line pair (difflib on words), with a little context.  usage: rc_wdiff.py OLD NEW [ctx]
import sys, difflib

old = open(sys.argv[1], encoding="utf-8").read().split("\n")
new = open(sys.argv[2], encoding="utf-8").read().split("\n")
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 8
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    if tag == "insert":
        for j in range(j1, j2):
            print("NEW LINE %d (inserted, %d characters): %s" % (j + 1, len(new[j]), new[j][:140]))
        continue
    if tag == "delete":
        for i in range(i1, i2):
            print("OLD LINE %d DELETED: %s" % (i + 1, old[i][:300]))
        continue
    # replace: pair lines in order; extra new lines are insertions
    n = min(i2 - i1, j2 - j1)
    for k in range(n):
        a, b = old[i1 + k].split(" "), new[j1 + k].split(" ")
        print("LINE old %d -> new %d : %s" % (i1 + k + 1, j1 + k + 1, new[j1 + k][:70]))
        s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t == "equal":
                continue
            print("    [%s] ...%s {{- %s -}} {{+ %s +}} %s..." % (t, " ".join(a[max(0, a1 - ctx):a1]), " ".join(a[a1:a2]), " ".join(b[b1:b2]), " ".join(a[a2:a2 + ctx])))
    for j in range(j1 + n, j2):
        print("NEW LINE %d (inserted, %d characters): %s" % (j + 1, len(new[j]), new[j][:140]))
    for i in range(i1 + n, i2):
        print("OLD LINE %d DELETED: %s" % (i + 1, old[i][:300]))
