# Referee's extras: (a) which rows move when one "Given" number moves; (b) the sharpened (R4) (the referee's, unrefereed);
# (c) the bound 9392 for III of the row (16,2,2) is attained; (d) the brief's multiset, pieces.
import sys
from math import comb
import rows20c as R
import cnt20c as C

base = R.table()
print('(a) sensitivity: the rows whose number changes when one Given number is replaced by a very large one')
def changed(label, setter, restore):
    setter(); T2 = R.table(); restore()
    ch = [(p, base[p]['row'], T2[p]['row']) for p in base if T2[p]['row'] != base[p]['row']]
    print('   ', label, ':', [(p, a, ('still closed' if b <= R.TARGET else 'open') if a <= R.TARGET else 'was open') for p, a, b in ch])
BIG = 10 ** 9
for r in sorted(R.NP):
    old = R.NP[r]
    changed('NP(%d)' % r, lambda: R.NP.__setitem__(r, BIG), lambda: R.NP.__setitem__(r, old))
for r in sorted(R.NUodd):
    old = R.NUodd[r]
    changed('NU(%d)' % r, lambda: R.NUodd.__setitem__(r, BIG), lambda: R.NUodd.__setitem__(r, old))
for r in sorted(R.O):
    old = R.O[r]
    changed('O(%d)' % r, lambda: R.O.__setitem__(r, 10 ** 6), lambda: R.O.__setitem__(r, old))
for r in sorted(k for k in R.OS if 3 <= k <= 15):
    old = R.OS[r]
    changed('os(%d)' % r, lambda: R.OS.__setitem__(r, R.O[r]), lambda: R.OS.__setitem__(r, old))
# O(18) by T18's Theorem A18 alone (its largest row, 9278) in place of 8984
old = R.O[18]; R.O[18] = 9278; T2 = R.table(); R.O[18] = old
print('    O(18) = 9278 (T18\'s Theorem A18 alone): row (18,2) =', T2[(18, 2)]['row'], '; other rows changed:', [p for p in base if p != (18, 2) and T2[p]['row'] != base[p]['row']])

print('(b) the sharpened (R4): |S\'| <= min over the class C of t_C + the two other u')
def sharp(x, y, z):
    def t(a, b, c): return R.NP[a + b] * R.NP[a + c] / 2
    def u(a, b, c): return min(t(a, b, c), R.NP[a + b] * R.M(c), R.NP[a + c] * R.M(b))
    ts = [t(x, y, z), t(y, x, z), t(z, x, y)]; us = [u(x, y, z), u(y, x, z), u(z, x, y)]
    return int(min(ts[k] + sum(us) - us[k] for k in range(3))), ts, us
rows2 = {}
for p in base:
    if len(p) == 3 and all(r % 2 == 0 for r in p):
        s, ts, us = sharp(*p)
        rows2[p] = base[p]['row'] - base[p]['II'] + s
        print('   ', p, 't', ts, 'u', us, ': the Rules', base[p]['II'], ', sharpened', s, '; row', base[p]['row'], '->', rows2[p], 'closed' if rows2[p] <= R.TARGET else 'open (%d above)' % (rows2[p] - R.TARGET))
mx = max(rows2.get(p, base[p]['row']) for p in base)
print('    largest row then:', mx, '; upper end', mx + comb(20, 10), 'of 1048576')

if len(sys.argv) > 1 and sys.argv[1] == 'count':
    print('(c) nine times the best sixteen of T16 with two doubled elements, on Z_8505')
    C16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
    assert C.count_bad(C16, 945) == 15218
    B = [9 * c for c in C16] + [1, 1, 2, 2]
    P = C.pieces(B, 8505)
    print('    the sixteen alone on Z_945: 15218 bad signings (recounted);', {k: v for k, v in P.items() if k != 'classes'})
    print('    III outside F_0:', P['III_out'], '(the column: 9392)')
    print('(d) the brief\'s multiset')
    Bb = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    P = C.pieces(Bb, 2835); print('   ', {k: v for k, v in P.items() if k != 'classes'})
