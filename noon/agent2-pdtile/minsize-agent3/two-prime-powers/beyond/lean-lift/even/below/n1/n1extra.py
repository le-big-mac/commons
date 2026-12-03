# n1extra.py -- side numbers of result.md (role N): where the uniform bound is taken, sa's two terms that are
# constant in the unit 2^m, and two explicit lists at 300, 400, 600 against my term of the pattern 5.
import json
from fractions import Fraction as F
from math import comb
import n1lib as L

for p in (5, 7):
    P = L.Prime(p)
    w = P.w
    s_at = max(range(2 * w, L.SMAX + 1, 2), key=lambda s: F(P.Te[s] * P.Mbw[L.M2 - s], P.Mbw[L.M2]))
    S_at = max(range(2 * w, L.SMAX + 1, 2), key=lambda S: F(P.Too[S] * P.Mbw[L.M2 - S], P.Mbw[L.M2]))
    print('prime %d: K_e main at s = %d, K_o main at S = %d' % (p, s_at, S_at))
    print('   He(s)/He(%d) for s = %s: %s' % (4 * w, [2 * w, 4 * w + 2, 4 * w + 4, 100, 200, 400, 860],
          ['%.6f' % (float(F(P.Te[s], 2 ** (w * s)) / F(P.Te[4 * w], 2 ** (w * 4 * w))) ** (1.0 / w)) for s in [2 * w, 4 * w + 2, 4 * w + 4, 100, 200, 400, 860]]))
    args_e = sorted(set(P.arge[M] for M in range(202, 1001, 2)))
    args_o = sorted(set(P.argo[M] for M in range(200, 1001, 2)))
    print('   s at which Q_e(M) is taken, M = 202..1000: %s;  S at which Q_o(M) is taken, M = 200..1000: %s' % (args_e, args_o))
    if p == 5:
        P5 = P

rows = json.load(open('n1-table-150-1000.json'))
ks = sorted(set(tuple(r['arg5']) for r in rows if r['m'] >= 202))
print('pattern 5 at each even m from 202 to 1000: the largest candidate is at (k, kind, s) =', ks)
assert [r['m'] for r in rows] == list(range(150, 1001, 2))

# sa's terms that are constant in the unit 2^m: three primes (its table at 200: 0.0000055) and the tail 0.0000287
const = F(55, 10 ** 7) + F(287, 10 ** 7)
for m in (200, 1000, 10000, 40000, 100000, 250000, 1000000):
    cm = F(comb(m, m // 2), 2 ** m)
    print('m = %7d: (0.0000055 + 0.0000287) / c_m = %.6f' % (m, float(const / cm)))
m = 200
while const / F(comb(m, m // 2), 2 ** m) < F(2, 100) - F(1169, 100000):
    m += 200
print('first multiple of 200 at which the two constant terms alone are more than 0.02 - 0.01169 of C(m, m/2): m =', m)

# two explicit lists at the pattern 5 (lower bounds for the largest count) against my term
def P_(n, u):
    return F(comb(n, (n + u) // 2), 2 ** n) if (n + u) % 2 == 0 and abs(u) <= n else F(0)
for m in (200, 300, 400, 600, 1000):
    cm = F(comb(m, m // 2), 2 ** m)
    one = sum(P_(4, u) ** 4 * P_(m - 16, u) for u in (-4, -2, 2, 4))
    two = F(1, 16) * (2 * F(1, 16) * P_(m - 9, 1))
    mine = [r for r in rows if r['m'] == m][0]['t5']
    print('m = %4d: one cell (4,4,4,4,m-16): %.9f of C;  two cells of singles beside m-9: %.9f of C;  my term %.9f (%.5f times the larger)' % (
        m, float(one / cm), float(two / cm), mine, mine / max(float(one / cm), float(two / cm))))
