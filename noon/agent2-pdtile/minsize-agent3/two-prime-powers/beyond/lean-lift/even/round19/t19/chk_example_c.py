"""Role T19, after the second looks.  (1) The first referee's two examples for Proposition M2 (c) as returned (stated
for every P): level of 11 with ((9,1^10); 0), P = {3,5}; the set F_11(P; v, e) counted from its definition over all
2^19 signings, against the formula of (c) as returned (the product over the pieces of the number of signings of the
free elements with sum (v for a T-piece) + the sum of the e_p of the S_p inside the piece).
(2) The second referee's structure for the proof of Proposition Z': eleven single elements of 11 and one U-piece of
eight, which is S_3 u S_7, with S_5 inside S_7: the sum of the sizes of the admissible F_11(P)."""
import numpy as np
from math import comb
import zq19
m = 19
idx = np.arange(1 << m, dtype=np.int64)
A = (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int8)
S11 = list(range(10)); T11 = list(range(10, 19))
def C(n, s): return 0 if (n < 0 or abs(s) > n or (n + s) % 2) else comb(n, (n + s) // 2)
def by_definition(S3, S5, v, e3, e5):
    ok = np.ones(len(A), bool)
    for s in S11: ok &= A[:, s] == v
    for s in S3: ok &= A[:, s] == e3
    for s in S5: ok &= A[:, s] == e5
    target = v + sum(e * p for e, p, S in ((e3, 3, S3), (e5, 5, S5)) if set(S) <= set(T11))
    ok &= A[:, T11].sum(axis=1) == target
    return int(ok.sum())
def by_formula(S3, S5, v, e3, e5):
    free = 9; target = v
    for e, p, S in ((e3, 3, S3), (e5, 5, S5)):
        if set(S) <= set(T11): free -= p - 1; target += e
    return C(free, target)
for name, S3, S5 in (('the example of the second look: S_3 and S_5 among the ten single elements of 11', [0, 1], [2, 3, 4, 5]),
                     ('the example of the first report: S_3 inside the class of nine, S_5 among the single elements', [10, 11], [2, 3, 4, 5])):
    print(name)
    for v in (1, -1):
        for e3 in (1, -1):
            for e5 in (1, -1):
                d = by_definition(S3, S5, v, e3, e5); f = by_formula(S3, S5, v, e3, e5)
                print('   v = %+d, e_3 = %+d, e_5 = %+d: by the definition %d, by the formula as returned %d' % (v, e3, e5, d, f))
                if S3 == [0, 1] and e5 == -v: assert (d, f) == (0, 126)
                if S3 == [10, 11]: assert f == 0 and (e5 == v or d == 0)
place = {3: 0, 5: 0, 7: 0}
f0 = zq19.F(11, (), (8,), place, ()); f35 = zq19.F(11, (), (8,), place, (3, 5)); f37 = zq19.F(11, (), (8,), place, (3, 7))
print('structure ((1^11); 8) of 11 with S_3 u S_7 the U-piece and S_5 inside S_7: |F(empty)| + |F({3,5})| + |F({3,7})| = %d + %d + %d = %d ({5,7} is not admissible: the two sets overlap)' % (f0, f35, f37, f0 + f35 + f37))
assert f0 + f35 + f37 == 156
