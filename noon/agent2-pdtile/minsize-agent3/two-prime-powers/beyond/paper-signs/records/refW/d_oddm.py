# odd m: m-2 copies of 0, one 1, one 2 on Z_3 -- exact count of bad signings (bad at 1 or at 3)
from itertools import product
from math import comb
for m in (3, 5, 7, 9, 11, 13):
    exps = [0]*(m-2) + [1, 2]
    bad = 0
    for eps in product((1, -1), repeat=m):
        c = [0, 0, 0]
        for s, e in zip(eps, exps): c[e % 3] += s
        at1 = (sum(c) == 0)
        at3 = (c[0] == c[1] == c[2])   # Phi_3 | c0 + c1 X + c2 X^2  iff  c0 = c1 = c2
        bad += at1 or at3
    print(m, bad, 2*comb(m-2, (m-1)//2), bad == 2*comb(m-2, (m-1)//2), "share*sqrt(m) =", round(bad/2**m*m**0.5, 4))
