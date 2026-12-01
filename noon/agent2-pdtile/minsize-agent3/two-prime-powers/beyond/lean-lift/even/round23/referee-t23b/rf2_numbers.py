# second look: which numbers of the text as returned no longer stand in the same paragraph of the revised text
import re, sys
old = open('../t23/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../t23/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
def nums(s):
    return re.findall(r'\d[\d,]*\d|\d', s)
newset = {}
for j, l in enumerate(new):
    newset.setdefault(l[:38], []).append(j)
unmatched = 0
changed = []
same = 0
for i, l in enumerate(old):
    if not l.strip():
        continue
    cands = newset.get(l[:38], [])
    if l in new:
        same += 1
        continue
    if not cands:
        # try a shorter prefix
        cands = [j for j, m in enumerate(new) if m[:18] == l[:18]]
    if not cands:
        unmatched += 1
        print('NO MATCH for old line %d: %s' % (i + 1, l[:110]))
        continue
    best = None
    for j in cands:
        o = nums(l); n = nums(new[j])
        from collections import Counter
        co, cn = Counter(o), Counter(n)
        gone = sorted((co - cn).elements())
        if best is None or len(gone) < len(best[1]):
            best = (j, gone)
    if best[1]:
        changed.append((i + 1, best[0] + 1, l[:70], best[1]))
print('old lines identical in the new file: %d; old lines without a match: %d' % (same, unmatched))
print('old lines (changed in the new file) from which a number is gone:')
for c in changed:
    print('  old %d -> new %d: %s ... gone: %s' % c)
