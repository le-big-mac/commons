#!/usr/bin/env python3
"""second.py: AFTER THE RUN. The rows that the sealed run could not sort into "exact" or "a degree behind", the rows a degree behind that
do not begin a date, and the rows that begin a date and are exact on the two Draco stars' pages, set beside a SECOND typing of their pages
(desks bNNN). Where the two typings give the same degrees and minutes the figure is the print's; where they differ the row is listed for
my own reading of the picture. Nothing of the sealed run is changed. usage: second.py > out/second.out"""
import os, sys, collections
sys.dont_write_bytecode = True
H = os.path.expanduser; HH = H('~/argcol/')
src = open(HH + 'src/arg.py').read(); ns = {'__name__': 'arg'}; exec(compile(src, 'arg.py', 'exec'), ns)
RW = ns['rows'](); rep1 = {}; rep2 = {}
for page in sorted(set(r['page'] for r in RW)):
    for d, rep in (('a', rep1), ('b', rep2)):
        f = HH + 'desks/%s%d/reply.txt' % (d, page)
        if os.path.exists(f): rep[page] = open(f, encoding='utf-8', errors='replace').read()
R1 = [dict(r) for r in RW]; ns['classify'](R1, rep1)
R2 = [dict(r) for r in RW if r['page'] in rep2]; n2, C2 = ns['classify'](R2, rep2)
K2 = {(r['T'], r['page'], r['line']): r for r in R2}
print('pages typed a second time: %d; rows on them %d; joined %d' % (len(rep2), len(R2), sum(r['typed'] is not None for r in R2)))
same = diff = 0; kinds = collections.Counter()
for r in R1:
    k = (r['T'], r['page'], r['line'])
    if k not in K2 or r['typed'] is None or K2[k]['typed'] is None: continue
    a1, s1 = ns['dm'](r['typed'][1]), ns['dm'](r['typed'][2]); a2, s2 = ns['dm'](K2[k]['typed'][1]), ns['dm'](K2[k]['typed'][2])
    if (a1, s1) == (a2, s2): same += 1
    else: diff += 1
    kinds[(r['kind'], K2[k]['kind'])] += 1
print('rows with both typings: the same argument and Sun (degrees and minutes) in %d, not the same in %d' % (same, diff))
print('kinds, first typing / second: ' + '; '.join('%s / %s: %d' % (a, b, n) for (a, b), n in sorted(kinds.items(), key=lambda kv: -kv[1])))
print('THE ROWS IN QUESTION (kind in the first typing not exact or a degree behind; or a degree behind and not beginning a date; or a degree behind in the nine other stars):')
for r in R1:
    k = (r['T'], r['page'], r['line']); q = r['kind'] not in ('exact', 'a degree behind') or (r['kind'] == 'a degree behind' and (r['g'] != 'begins a date' or r['T'] not in 'GB'))
    if not q: continue
    t2 = K2.get(k); t2s = ('%s | %s -> %s' % (' '.join(t2['typed'][1]), ' '.join(t2['typed'][2]), t2['kind'])) if t2 and t2['typed'] else 'no second typing'
    agree = t2 and t2['typed'] and ns['dm'](r['typed'][1]) == ns['dm'](t2['typed'][1]) and ns['dm'](r['typed'][2]) == ns['dm'](t2['typed'][2])
    c = ns['classify'].__globals__  # (nothing; kept for the reader: the constants are those of the sealed run)
    print('   %-3s p. %d line %-2s %d %2d %2d %4.1f h %-28s first: %s | %s -> %s; second: %s; %s' % (r['T'], r['page'], r['line'], r['y'], r['m'], r['d'], r['hour'], r['g'], ' '.join(r['typed'][1]) if r['typed'] else '-', ' '.join(r['typed'][2]) if r['typed'] else '-', r['kind'], t2s, 'THE TWO AGREE' if agree else 'THEY DIFFER'))
