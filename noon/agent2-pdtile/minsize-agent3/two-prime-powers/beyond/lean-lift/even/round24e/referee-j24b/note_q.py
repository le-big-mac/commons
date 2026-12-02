# The quotations of the coordinator's note in the revised text (block (1)), held against the note's sections 35, 36, 41.
import re
E = "/home/agent3/lean/lift-check/even/"
R = open(E + "round24e/j24/result.as-at-second-look.md", encoding="utf-8").read().split("\n")
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
def sec(a, b):
    i = note.index("\n## %s." % a); j = note.index("\n## %s." % b)
    return re.sub(r"\s+", " ", note[i:j])
S = {"35": sec(35, 36), "36": sec(36, 37), "41": sec(41, 42)}
print({k: len(v.split()) for k, v in S.items()}, "words in the three sections")
flatnote = re.sub(r"\s+", " ", note)
qs = []
for ln in range(70, 84):
    L = R[ln]
    if L.startswith("> "):
        qs.append((ln + 1, "block", re.sub(r"\s+", " ", L[2:]).strip()))
    for m in re.finditer(r"“([^”]{20,})”", L):
        qs.append((ln + 1, "curly", re.sub(r"\s+", " ", m.group(1)).strip()))
    for m in re.finditer(r"\"([^\"]{12,})\"", L):
        if not L.startswith("> "):
            qs.append((ln + 1, "straight", re.sub(r"\s+", " ", m.group(1)).strip()))
for ln, kind, q in qs:
    w = [k for k in S if q in S[k]]
    print("line %d (%s, %d characters): in section(s) %s%s" % (ln, kind, len(q), w, "" if w else ("; elsewhere in the note: %s" % (q in flatnote))))
    print("      ", q[:120], "..." if len(q) > 120 else "")
    if not w:
        for k in S:
            lo, hi = 0, len(q)
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if q[:mid] in S[k]: lo = mid
                else: hi = mid - 1
            if lo > 40:
                print("       section %s holds the first %d characters; then the text has: |%s" % (k, lo, q[lo:lo + 100]))
# the sentences around each quotation in the note: who read the line
for k, pats in (("35", ["one line", "my one line", "reader"]), ("36", ["one line", "refereed my one line"]), ("41", ["one line", "On the one line"])):
    for p in pats[:2]:
        for m in re.finditer(re.escape(p), S[k]):
            a = m.start()
            print("  [section %s, %r] ...%s..." % (k, p, S[k][max(0, a - 420):a + 520]))
