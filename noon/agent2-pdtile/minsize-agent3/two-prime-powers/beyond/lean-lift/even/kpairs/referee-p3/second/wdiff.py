import sys, difflib, re
a = open(sys.argv[1], encoding="utf-8").read().split("\n")
b = open(sys.argv[2], encoding="utf-8").read().split("\n")
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
places = 0; hunks = 0
def words(s): return re.findall(r"\S+|\s+", s)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    hunks += 1
    print("=" * 30, "HUNK", hunks, tag, "old lines %d-%d" % (i1 + 1, i2), "new lines %d-%d" % (j1 + 1, j2))
    olds = a[i1:i2]; news = b[j1:j2]
    # pair lines greedily by similarity
    used = set()
    for oi, o in enumerate(olds):
        best = None; br = 0.0
        for ni, n in enumerate(news):
            if ni in used: continue
            r = difflib.SequenceMatcher(None, o[:3000], n[:3000], autojunk=False).quick_ratio()
            if r > br: br = r; best = ni
        if best is None or br < 0.5:
            places += 1
            print("  [place %d] DELETED old line %d: %s" % (places, i1 + oi + 1, o[:300])); continue
        used.add(best)
        wo = words(o); wn = words(news[best])
        s2 = difflib.SequenceMatcher(None, wo, wn, autojunk=False)
        for t, x1, x2, y1, y2 in s2.get_opcodes():
            if t == "equal": continue
            places += 1
            ctxl = "".join(wo[max(0, x1 - 14):x1]); ctxr = "".join(wo[x2:x2 + 10])
            print("  [place %d] old line %d / new line %d  %s" % (places, i1 + oi + 1, j1 + best + 1, t))
            print("     ...%s" % ctxl)
            print("     OLD: {%s}" % "".join(wo[x1:x2]))
            print("     NEW: {%s}" % "".join(wn[y1:y2]))
            print("     %s..." % ctxr)
    for ni, n in enumerate(news):
        if ni not in used:
            places += 1
            print("  [place %d] ADDED new line %d (%d chars): %s" % (places, j1 + ni + 1, len(n), n[:160]))
print("line hunks:", hunks, " places (word-level spans, added and deleted lines counted once each):", places)
