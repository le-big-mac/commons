"""Reader of round 31, second look: show what changed between two text files, sentence by sentence.
usage: para_diff.py OLD NEW   (prints removed sentences with '-', added ones with '+', per changed paragraph)"""
import sys, re, difflib
def sentences(par):
    return [s for s in re.split(r'(?<=[.;:])\s+', par) if s]
a = open(sys.argv[1], encoding='utf-8').read().split('\n')
b = open(sys.argv[2], encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    old = [s for p in a[i1:i2] for s in sentences(p)]
    new = [s for p in b[j1:j2] for s in sentences(p)]
    print('=' * 20, 'old lines %d-%d, new lines %d-%d' % (i1 + 1, i2, j1 + 1, j2), (b[j1][:70] if j1 < j2 else ''))
    s2 = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for t, x1, x2, y1, y2 in s2.get_opcodes():
        if t == 'equal': continue
        for s in old[x1:x2]: print('  - ' + s)
        for s in new[y1:y2]: print('  + ' + s)
        print()
