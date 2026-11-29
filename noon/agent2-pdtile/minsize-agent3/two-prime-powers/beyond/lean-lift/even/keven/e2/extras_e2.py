"""Single decorations quoted in the text, and Lemma 5 (0): two or four elements that vanish have every class sum 0."""
import itertools, numpy as np
from fractions import Fraction as Fr
from kev import *
def terms(D, L):
    r = len(D); S = signs(r); av = all_values(D, L, S); par = r % 2; out = {}
    for d in sorted(av):                       # credited to the least divisor
        ex, v = av[d]; new = ex & ((v - par) % 2 == 0)
        for e in sorted(av):
            if e < d: new &= ~(av[e][0] & (av[e][1] == v))
        if new.any(): out[d] = Fr(int(new.sum()), 1 << r)
    return out
for D, L in [([1, 3, 4, 6, 7], 9), ([10, 25, 40, 9, 18, 27, 36], 45), ([3, 5, 6, 9, 10, 12], 15), ([1, 4, 7, 2, 5, 8], 9),
             ([1, 1, 3, 3, 6, 6, 9, 9, 18, 18], 27), ([47, 145], 405), ([35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90], 105), ([1, 2], 3)]:
    print(L, D, "K_same =", K_same(D, L), "K_other =", K_other(D, L), "credited (parity of r):", terms(D, L))
D, L = [1, 3, 4, 6, 7], 9; S = signs(5); ex, v = value(ev(S, D, 9)); v1 = value(ev(S, D, 1))[1]
print("{1,3,4,6,7} on Z_9: P(v_9 exists) =", Fr(int(ex.sum()), 32), " P(v_9 exists, = v_1) =", Fr(int((ex & (v == v1)).sum()), 32))
D, L = [10, 25, 40, 9, 18, 27, 36], 45; S = signs(7); av = all_values(D, L, S); ex, v = av[45]
new = ex & ~(av[15][0] & (av[15][1] == v)) & ~(av[9][0] & (av[9][1] == v))
print("{10,25,40,9,18,27,36} on Z_45: P(v_45 new at 45, parity of r) =", Fr(int((new & ((v - 1) % 2 == 0)).sum()), 128))
n = bad = withvan = 0
for L in (9, 15, 27, 45, 63, 105):
    for k in (1, 3):
        for T in itertools.combinations_with_replacement(range(L), k):
            T = [0] + list(T); r = len(T); S = signs(r); n += 1; anyv = False
            for d in divisors(L):
                if d == 1: continue
                z = vanishes(ev(S, T, d))
                if z.any():
                    anyv = True
                    for c in set(t % d for t in T):
                        idx = [i for i, t in enumerate(T) if t % d == c]
                        if np.any(S[z][:, idx].sum(axis=1) != 0): bad += 1
            withvan += anyv
print("two and four elements:", n, "multisets (one element 0) on Z_9, 15, 27, 45, 63, 105;", withvan, "with a vanishing signing at some d > 1; class sums not all 0:", bad)
