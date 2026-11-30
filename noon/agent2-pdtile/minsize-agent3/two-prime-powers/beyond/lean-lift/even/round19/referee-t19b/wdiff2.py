# wdiff2.py -- referee, second look: which lines of the text as returned do not stand unchanged in the text at the
# second look, and what was inserted or deleted in each (by words).  Reads two files, writes nothing.
import sys
import difflib
old = open(sys.argv[1], encoding='utf-8').read().split('\n')
new = open(sys.argv[2], encoding='utf-8').read().split('\n')
newset = set(new)
lo, hi = int(sys.argv[3]), int(sys.argv[4])
unchanged = changed = gone = 0
for i, line in enumerate(old, 1):
    if not line.strip():
        continue
    if line in newset:
        unchanged += 1
        continue
    key = line[:40]
    cands = [l for l in new if l[:40] == key]
    if not cands:
        cands = [l for l in new if l[:15] == line[:15]]
    if not cands:
        gone += 1
        if lo <= i <= hi:
            print('OLD LINE %d HAS NO LINE WITH THE SAME BEGINNING: %s' % (i, line[:150]))
        continue
    changed += 1
    if not (lo <= i <= hi):
        continue
    best = max(cands, key=lambda l: difflib.SequenceMatcher(None, line[:300], l[:300]).ratio())
    a, b = line.split(' '), best.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('--- old line %d: %s' % (i, line[:90]))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        d = ' '.join(a[i1:i2])
        ins = ' '.join(b[j1:j2])
        print('    %s: DEL [%s] INS [%s]' % (tag, d[:260] + ('…' if len(d) > 260 else ''), ins[:420] + ('…(%d chars)' % len(ins) if len(ins) > 420 else '')))
print('lines of the text as returned (not blank): unchanged %d, changed %d, without a line of the same beginning %d' % (unchanged, changed, gone))
