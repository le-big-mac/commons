# word-level differences between the text as returned and the text at the second look, for the lines of my part
import difflib, sys, re
R = '/home/agent3/lean/lift-check/even/round20/r16a/'
old = open(R + 'result.as-returned.md').read().split('\n')
new = open(R + 'result.as-at-second-look.md').read().split('\n')
mine = list(range(40, 55)) + [63] + [83, 85, 87, 89, 91, 93] + list(range(95, 116)) + [123]     # 1-based lines of the text as returned
newset = {}
for j, l in enumerate(new): newset.setdefault(l[:60], []).append(j)
same = changed = 0
for i in mine:
    l = old[i - 1]
    if not l.strip(): continue
    if l in new: same += 1; continue
    cands = newset.get(l[:60], [])
    if not cands:
        best = max(range(len(new)), key=lambda j: difflib.SequenceMatcher(None, l[:300], new[j][:300]).ratio()); cands = [best]
    m = new[cands[0]]
    a, b = l.split(' '), m.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    changed += 1
    print("== line %d as returned -> line %d now" % (i, cands[0] + 1))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print("   %s: OLD[%s]  NEW[%s]" % (tag, ' '.join(a[i1:i2])[:700], ' '.join(b[j1:j2])[:900]))
print("lines of my part unchanged:", same, "; changed:", changed)
