"""Reader: every row of data.json with 2 <= m <= 16: build the WHOLE multiset from the description in the row
and count its bad signings with mine.bad_count; compare with the row's fraction."""
import json, re, sys
from fractions import Fraction as Fr
from math import prod
sys.path.insert(0, '/home/agent3/signspicture/reader-tools')
from mine import bad_count
rows = json.load(open('/home/agent3/signspicture/data.json'))['rows']
NAMED = {   # residue lists as data.py gives them (these are lists, not constructions)
 'two marks at each of the two other hours of the clock of 3 hours': ([1, 1, 2, 2], 3),
 'one mark at each of the two other hours of the clock of 3 hours': ([1, 2], 3),
 'pairs of marks for the prime 3 on two levels (clock of 9 hours)': ([1, 1, 2, 2, 3, 3, 6, 6], 9),
 'pairs of marks for the prime 3 on three levels (clock of 27 hours)': ([1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18], 27),
 'pairs for 3 laid over pairs for 5 (clock of 15 hours)': ([1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15),
 'pairs for 3 laid over pairs for 5, over one more level of 3 (clock of 45 hours)': ([1, 1, 11, 11, 12, 12, 3, 3, 9, 9, 15, 15, 30, 30], 45),
 'ten marks found by a search recorded in section 17 of the working note (clock of 45 hours)': ([2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45),
 'twelve marks found by a search recorded in section 17 of the working note (clock of 315 hours)': ([48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298], 315),
}
def shared(P):       # my own construction: x_i = i mod p for p > i, 0 mod the other primes, i = 1 .. max(P) - 1
    L = prod(P); out = []
    for i in range(1, max(P)):
        x = [y for y in range(L) if all(y % p == (i if p > i else 0) for p in P)]; assert len(x) == 1; out.append(x[0])
    return out, L
def own(P):          # t * L / p, t = 1 .. p - 1, for each p
    L = prod(P); return [t * (L // p) for p in P for t in range(1, p)], L
n = 0; bad = 0
for r in rows:
    m = r['m']
    if not 2 <= m <= 16: continue
    s = r['example_marks']
    if s == 'any two marks':
        # all pairs on several odd clocks
        ok = all(bad_count([a, b], L) == 2 for L in (3, 5, 9, 15, 21, 45, 105) for a in range(L) for b in range(a, L))
        print(m, 'every pair on Z_3, 5, 9, 15, 21, 45, 105 has exactly 2 bad signings of 4:', ok, '| row', r['example']); n += 1; bad += (not ok) or r['example'] != '1/2'; continue
    mt = re.match(r'the heavy hour (\d+) times, and (.*)$', s)
    if mt: k, rest = int(mt.group(1)), mt.group(2)
    else: k, rest = 0, s
    mp = re.match(r'for each of the primes ([\d, ]+) one mark at each of the other hours that divide the clock face into that many equal parts, (.*)$', rest)
    if mp:
        P = tuple(int(x) for x in mp.group(1).split(','))
        D, L = shared(P) if mp.group(2).startswith('one mark serving several') else own(P)
        kindname = 'shared' if mp.group(2).startswith('one mark serving several') else 'own'
    else:
        D, L = NAMED[rest]; kindname = 'named'
    W = [0] * k + list(D); assert len(W) == m, (m, len(W), s)
    c = bad_count(W, L); f = Fr(c, 2 ** m); same = (str(f) == r['example'])
    print(m, kindname, 'Z_%d' % L, sorted(W), 'bad', c, 'of', 2 ** m, '=', f, '| row', r['example'], '| ceiling', r.get('ceiling'), 'SAME' if same else 'DIFFERENT', '' if f <= Fr(r['ceiling']) else 'ABOVE THE CEILING')
    n += 1; bad += not same
print('rows compared:', n, ' rows that differ:', bad)
