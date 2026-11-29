import sys, re, difflib
old = open(sys.argv[1], encoding="utf-8").read()
cur = open(sys.argv[2], encoding="utf-8").read()
k = cur.index("## 9. Changes after the referee's report")
body, sec9 = cur[:k], cur[k:]
ents = re.split(r"\n\*\*(\d+)\. ", sec9)
print("entries found:", (len(ents) - 1) // 2)
work = old; notapplied = []
for i in range(1, len(ents), 2):
    n = int(ents[i]); txt = ents[i + 1]
    mo = re.search(r"\n- \*Old:\* (.*?)\n- \*New:\* (.*)\Z", txt, re.S)
    if not mo:
        print(n, "NO Old/New pair; text:", txt[:200].replace("\n", " | ")); continue
    o = mo.group(1).strip(); nw = mo.group(2).strip()
    def unq(s):
        if s.startswith('"') and s.endswith('"'): return s[1:-1], True
        return s, False
    o1, oq = unq(o); n1, nq = unq(nw)
    co = old.count(o1) if oq else -1
    cn = body.count(n1) if nq else -1
    head = txt[:60].replace("\n", " | ")
    print("%2d %-28s old: quoted=%s in as-returned x%d (len %d) ; new: quoted=%s in current body x%d (len %d)" % (n, head[:28], oq, co, len(o1), nq, cn, len(n1)))
    if not oq: print("     OLD field:", o[:160].replace("\n", " | "))
    if not nq or cn == 0: print("     NEW field:", nw[:260].replace("\n", " | "), " ... ", nw[-120:].replace("\n", " | "))
    if oq and nq and co >= 1 and work.count(o1) >= 1:
        if work.count(o1) > 1: print("     (old occurs %d times in the working text; replacing the first)" % work.count(o1))
        work = work.replace(o1, n1, 1)
    else: notapplied.append(n)
print("entries not applied mechanically:", notapplied)
# what differs after applying
a = work.split("\n"); b = body.rstrip("\n").split("\n")
sm = difflib.SequenceMatcher(None, a, b, autojunk=False); rest = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    rest += 1
    print("REMAINING", tag, "old-with-entries lines %d-%d, current lines %d-%d" % (i1 + 1, i2, j1 + 1, j2))
    for x in a[i1:i2][:3]:
        print("   - (%d chars) %s" % (len(x), x[:140]))
    for y in b[j1:j2][:12]:
        print("   + (%d chars) %s" % (len(y), y[:140]))
    if i2 - i1 == j2 - j1 == 1:
        wa = re.findall(r"\S+|\s+", a[i1]); wb = re.findall(r"\S+|\s+", b[j1])
        for t, x1, x2, y1, y2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
            if t != "equal":
                print("      word-level %s: {%s} -> {%s}  after ...%s" % (t, "".join(wa[x1:x2])[:400], "".join(wb[y1:y2])[:400], "".join(wa[max(0,x1-12):x1])))
print("remaining differing blocks after applying the entries:", rest)
