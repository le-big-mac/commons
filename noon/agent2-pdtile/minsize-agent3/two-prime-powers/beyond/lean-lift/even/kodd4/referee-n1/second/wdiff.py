"""wdiff.py -- for each line of the text as returned that differs in the present text: what was deleted and what was inserted (by characters)"""
import difflib, sys
old = open(sys.argv[1], encoding="utf8").read().split("\n"); new = open(sys.argv[2], encoding="utf8").read().split("\n")
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    print("=== lines %d-%d of the old -> %d-%d of the new (%s)" % (i1 + 1, i2, j1 + 1, j2, tag))
    used = set()
    for i in range(i1, i2):
        # the new line most like this old line
        best = max(range(j1, j2), key=lambda j: difflib.SequenceMatcher(None, old[i], new[j], autojunk=False).quick_ratio()) if j2 > j1 else None
        if best is None: print("  old line %d DELETED: %s" % (i + 1, old[i][:200])); continue
        used.add(best)
        cm = difflib.SequenceMatcher(None, old[i], new[best], autojunk=False)
        print("  old line %d -> new line %d (%s...)" % (i + 1, best + 1, old[i][:50]))
        for t, a1, a2, b1, b2 in cm.get_opcodes():
            if t == "equal": continue
            d = old[i][a1:a2]; ins = new[best][b1:b2]
            print("     %-7s deleted [%s] inserted [%s]" % (t, d if len(d) < 300 else d[:120] + " ... " + d[-120:], ins if len(ins) < 300 else ins[:140] + " ...(%d chars)... " % len(ins) + ins[-140:]))
    for j in range(j1, j2):
        if j not in used: print("  new line %d ADDED (%d chars): %s ..." % (j + 1, len(new[j]), new[j][:110]))
