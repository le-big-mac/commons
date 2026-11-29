import sys; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
E = E3tab(8)
print('E3(1..8) =', [str(E[m]) for m in range(1, 9)])
assert [E[m] for m in range(1, 9)] == [0, 0, Fr(1,4), 0, Fr(3,16), Fr(1,32), Fr(5,32), Fr(1,32)]
s3s = [(9,)] + [(9-r, r) for r in range(1, 5)] + list(parts_exact(9, 3))
print(len(s3s), 'first splits')
for s in s3s: print('  T3', s, '=', T3(s), '=', T3(s)*256, '/256')
st5 = [None] + [(p, R) for R in range(0, 5) for p in parts_exact(9-R, 5)]
st7 = [None] + [(p, R) for R in range(0, 3) for p in parts_exact(9-R, 7)]
print(len(st5), 'structures of 5;', len(st7), 'structures of 7')
for st in st5: print('  lam5', st, '=', lam(st)*256, '/256')
for st in st7: print('  lam7', st, '=', lam(st)*256, '/256')
allst = [(a, b, cc) for a in s3s for b in st5 for cc in st7]
print(len(allst), 'structures')
heavy = [x for x in allst if x[0] == (7, 1, 1) and x[1] == ((5, 1, 1, 1, 1), 0)]
rest = [x for x in allst if not (x[0] == (7, 1, 1) and x[1] == ((5, 1, 1, 1, 1), 0))]
print(len(heavy), 'with the heavy pair;', len(rest), 'without')
sums = sorted(((T3(a)+lam(b)+lam(cc), (a, b, cc)) for a, b, cc in rest), key=lambda t: t[0], reverse=True)
print('largest sum without the heavy pair:', sums[0][0], '=', sums[0][0]*512, '/512')
for v, x in sums[:8]: print('  ', v*256, '/256', x)
print('number with sum == 47/256:', sum(1 for v, x in sums if v == Fr(47, 256)),
      '; > 47/256:', sum(1 for v, x in sums if v > Fr(47, 256)),
      '; <= 46/256:', sum(1 for v, x in sums if v <= Fr(46, 256)))
for a, b, cc in heavy: print('  heavy', cc, 'sum of bounds', (T3(a)+lam(b)+lam(cc))*256, '/256')
# variant with beta(6) = 11/32
bb2 = dict(BB); bb2[6] = Fr(11, 32)
s2 = sorted(((T3(a)+lam(b, bb2)+lam(cc, bb2), (a, b, cc)) for a, b, cc in allst), key=lambda t: t[0], reverse=True)
print('variant BB(6)=11/32, all 780: top'); 
for v, x in s2[:4]: print('  ', v*256, '/256', x)
# counts of structures with all sums over 780
from collections import Counter as Ct
print('distribution of 256*sum over the 775:', sorted(Ct(int(v*256) if (v*256).denominator == 1 else float(v*256) for v, x in sums).items())[-6:])
