# Referee, second look: the text as returned against the text at the second look, line by line (word differences).
import difflib, re, sys
old = open("../r18b/result.as-returned.md").read().split("\n")
new = open("../r18b/result.as-at-second-look.md").read().split("\n")
newset = set(new)
oldset = set(old)
gone = [(i, l) for i, l in enumerate(old, 1) if l not in newset and l.strip()]
added = [(i, l) for i, l in enumerate(new, 1) if l not in oldset and l.strip()]
print("lines of the text as returned:", len(old), " at the second look:", len(new))
print("lines as returned that do not stand unchanged:", len(gone), "; lines at the second look that are not in the text as returned:", len(added))
used = set()
for i, l in gone:
    key = l[:60]
    cand = [(j, m) for j, m in added if m[:60] == key]
    if not cand:
        cand = [(j, m) for j, m in added if m[:25] == l[:25]]
    if not cand:
        print("\n== OLD line %d has no successor by its head: %s" % (i, l[:150]))
        continue
    j, m = cand[0]
    used.add(j)
    a = re.findall(r"\S+", l); b = re.findall(r"\S+", m)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print("\n== old line %d -> new line %d (%s)" % (i, j, l[:70]))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        o = " ".join(a[i1:i2]); n = " ".join(b[j1:j2])
        if tag == "insert":
            print("   + [%d words] %s" % (j2 - j1, n[:230] + (" ..." if len(n) > 230 else "")))
        elif tag == "delete":
            print("   - %s" % o[:400])
        else:
            print("   ~ OLD: %s\n     NEW: %s" % (o[:300], n[:300] + (" ..." if len(n) > 300 else "")))
print("\nnew lines without a predecessor: ", len([j for j, m in added if j not in used]))
for j, m in added:
    if j not in used: print("   new line %d: %s" % (j, m[:110]))
