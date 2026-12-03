# The lead as it stands: every term at c_{ceil(m/N)} * (weight by pattern and cells), N up to k*g, nothing else.
from fractions import Fraction
from sblib import c, omega, omega_base, pat_G, pat_g, pat_P, ceil_div
LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
REST = (Fraction(14671, 10 ** 6) - sum(omega_base(p) for p in LIST)) / 2
for m in (26, 40, 60, 100, 200):
    tot = REST
    parts = []
    for pat in LIST:
        best = Fraction(0)
        for k in range(pat_G(pat), pat_G(pat) + 60):
            N = k * pat_g(pat)
            best = max(best, c(max(1, ceil_div(m, N))) * omega(pat, k))
        tot += best
        parts.append(float(best))
    print("m = %3d: lead as it stands %.7f * 2^m = %.6f * C(m, m/2); pattern 5: %.7f, pattern {5,7}: %.7f, pattern 25: %.7f"
          % (m, float(tot), float(tot / c(m)), parts[0], parts[3], parts[2]))
