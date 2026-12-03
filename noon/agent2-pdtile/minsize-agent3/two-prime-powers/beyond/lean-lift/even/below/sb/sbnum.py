# The numbers of author sb: the bound tau(m) of Theorem 5 for even m, in exact fractions.
# usage: sbnum.py MAX_M
import sys
from fractions import Fraction
from math import comb
from sblib import c, T, omega, omega_base, pat_G, three_bounds, ceil_div

MAXM = int(sys.argv[1]) if len(sys.argv) > 1 else 100

# the listed patterns (without 3); every other pattern is paid at half its base weight
LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
ALLSUM = Fraction(14671, 10 ** 6)       # kconst/one, Theorem 2 (0): the sum of the base weights of all patterns without 3
sum_list = sum(omega_base(p) for p in LIST)
REST = (ALLSUM - sum_list) / 2
assert REST > 0
print("listed patterns: %d; sum of their base weights %.9f; rest (0.014671 - sum)/2 = %.9f" % (len(LIST), sum_list, REST))
for p in LIST:
    print("  pattern", p, "G =", pat_G(p), "base weight %.3e" % omega_base(p))


def pname(pat):
    return "*".join("%d^%d" % (p, j) if j > 1 else "%d" % p for p, j in pat)


from sbfive import fill_tables, fill_two, F2TAB, F5, GHAT, T5star

LOWER = {26: 118578, 28: 449768, 30: 1706448, 32: 6502232, 36: 95428130, 40: 1415753058, 60: 1130414067831466}
NP24 = {10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}

fill_tables(MAXM)
if len(sys.argv) > 2 and sys.argv[2] == 'two':
    fill_two(MAXM)
    print('with the exact two-cell maximum (Lemma 4 (c)) for the pattern 5 with k = 2')
print()
print("part 1: per pattern, T(m; pattern)*1e6 (unit 2^m) with (k, N) where it is attained")
rows = {}
prev = None
for m in range(10, MAXM + 1, 2):
    terms = []
    for pat in LIST:
        t, wh = T(m, pat)
        terms.append((pat, t, wh))
    tau = sum(t for _, t, _ in terms) + REST
    # the version with the exact five-class number for pattern 5 with one cell
    f5, arg = F5(m)
    t5star, wh5 = T5star(m)
    t5_rest = t5star
    taustar = tau - terms[0][1] + t5star
    assert taustar <= tau
    if prev is not None:
        assert tau <= prev, "tau not monotone"
    prev = tau
    rows[m] = (tau, taustar, f5, arg, terms, t5_rest, wh5)
    if m in (26, 40, 60, 100) or m == MAXM:
        print("m = %d" % m)
        for pat, t, wh in terms:
            print("   %-12s %12.3f  at (k, N) = %s" % (pname(pat), float(t) * 1e6, wh))
        print("   rest         %12.3f" % (float(REST) * 1e6))
        print("   pattern 5, one cell, exact F5 = %d at %s : %.3f ; pattern 5 in tau*: %.3f at %s"
              % (f5, arg, float(Fraction(f5, 2 ** m)) * 1e6, float(t5_rest) * 1e6, wh5))
        print("   GHAT(%d) = %.6e at %s" % (m, float(GHAT[m][0]), GHAT[m][1]))

print()
print("part 2: the table.  tau: proved for this m and every larger even m (monotone); tau*: for this m only (exact F5)")
print("   m | tau(m) (unit 2^m) | tau/c_m (unit C(m,m/2)) | tau*(m) | tau*/c_m | even number 2*floor(tau* 2^(m-1)) | S1a: tau* <= 0.0034766 | S1b: tau*/c_m <= 0.035 | lower bound known | ratio")
S1A = Fraction(34766, 10 ** 7)
S1B = Fraction(35, 1000)
first_a = None
for m in range(10, MAXM + 1, 2):
    tau, taustar, f5, arg, terms, _, _ = rows[m]
    cm = c(m)
    nb = (taustar * 2 ** m).__floor__()
    nb -= nb % 2
    low = LOWER.get(m, NP24.get(m))
    if low is not None:
        assert nb >= low, "bound below a known count"
    a_ok = taustar <= S1A
    b_ok = taustar / cm <= S1B
    if tau <= S1A and first_a is None:
        first_a = m
    print("%4d | %.7f | %.6f | %.7f | %.6f | %d | %s | %s | %s | %s" % (
        m, float(tau), float(tau / cm), float(taustar), float(taustar / cm), nb, a_ok, b_ok,
        low if low is not None else "-", ("%.3f" % (nb / low)) if low else "-"))
print()
print("least even m with tau(m) <= 0.0034766 (then for every larger even m, by monotony):", first_a)
print("exact fractions of tau* at 26, 40:", rows[26][1] if 26 in rows else None, rows[40][1] if 40 in rows else None)
