# Referee ta, run 5: the constant "in J's form" in the place of 0.0046355.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *
from fractions import Fraction

Uv = {m: U_of(m)[0] for m in range(25, 42, 2)}
EV = list(range(26, 39, 2))
D = 10 ** 12


def cl(c):
    # NP(m) = 2*floor(c * 2^(m-1)), c in units of 10^-12
    S, R = rtab.run('smaller', {}, 38, Uvals=Uv, npfun=lambda m: 2 * ((c * 2 ** (m - 1)) // D))
    return {m: (closes(R[m]['X'], m), largestX(m) - R[m]['X']) for m in EV}, S

base, S = cl(4635500000)
print('0.0046355:', base)
for c in (5154200000, 5154300000, 5154300524, 5154400000):
    r, S = cl(c)
    print('constant %.10f:' % (c / D), {m: v for m, v in r.items()}, 'NP(26), NP(36):', S.NP[26], S.NP[36])
lo, hi = 4635500000, 6000000000
assert all(v[0] for v in cl(lo)[0].values()) and not all(v[0] for v in cl(hi)[0].values())
while hi - lo > 1:
    mid = (lo + hi) // 2
    if all(v[0] for v in cl(mid)[0].values()):
        lo = mid
    else:
        hi = mid
print('largest constant (units of 10^-12) with all seven closing:', lo, '; first failing:', hi, [m for m, v in cl(hi)[0].items() if not v[0]])
# monotone scan around
print('scan of constants 0.0051540 .. 0.0051546 in steps of 10^-8:')
out = []
for c in range(5154000000, 5154600001, 10000):
    out.append((c, all(v[0] for v in cl(c)[0].values())))
last_true = max(c for c, ok in out if ok)
first_false = min(c for c, ok in out if not ok)
print('   last closing', last_true, 'first failing', first_false, 'monotone', last_true < first_false)
# the author's way: lambda on J's numbers, rounded down to even
lam = 1111919
print('lambda 1.111919 on J: NP(26), NP(36) =', 2 * ((jnp(26) * lam) // (2 * 10 ** 6)), 2 * ((jnp(36) * lam) // (2 * 10 ** 6)))
print('0.0046355 * 1.111919 =', Fraction(46355, 10 ** 7) * Fraction(lam, 10 ** 6), float(Fraction(46355, 10 ** 7) * Fraction(lam, 10 ** 6)))
