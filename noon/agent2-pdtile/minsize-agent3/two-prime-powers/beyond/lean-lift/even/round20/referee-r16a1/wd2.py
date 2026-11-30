# every replacement or deletion (OLD not empty) in parts 1 and 2 of the text as returned (lines 24 to 140), word level
import difflib
R = '/home/agent3/lean/lift-check/even/round20/r16a/'
old = open(R + 'result.as-returned.md').read().split('\n')
new = open(R + 'result.as-at-second-look.md').read().split('\n')
newset = {}
for j, l in enumerate(new): newset.setdefault(l[:50], []).append(j)
same = changed = 0
for i in range(24, 141):
    l = old[i - 1]
    if not l.strip(): continue
    if l in new: same += 1; continue
    cands = newset.get(l[:50], [])
    if not cands:
        cands = [max(range(len(new)), key=lambda j: difflib.SequenceMatcher(None, l[:300], new[j][:300]).ratio())]
    m = new[cands[0]]
    a, b = l.split(' '), m.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    changed += 1
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('replace', 'delete'):
            print("line %d -> %d %s: OLD[%s]  NEW[%s]" % (i, cands[0] + 1, tag, ' '.join(a[i1:i2])[:300], ' '.join(b[j1:j2])[:260]))
print("parts 1 and 2 as returned: lines unchanged:", same, "; changed:", changed)
