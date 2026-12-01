"""Plan for twenty-four elements: writes the two tables of plan24.md from the programs' own numbers (no number typed),
and fills them into plan24.src.md at the marks TABLE1 and TABLE2, giving plan24.md.
usage: maketables.py"""
import re
from math import comb
import table24 as t
X = 30928; OLD = 3205822 - comb(24, 12); NEW = 3206110 - comb(24, 12)
R = t.Rules(24, X, t.os24)
L = ['| 3-split | equal sums | II other | III by the Rules | III with an existing lemma | row without N′ | at X = 30928: against %d | against %d |' % (OLD, NEW), '|---|---|---|---|---|---|---|---|']
no = nn = 0
for sp in t.splits(24):
    E, S, III = R.row(sp)
    lem = t.III_lemma(sp, t.PAIR) if (len(sp) == 3 and all(r % 2 == 0 for r in sp)) else None
    III2 = min(III, lem[0]) if lem else III
    base = E + S + III2
    def st(target):
        d = base + X - target
        return ('**open, +%d**' % d) if d > 0 else ('closed (%d to spare)' % -d)
    no += base + X > OLD; nn += base + X > NEW
    L.append('| %s | %d | %d | %d | %s | %d | %s | %s |' % (str(sp).replace(' ', '').replace(',)', ')'), E, S, III, ('%d (%s)' % lem) if lem else '-', base, st(OLD), st(NEW)))
L.append('')
L.append('%d rows; at X = 30928: %d open against %d, %d open against %d.' % (len(t.splits(24)), no, OLD, nn, NEW))
table1 = '\n'.join(L)
# table 2: the twelve rows of three even classes, with the best multiset known (rows24.out)
found = {}
for line in open('rows24.out'):
    if line.startswith('| ('):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        sp = tuple(int(x) for x in c[0].strip('()').split(','))
        found[sp] = dict(total=int(c[2]), E=int(c[3]), Sp=int(c[4]), IIIF=int(c[6]), Np=int(c[8]), c5=c[9], c7=c[10])
L = ['| row | E | left for S′ + III at X = 30928 (against %d) | S′ + III by the Rules and existing lemmas | above | best multiset known: S′ + III + N′ | its lists at 5 and at 7 | its count below 3206110 |' % NEW, '|---|---|---|---|---|---|---|---|']
for sp in sorted(found, key=lambda s: -found[s]['total']):
    E, S, III = R.row(sp); lem = t.III_lemma(sp, t.PAIR); III2 = min(III, lem[0]) if lem else III
    f = found[sp]; assert f['E'] == E
    left = NEW - E - X
    L.append('| %s | %d | %d | %d + %d = %d | %+d | %d + %d + %d | %s, %s | %d |' % (str(sp).replace(' ', ''), E, left, S, III2, S + III2, S + III2 - left, f['Sp'], f['IIIF'], f['Np'], f['c5'].replace(' ', ''), f['c7'].replace(' ', ''), 3206110 - f['total']))
table2 = '\n'.join(L)
src = open('plan24.src.md').read()
assert src.count('@@TABLE1@@') == 1 and src.count('@@TABLE2@@') == 1
import time
assert src.count('@@NOW@@') == 1
open('plan24.md', 'w').write(src.replace('@@TABLE1@@', table1).replace('@@TABLE2@@', table2).replace('@@NOW@@', time.strftime('%H:%M', time.gmtime())))
print('plan24.md written: %d characters; table 1 has %d lines, table 2 has %d' % (len(src) + len(table1) + len(table2), table1.count('\n') + 1, table2.count('\n') + 1))
