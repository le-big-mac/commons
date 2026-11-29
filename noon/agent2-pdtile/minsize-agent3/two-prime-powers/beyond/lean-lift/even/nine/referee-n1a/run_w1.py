# Referee: two illustrations.
# (1) Under the hypotheses of Lemma 4 with split level j_0 = 2, the signings bad at 5^i are also bad at the
#     composite divisor 3 * 5^i (so "no composite divisor carries a bad signing" is true only in the sense
#     "none that is not bad at 5^i").
# (2) The exceptional pair of Lemma 7 on Z_105: a signing bad at 105 and at no proper divisor.
import numpy as np
from ref_eng import *

B = [3, 168, 15, 117, 123, 51, 213, 213, 69]
n = 315
c = Ctx(n, 9)
flag = c.badmat(B)
print('(1)', B, 'on Z_315: 3-split', three_split(B, n)[:2], '| classes modulo 5:',
      sorted(len(v) for v in cls(range(9), B, 5).values()), '| bad signings', 2 * int(flag.any(axis=1).sum()))
for d in c.divs:
    k = 2 * int(flag[:, c.dix[d]].sum())
    if k:
        print('    bad at %d: %d signings' % (d, k))
print('    bad at 5 and bad at 15 are the same set:', bool((flag[:, c.dix[5]] == flag[:, c.dix[15]]).all()))

# (2) eleven elements on Z_105: singles s1..s6, T = {u1,u2,t1,t2,t3}
# residues (mod 3, mod 5, mod 7): singles (0,0,1..6); u1 (1,1,0); u2 (2,1,0); t1 (0,2,0), t2 (0,3,0), t3 (0,4,0)
u = crt_units(105)
elts = [(0, 0, r) for r in range(1, 7)] + [(1, 1, 0), (2, 1, 0), (0, 2, 0), (0, 3, 0), (0, 4, 0)]
B2 = [(a * u[3] + b * u[5] + e * u[7]) % 105 for a, b, e in elts]
c2 = Ctx(105, 11)
f2 = c2.badmat(B2)
print('(2)', B2, 'on Z_105: 3-split', three_split(B2, 105)[:2], '| classes modulo 5:',
      sorted(len(v) for v in cls(range(11), B2, 5).values()), '| modulo 7:',
      sorted(len(v) for v in cls(range(11), B2, 7).values()), '| bad signings', 2 * int(f2.any(axis=1).sum()))
for d in c2.divs:
    k = 2 * int(f2[:, c2.dix[d]].sum())
    if k:
        print('    bad at %d: %d signings' % (d, k))
only105 = f2[:, c2.dix[105]] & ~f2[:, [c2.dix[d] for d in c2.divs if d != 105]].any(axis=1)
rows = np.nonzero(only105)[0]
print('    signings (first sign +) bad at 105 and at no proper divisor:', len(rows), [list(c2.S[r]) for r in rows])
