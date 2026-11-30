# Referee: a second count, by another method (floating evaluation at exp(2 pi i t / d), all 4096 signings, threshold 1e-9),
# of the classes of twelve with 146 that I built, and of the account's sixteen with 15174.
import json, cmath, itertools
import numpy as np
import rf_lib as L
def float_counts(X, n):
    m = len(X)
    S = L.signs(m)
    sums = S.sum(axis=1)
    j, sizes, parts = L.split3(X, n)
    bad = (sums == 0)
    O = np.zeros(1 << m, dtype=bool)
    for d in L.divisors(n):
        if d == 1:
            continue
        z = cmath.exp(2j * cmath.pi / d)
        b = np.abs(S @ np.array([z ** (x % d) for x in X])) < 1e-9
        bad |= b
        if j is not None and L.v3(d) >= j:
            O |= b
    return int(bad.sum()), int((O & (sums != 0)).sum()), sizes
cases = [("T12's", 45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]), ("the referee's (3,3,2,2,2)", 45, [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38])]
for name, (n0, X) in sorted(json.load(open('struct146.json')).items()):
    cases.append((name, n0, X))
for name, n, X in cases:
    bad, o, sizes = float_counts(X, n)
    exact = L.pieces(X, n)
    eb = int(L.all_bad(X, n).sum())
    print(name, "Z_%d" % n, X, "float: bad", bad, "O*", o, "; exact: bad", eb, "O*", exact['O'], "; equal:", bad == eb and o == exact['O'])
for name, n, X in [("the account's sixteen (section 31)", 135, [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]),
                   ("mine", 135, [15, 15, 55, 55, 66, 66, 78, 78, 81, 81, 87, 87, 110, 110, 114, 114])]:
    bad, o, sizes = float_counts(X, n)
    p = L.pieces(X, n)
    eb = int(L.all_bad(X, n).sum())
    print(name, "Z_%d" % n, X, "3-split", sizes, "float: bad", bad, "; exact: bad", eb, "= 12870 +", eb - 12870, "; N'", p['Np'], "; II\\F0", p['II'],
          "; III\\F0", p['III'], "; III outside F_0 and N':", int((p['a_III'] & ~p['a_N']).sum()),
          "; II outside F_0 and N':", int((p['a_II'] & ~p['a_N']).sum()), "; equal:", bad == eb)
