# pdiff.py -- second look: for each line of the text as returned, find the line of the revised text that begins
# with the same words and print what was deleted and what was inserted (by words).  Lines that stand unchanged are
# counted only.  No file is changed.
import sys, difflib
old = open('/home/agent3/lean/lift-check/even/rows18/r10/result.as-returned.md').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/rows18/r10/result.as-at-second-look.md').read().split('\n')
newset = {}
for i, l in enumerate(new):
    newset.setdefault(l, []).append(i)
same = 0
changed = []
for i, l in enumerate(old):
    if l in newset:
        same += 1
        continue
    # best match among the new lines by a common head
    best, bl = None, 0
    for j, m in enumerate(new):
        k = 0
        lim = min(len(l), len(m))
        while k < lim and l[k] == m[k]:
            k += 1
        if k > bl:
            best, bl = j, k
    changed.append((i, best, bl))
print('lines of the text as returned: %d; standing unchanged as whole lines in the revised text: %d; changed: %d' % (len(old), same, len(changed)))
for i, j, bl in changed:
    a = old[i].split(' ')
    b = new[j].split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    dels, ins = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('delete', 'replace'):
            dels.append(' '.join(a[i1:i2]))
        if tag in ('insert', 'replace'):
            ins.append(' '.join(b[j1:j2]))
    print('--- old line %d -> new line %d (%s...)' % (i + 1, j + 1, old[i][:60]))
    for d in dels:
        print('    DELETED: ' + d[:300])
    for d in ins:
        print('    inserted (%d characters): %s' % (len(d), d[:140]))
