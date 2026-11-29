# Copy B of the referee.  Explicit products of two primes with shaped factors (both parities present in a factor, chains, fours).
from prod_test import factor_data, test_product
nz = lambda q: list(range(1, q))
m5 = [5, 10, 15, 20]
cases = [
 ("pairs over 5{1..4} on Z_25 x singles on Z_7", [(5, 2, nz(5) * 2 + m5), (7, 1, nz(7))]),
 ("pairs over 5{1..4} on Z_25 x singles+0 on Z_7", [(5, 2, nz(5) * 2 + m5), (7, 1, nz(7) + [0])]),
 ("chain of pairs of depth 2 on Z_25 x singles on Z_7", [(5, 2, nz(5) * 2 + m5 * 2), (7, 1, nz(7))]),
 ("pairs on Z_5 x pairs on Z_7", [(5, 1, nz(5) * 2), (7, 1, nz(7) * 2)]),
 ("pairs over 5{1..4} on Z_25 x singles on Z_11", [(5, 2, nz(5) * 2 + m5), (11, 1, nz(11))]),
 ("fours on Z_5 x singles on Z_7", [(5, 1, nz(5) * 4), (7, 1, nz(7))]),
 ("singles on Z_5 x singles over 7{1..6} on Z_49", [(5, 1, nz(5)), (7, 2, nz(7) + [7 * t for t in nz(7)])]),
 ("a full group over 5{1..4} on Z_25 x singles on Z_7", [(5, 2, [1, 6, 11, 16, 21] + m5), (7, 1, nz(7))]),
]
for name, fs in cases:
    facs = [factor_data(D, q ** a) for q, a, D in fs]
    res = test_product(facs, [q for q, a, D in fs])
    print(name, ": r =", res['r'], "; factors (K_same, K_other):", [(str(F['ks']), str(F['ko'])) for F in facs],
          "; product K_same =", res['Ks'], "K_other =", res['Ko'], "; f =", res['f'], "; equal:", res['eq'],
          "; Proposition P pointwise:", res['okP'], "; count (C):", res['okC'], "; K_same <= f <= prod(1+kappa):", res['okK'], "; Theorems 1, 2 on the factors:", res['okT'], flush=True)
