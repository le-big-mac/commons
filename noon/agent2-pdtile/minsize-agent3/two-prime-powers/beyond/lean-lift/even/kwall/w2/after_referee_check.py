"""After the referee's report: its decorations evaluated with my evaluator (w2tools.py), the factor of the proof of
Theorem 2 (C) as the text has it, and the composition of decoration F of statement 7."""
import numpy as np
from collections import Counter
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
    aE = sorted(set(tuple(int(x) for x in row) for row in a[E & ~eq]))[:2]
    print(f"{name}\n   D = {sorted(D)} on Z_{L}, r = {r}, (n_0, n_1, n_2) = ({len(i0)}, {len(i1)}, {len(i2)}), d = {d}, k = {k}, e = {e}:\n   P(E) = {f(E)}, P(E0) = {f(E & eq)}, P(E1) = {f(E & ~eq)};  P(v_m(F) new at m, = |F|) = {f(EF)};  (1/4) 2^-e times it = {rhs};  P(E) <= that: {f(E) <= rhs}" + (f";  a on E1, first vectors: {aE}" if m <= 7 else ""))
facts("R1. the referee's counterexample to Proposition 1 (iii) as returned (n_1 odd)", [1, 7, 13, 14, 5, 3, 6, 12], 15, 15)
facts("R2. the referee's twelve elements on Z_105, layers (10, 2)", [7, 10, 25, 28, 35, 35, 40, 49, 55, 85, 91, 100], 105, 105)
facts("R3. the referee's fourteen elements on Z_105, layers (4, 6)", [5, 7, 20, 21, 28, 42, 49, 50, 63, 65, 80, 84, 91, 95], 105, 105)
facts("R4. the referee's fifteen elements on Z_105", [7, 10, 15, 25, 28, 35, 40, 49, 50, 55, 70, 85, 85, 91, 100], 105, 105)
print("at d = 105 with one cell: base weight", Fr(1, 2) * Fr(1, 8) * Fr(1, 32), "; half of it (e1's weight (ii))", Fr(1, 1024), "; 9/16384 =", float(Fr(9, 16384)), "; 1/1024 =", float(Fr(1, 1024)))
F = [1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]; c = Counter(F)
print("decoration F of statement 7:", len(F), "elements;", sum(1 for x in c.values() if x == 1), "single elements;", [(x, n) for x, n in c.items() if n > 1], "(residue, multiplicity) of the others")
print("the factor of the proof of Theorem 2 (C), F 2^-((q-3)(F-1)), for q = 5, F = 1..5:", [str(Fr(Fq, 2**((5 - 3) * (Fq - 1)))) for Fq in range(1, 6)], "; for q = 7:", [str(Fr(Fq, 2**((7 - 3) * (Fq - 1)))) for Fq in range(1, 6)])
