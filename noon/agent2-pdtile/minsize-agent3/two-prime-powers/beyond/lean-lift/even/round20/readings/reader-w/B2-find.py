"""B2-find.py: for each (key, words) of a list, show where the words stand in the file (line number, heading above, context).
usage: B2-find.py LISTFILE [context]   LISTFILE: lines 'KEY<TAB>words'"""
import os, re, sys
E = os.path.expanduser('~/lean/lift-check/even/'); R = 'round20/'
FILES = {'T20': R + 't20/result.final.md', 'R16A': R + 'r16a/result.final.md', 'R16B': R + 'r16b/result.final.md', 'R866': R + 'r866/result.final.md',
         'R884': R + 'r884/result.final.md', 'R1244': R + 'r1244/result.final.md', 'R1064': R + 'r1064/result.final.md'}
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
def path(k):
    if k in FILES: return E + FILES[k]
    if k.startswith('/'): return k
    return E + R + 'report-referee-%s.md' % k
ctx = int(sys.argv[2]) if len(sys.argv) > 2 else 350
for row in open(sys.argv[1], encoding='utf-8'):
    row = row.rstrip('\n')
    if not row.strip(): continue
    k, w = row.split('\t', 1); w = norm(w)
    lines = open(path(k), encoding='utf-8').read().split('\n')
    print('=' * 100); print('KEY', k, '|', w[:110])
    n = 0; head = ''; rep = None
    for i, l in enumerate(lines, 1):
        if l.startswith('#'): head = l[:140]
        if l.startswith('## Report (the referee)'): rep = i
        nl = norm(l); j = nl.find(w)
        while j >= 0:
            n += 1
            print('  line %d (referee part from line %s) under heading: %s' % (i, rep, head))
            print('    …' + nl[max(0, j - ctx): j] + '[[' + w + ']]' + nl[j + len(w): j + len(w) + ctx] + '…')
            j = nl.find(w, j + 1)
    print('  occurrences on single lines:', n)
