# Copy B of the referee.  Products of three primes in which every factor has a value other than v_1 at some signing.
import sys
from fractions import Fraction
from prod_test import factor_data, test_product
nz = lambda q: list(range(1, q))
cases = [
 ("singles x singles x singles, Z_385", [(5, 1, nz(5)), (7, 1, nz(7)), (11, 1, nz(11))]),
 ("singles+0 x singles x singles, Z_385", [(5, 1, nz(5) + [0]), (7, 1, nz(7)), (11, 1, nz(11))]),
 ("singles x singles+0 x singles+0, Z_385", [(5, 1, nz(5)), (7, 1, nz(7) + [0]), (11, 1, nz(11) + [0])]),
 ("{1,1,1,2,3,4} x singles x singles, Z_385", [(5, 1, [1, 1, 1, 2, 3, 4]), (7, 1, nz(7)), (11, 1, nz(11))]),
 ("singles x singles x singles, Z_455", [(5, 1, nz(5)), (7, 1, nz(7)), (13, 1, nz(13))]),
 ("lifted singles on Z_25 x singles x singles, Z_1925", [(5, 2, [1, 7, 13, 24]), (7, 1, nz(7)), (11, 1, nz(11))]),
 ("singles over 5{1,2,3,4} on Z_25 x singles x singles, Z_1925 (24 elements)", [(5, 2, nz(5) + [5, 10, 15, 20]), (7, 1, nz(7)), (11, 1, nz(11))]),
 ("pairs x singles x singles, Z_385 (24 elements)", [(5, 1, nz(5) * 2), (7, 1, nz(7)), (11, 1, nz(11))]),
]
sel = [int(x) for x in sys.argv[1].split(',')]
for i in sel:
    name, fs = cases[i]
    facs = [factor_data(D, q ** a) for q, a, D in fs]
    res = test_product(facs, [q for q, a, D in fs])
    print(name, ": r =", res['r'], "; factors (K_same, K_other):", [(str(F['ks']), str(F['ko'])) for F in facs],
          "; product K_same =", res['Ks'], "K_other =", res['Ko'], "; f =", res['f'], "; equal:", res['eq'],
          "; Proposition P pointwise:", res['okP'], "; count (C):", res['okC'], "; K_same <= f <= prod(1+kappa):", res['okK'], "; prod =", float(res['prod']), flush=True)
