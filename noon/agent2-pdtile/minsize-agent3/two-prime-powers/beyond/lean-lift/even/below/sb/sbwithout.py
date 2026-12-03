# What carries what (referee sbb's finding, formed again here): tau* at 26..60 and the least m with tau(m) <= 0.0034766,
# with one bound left out at a time: Lemma 3 (d), Lemma 3 (c), Lemma E7, Lemma 4 (c).
from fractions import Fraction
import sblib
import sbfive
from sblib import c, omega_base

LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
REST = (Fraction(14671, 10 ** 6) - sum(omega_base(p) for p in LIST)) / 2
S1A = Fraction(34766, 10 ** 7)
BIG = Fraction(10)
orig_three = sblib.three_bounds
orig_omega = sblib.omega
sbfive.fill_tables(60)
sbfive.fill_two(60)
F2 = dict(sbfive.F2TAB)


def run(name, drop=None, no_e7=False, no_4c=False):
    def three(m, pat, k, N, h=None):
        b = list(orig_three(m, pat, k, N, h))
        if drop is not None:
            b[drop] = BIG
        return tuple(b)

    def om(pat, k):
        if no_e7 and pat == ((7, 1),):
            return Fraction(1, 2 ** (k - 1) * 4 ** 5)
        return orig_omega(pat, k)
    sblib.omega = om                     # three_bounds and T look these names up in sblib
    sblib.three_bounds = three
    sbfive.three_bounds = three
    sbfive.omega = om
    sbfive.F2TAB.clear()
    if not no_4c:
        sbfive.F2TAB.update(F2)
    # the stopping rule of T for large N (2^-r <= best) is valid while Lemma 3 (c) or (d) is in the least: both are <= 2^-r
    taus, tstars = {}, {}
    for m in range(26, 121, 2):
        terms = [sblib.T(m, pat)[0] for pat in LIST]
        taus[m] = sum(terms) + REST
        if m <= 60:
            tstars[m] = taus[m] - terms[0] + sbfive.T5star(m)[0]
    above = [m for m in sorted(tstars) if tstars[m] > S1A]
    first = min(m for m in taus if taus[m] <= S1A)
    assert all(taus[m] <= S1A for m in taus if m >= first)
    print("%-22s tau* > 0.0034766 at m = %s (of 26..60); least m with tau(m) <= 0.0034766: %d; tau*(34) = %.7f, tau*(40) = %.7f, tau(56) = %.7f"
          % (name, above, first, float(tstars[34]), float(tstars[40]), float(taus[56])), flush=True)
    return taus, tstars


base = run("as in the text")
a = run("without Lemma 3 (d)", drop=2)
b = run("without Lemma 3 (c)", drop=1)
print("   without Lemma 3 (c): tau*(m) for m = 34..60 and tau(56) the same as in the text: %s"
      % (all(b[1][m] == base[1][m] for m in range(34, 61, 2)) and b[0][56] == base[0][56]))
run("without Lemma E7", no_e7=True)
run("without Lemma 4 (c)", no_4c=True)
