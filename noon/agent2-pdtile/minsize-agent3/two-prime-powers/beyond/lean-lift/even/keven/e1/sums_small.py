"""U_1*: the sum over the patterns that are not powers of 3 and have rank of 3 at most 1, with the weights of
Lemma 3 for the patterns with 3 at rank 1 (layers of 2 or 4 elements), and what Theorem A then gives.
Same list, formula and tail as sums_e1.py (imported)."""
import sys
sys.argv = sys.argv[:1]
from sums_e1 import *
def w_small(pat, G):
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    assert d[3] == 1 and len(pat) >= 2
    if len(pat) == 2:
        q, rho = pat[1]
        if (q, rho) == (5, 1): return Fr(257, 131072)
        return half**(G - 1) * Fr(1, 4**(q - 1))
    return base(pat, G) / 2
sel = [(p, G) for p, G in non3 if rk3(p) <= 1]
for p, G in sel: assert w_small(p, G) <= w1b(p, G) <= Fr(1, 2**(G + p[-1][0] - 3)), p     # below the first text's 2^-(N-2), so its tail applies
no3 = sum(w_small(p, G) for p, G in sel if rk3(p) == 0); r1 = sum(w_small(p, G) for p, G in sel if rk3(p) == 1)
U = no3 + r1 + rest
print("\n==== sums_small ====")
print(f"patterns without 3 (list): {float(no3):.6f};  3 at rank 1 with Lemma 3 (list): {float(r1):.6f} (with the first text's weights: {float(sum(w1b(p, G) for p, G in sel if rk3(p) == 1)):.6f});  rest < {up(rest, 7)}")
print(f"U_1* < {up(U)}    exact: {U}")
print("largest terms with 3 at rank 1:", [(str(p), str(w_small(p, G))) for p, G in sorted([t for t in sel if rk3(t[0]) == 1], key=lambda t: -w_small(*t))[:8]])
X = {"Theorem K: 0.248953": Fr(248953, 10**6), "(1a): 0.223051": Fr(223051, 10**6), "(0): 0.014671": Fr(14671, 10**6)}
cases = {"(2,2)": (Fr(1, 8), Fr(1, 4)), "(2,4),(4,2)": (Fr(1, 8), Fr(3, 16)), "(4,4)": (Fr(17, 128), Fr(9, 64))}
for xl, x in X.items():
    print(f"with K_same(D') - 1 <= {xl}:  " + ";  ".join(f"{cl}: 1 + {t} + U_1* + {rho} x < {up(1 + t + U + rho * x)}" for cl, (t, rho) in cases.items()))
# D' again with layers of 2 or 4 elements: one more step, then Theorem K
b1 = max(t + U + rho * Fr(248953, 10**6) for t, rho in cases.values())
print(f"largest of the three with Theorem K: {up(b1)};  if D' is of the same kind (one more step): " + ";  ".join(f"{cl}: < {up(1 + t + U + rho * b1)}" for cl, (t, rho) in cases.items()))
print(f"all inner decorations of the same kind, pairs: fixed point 1 + (4/3)(1/8 + U_1*) < {up(1 + Fr(4, 3) * (Fr(1, 8) + U))};  7/6 = {float(Fr(7, 6)):.6f}")
fam = Fr(1, 128) + Fr(3, 8192) + Fr(1, 512) + Fr(4097, 8388608) + Fr(1, 8192)
print(f"the record decoration: its divisors other than powers of 3 add {fam} = {float(fam):.6f} (the third text's table); all of them are divisors with 9 not dividing d")
print(f"shape (1b) as a whole with Lemma 3 not available (layers of 6 or more): unchanged 1.247776")
