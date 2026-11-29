"""Single decorations, exact: P(E), P(E0), P(E1) at d, and the right side (1/4) 2^-e P(v_m(F) new at m, = |F|) of e1's Lemma 3 (i)."""
import numpy as np
from fractions import Fraction as Fr
from w2tools import *
def rad(n):
    out = 1
    for p in primes_of(n): out *= p
    return out
def facts(name, D, L, d):
    r = len(D); S = signs(r); m = d // 3; N = 1 << r; cols = list(range(r))
    i0 = [i for i in cols if D[i] % 3 == 0]; i1 = [i for i in cols if D[i] % 3 == 1]; i2 = [i for i in cols if D[i] % 3 == 2]
    new, v = new_at(S, D, cols, d); E = new & ((v - r) % 2 == 0)
    a = classsums(S, [D[i] for i in i1], i1, m) - classsums(S, [D[i] for i in i2], i2, m)
    eq = ~np.any(a != 0, axis=1)
    iF = i0 + i1; newF, vF = new_at(S, [D[i] for i in iF], iF, m, flip=set(i1)); EF = newF & ((vF - len(iF)) % 2 == 0)
    m0 = m // rad(m); k = len(set([0] + [b % m0 for b in D])); e = k - len(set([0] + [D[i] % m0 for i in iF]))
    f = lambda M: Fr(int(M.sum()), N)
    rhs = Fr(1, 4) * Fr(1, 2**e) * f(EF)
    vals = sorted(set(int(x) for x in v[E]))
    print(f"{name}\n   D = {sorted(D)} on Z_{L}, r = {r}, layers ({len(i1)}, {len(i2)}), d = {d}, k = {k}, e = {e}:\n   P(E) = {f(E)}, P(E0) = {f(E & eq)}, P(E1) = {f(E & ~eq)};  (1/4) 2^-e P(v_m(F) new at m, = |F|) = {rhs};  P(E) <= that: {f(E) <= rhs};  values met on E: {vals}")
facts("A. layers (8,2): pairs of the class 1 at the four nonzero classes mod 5, a pair of the class 2 at 0 mod 5", [1, 1, 4, 4, 7, 7, 13, 13, 5, 5], 15, 15)
facts("B. layers (2,8): the same with the classes 1 and 2 exchanged (D -> -D)", [2, 2, 8, 8, 11, 11, 14, 14, 10, 10], 15, 15)
facts("C. Z_75, two cells, both odd", [1, 10, 16, 20, 31, 40, 45, 46, 50, 55, 61], 75, 75)
facts("D. Z_75, two cells, the pairs of A in the zero cell and a pair of the class 0 in the cell 1", [10, 10, 40, 40, 50, 50, 51, 51, 55, 55, 70, 70], 75, 75)
facts("E. Z_21, layers (12,2)", [1, 1, 4, 4, 10, 10, 13, 13, 14, 14, 16, 16, 19, 19], 21, 21)
facts("F. Z_15, both parts positive: single elements", [1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14], 15, 15)
facts("G. e1's two cells of 75 with layers (2,2) (the referee's eleven elements)", [55, 10, 5, 35, 15, 45, 51, 6, 36, 66, 21], 75, 75)
