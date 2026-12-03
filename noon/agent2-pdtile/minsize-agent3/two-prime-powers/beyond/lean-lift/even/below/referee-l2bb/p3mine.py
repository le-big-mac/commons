# p3mine.py -- referee: the constants for all sizes and the final arithmetic of (P3), exact fractions, roots rounded up
from reflib import *
n = load_table()
print('table rows read:', n)
th = max((Fr(b(r), Z(r)), r) for r in range(2, 201, 2))
allw = sorted(((Fr(b(r), M(r)), r) for r in range(1, 200, 2)), reverse=True)
allv = sorted(((Fr(os_(r), M(r)), r) for r in range(3, 200, 2)), reverse=True)
print('largest b/Z even <= 200:', dec_up(th[0]), 'at', th[1])
print('three largest b/M odd <= 199:', [(dec_up(v), r) for v, r in allw[:4]])
print('three largest os/M odd 3..199:', [(dec_up(v), r) for v, r in allv[:3]])
print('even r<=200 with b/Z > 5/4:', [r for r in range(2, 201, 2) if Fr(b(r), Z(r)) > Fr(5, 4)])
print('odd r<=199 with b/M > 3/4:', [r for r in range(1, 200, 2) if Fr(b(r), M(r)) > WBAR])
print('odd r<=199 with os/M > 11/20:', [r for r in range(3, 200, 2) if Fr(os_(r), M(r)) > VBAR])
print('odd r<=199 with os > b:', [r for r in range(3, 200, 2) if os_(r) > b(r)])
ths = max(th[0], 1 + UBAR); ws = max(allw[0][0], WBAR); vs = max(allv[0][0], VBAR)
assert ths == Fr(5, 4) and ws == Fr(4, 5) and vs <= ws
print('theta* =', ths, ' w* =', ws, ' v* =', dec_up(vs), '= os(25)/M(25) =', os_(25), '/', M(25))
K3 = (ws * ws + 2 * ws * vs - vs * vs) / 2 + (ths - 1) * ws * ws
print('K3 =', dec_up(K3), ' (plan: (W^2+2WV-V^2)/2 + U W^2 =', dec_up((WBAR**2 + 2*WBAR*VBAR - VBAR**2)/2 + UBAR*WBAR**2), ')')
nu = NU_BAR
for PI, name in ((Fr(314159, 100000), 'pi = 3.14159'), (Fr(314159265358979, 10**14), 'pi = 3.14159265358979')):
    print('---', name)
    def K(n0, c0):
        assert n0 >= 2 * c0
        return sqrt_up(Fr(2 * (n0 + 1)) / (PI * c0 * (n0 - c0)))
    def G(m0, s0):
        assert 3 * s0 <= 2 * m0
        return min(Fr(s0 * (m0 - s0)), Fr(2 * m0 * m0, 9)) / (m0 + 1)
    def rG(m0, s0):
        return sqrt_up(2 / (PI * G(m0, s0)))
    r2019 = sqrt_up(Fr(20, 19))
    est = {}
    est["(b')"] = nu + ((1 + UBAR) ** 2 - 1) * K(602, 202)
    est["(c')"] = nu + (WBAR**2 + 2*WBAR*VBAR - VBAR**2) / 2 * K(602, 201)
    assert ths ** 3 < 2
    est["(d')"] = nu + rG(602, 202) + nu * (3 + sqrt_up(Fr(3, 2)))
    est["(e')"] = nu + (1 + nu) * ub(201) * K(603, 201)
    f1 = (ub(201) * sqrt_up(Fr(800 * 603) / (19 * PI * 602 * 602)), nu * sqrt_up(Fr(10)), K3 * rG(602, 201))
    est["(f')1"] = nu + sum(f1)
    f2a = (ub(571) * r2019, K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019)
    est["(f')2a"] = nu + sum(f2a)
    f2a_s = (ub(573) * sqrt_up(Fr(602, 602 - 29)), K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019)
    f2b = (ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)), nu * r2019,
           K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020)))
    est["(f')2b"] = nu + sum(f2b)
    est["(O2')"] = ub(601) + (1 + UBAR) * WBAR * K(601, 201)
    est["(O3')"] = ub(601) + rG(601, 202) + WBAR * ws * ws * rG(601, 202) + nu * (3 + sqrt_up(Fr(3 * 602, 2 * 601)))
    IIa = ub(451) * sqrt_up(Fr(4 * 602, 3 * 601))
    IIb = ub(201) * sqrt_up(Fr(32 * 602) / (3 * PI * 601 * 601)) + nu * sqrt_up(Fr(2 * 602, 601))
    est["(O4')"] = ub(601) + max(IIa, IIb) + ws * ths * ths * rG(601, 201)
    est["(O5')"] = ub(601) + (1 + nu) ** 2 * K(602, 201)
    for k, v in est.items():
        bound = UBAR if not k.startswith('(O') else VBAR
        assert v <= bound, k
        print('%-8s %s   room %s  (bound %s)' % (k, dec_up(v), dec_up(bound - v), bound))
    print("pieces (f')1: II first %s, II second %s, III %s" % tuple(dec_up(t) for t in f1))
    print("pieces (f')2a: II %s, III %s" % tuple(dec_up(t) for t in f2a))
    print("pieces (f')2b: II first %s, II second %s, III %s" % tuple(dec_up(t) for t in f2b))
    print("(O4') II: z<=m/4 %s ; z>m/4 %s" % (dec_up(IIa), dec_up(IIb)))
    c = (1 + UBAR) * sqrt_up(2 / PI)
    print('(5/4)*sqrt(2/pi) rounded up:', dec_up(c, 7), ' < 0.99736:', c < Fr(99736, 100000), '; (3/4)*sqrt(2/pi):', dec_up(WBAR * sqrt_up(2 / PI), 7))
print('RESULT p3mine done')
