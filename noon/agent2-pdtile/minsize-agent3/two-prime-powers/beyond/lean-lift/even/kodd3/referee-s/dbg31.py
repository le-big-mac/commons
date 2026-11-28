from rlib import *
from fractions import Fraction as Fr
from math import gcd
import rt6
D = [crt((t, 0, 0), (3, 5, 7)) for t in (1, 2)] + [crt((0, t, 0), (3, 5, 7)) for t in range(1, 5)] + [crt((0, 0, t), (3, 5, 7)) for t in range(1, 7)]
L = 105; r = len(D)
i1, i2 = 0, 1; Lp = 35; Lpp = gcd(Lp, D[i1] - D[i2]); print("L''", Lpp)
Ds = [D[i] % Lpp for i in range(r) if i != i2]; S_star = signings(r - 1)
ex, v = values_at(Ds, 35, S_star); print("D* has a value at 35 in", int(ex.sum()), "signings; parities", set(((v[ex] - (r - 1)) % 2).tolist()))
ex7, v7 = values_at(Ds, 7, S_star); ex5, v5 = values_at(Ds, 5, S_star)
ok = ex & ~(ex7 & (v7 == v)) & ~(ex5 & (v5 == v)); print("new at 35:", int(ok.sum()), "of", 1 << (r - 1))
