"""Z20b, after the reports: referee z20bb's three multisets on Z_75, counted again by my counter (lib3.py on zcnt.py, exact).
(1), (2): 3-split (10,5,5) (classes of odd sizes), sizes (8,4,4,4) and (10,4,4,2) modulo 5: |Y(C)|, the witness divisors,
and whether a pair of classes with unequal sums is of the kind E (the modulus has no prime above 5, so none can be).
(3): sizes (10,4,4,2) modulo 5: the signings of N'(C) (sum != 0, bad at 5 or 25), those bad at 25."""
import numpy as np
from lib3 import *
S = Signings(20)
M = [("referee z20bb's first multiset", [0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 15, 25, 30, 45, 50, 60]),
     ("referee z20bb's second multiset", [0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 15, 25, 30, 30, 30, 45, 50, 60])]
for name, C in M:
    r = study(C, 75, S); K = r['K']; Y = r['Y']; cs = r['csum']
    sizes5 = sorted((sum(1 for b in C if b % 5 == q) for q in range(5)), reverse=True)
    nE = 0
    for c in Y:
        e = signs_of(int(c), 20); a = [int(cs[t][c]) for t in range(3)]
        for s in range(3):
            for t in range(s + 1, 3):
                if a[s] != a[t] and kindE([C[k] for k in K[s] + K[t]], [e[k] for k in K[s]] + [-e[k] for k in K[t]], 75): nE += 1
    wit = {d: int(w[Y].sum()) for d, w in r['wit'].items() if w[Y].any()}
    print('%s %s on Z_75: 3-split %s, sizes modulo 5 %s, |Y(C)| = %d, signings of Y(C) by witness divisor 3^j e: %s, pairs of the kind E: %d, |Z(C)| = %d'
          % (name, C, tuple(len(k) for k in K), sizes5, len(Y), wit, nE, int(r['Z'].sum())))
    assert len(Y) == 1296 and tuple(len(k) for k in K) == (10, 5, 5) and nE == 0
C = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 51, 51, 51, 51, 52, 52, 52, 52, 53, 53]
b5 = S.bad_at(C, 5); b25 = S.bad_at(C, 25); nz = S.sums() != 0
sizes5 = sorted((sum(1 for b in C if b % 5 == q) for q in range(5)), reverse=True)
print("referee z20bb's third multiset %s on Z_75: sizes modulo 5 %s; signings with sum != 0 bad at 25: %d, bad at 5: %d, |N'(C)| = %d (the modulus has no divisor > 1 prime to 15: none is of the kind E)"
      % (C, sizes5, int((b25 & nz).sum()), int((b5 & nz).sum()), int(((b5 | b25) & nz).sum())))
assert int((b25 & nz).sum()) == 144
