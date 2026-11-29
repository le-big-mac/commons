"""The sum of the weights over the patterns that are not powers of 3 and have 3 absent or at rank 1,
with role W2's weights for 3 at rank 1 (ALL even layers).  The list of patterns, the base weights, the product
formula for 33 < N <= 61 and the allowance are those of e1's `sums_e1.py` (copied here as `sums_e1_copy.py`;
by e1's text they are copied from the first text's `sums3.py`)."""
import sys
sys.argv = sys.argv[:1]
from sums_e1_copy import *
H5 = Fr(1025, 524288)
def Hhat(q): return H5 / 4**(q - 5)
def L3w(q, k):
    w = half**(k - 1) * Fr(1, 4**(q - 1))
    return min(w, Fr(257, 131072)) if q == 5 else w
def caseC(q, k): return L3w(q, k) + Hhat(q) * half**(k - 1)
def caseN(q, k): return half**(k - 1) * Fr(1, 4**(q - 2)) / 2 if k >= 2 else Fr(0)
def w_small(pat, G):          # e1's Lemma 3 (layers of two or four)
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    if len(pat) == 2:
        q, rho = pat[1]
        if (q, rho) == (5, 1): return Fr(257, 131072)
        return half**(G - 1) * Fr(1, 4**(q - 1))
    return base(pat, G) / 2
def w_all(pat, G):            # this text: all even layers
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    assert d[3] == 1 and len(pat) >= 2
    if len(pat) == 2:
        q, rho = pat[1]
        ks = range(G, G + 6)   # the bounds do not increase with k from k = 2 on
        return max(max(caseC(q, k), caseN(q, k)) for k in ks)
    return base(pat, G)
for q in (5, 7, 11, 13):
    for k in range(1, 12): assert caseC(q, k + 1) <= caseC(q, k) and (k < 2 or caseN(q, k + 1) <= caseN(q, k))
sel = [(p, G) for p, G in non3 if rk3(p) <= 1]
for p, G in sel:
    assert w_small(p, G) <= w_all(p, G) <= base(p, G) <= Fr(1, 2**(G + p[-1][0] - 3)), p
    assert w_all(p, G) <= 2 * w_small(p, G), p
no3 = sum(w_all(p, G) for p, G in sel if rk3(p) == 0)
r1 = [(p, G) for p, G in sel if rk3(p) == 1]
one = sum(w_all(p, G) for p, G in r1 if len(p) == 2); many = sum(w_all(p, G) for p, G in r1 if len(p) > 2)
one_s = sum(w_small(p, G) for p, G in r1 if len(p) == 2); many_s = sum(w_small(p, G) for p, G in r1 if len(p) > 2)
U1 = no3 + one_s + many_s + rest; U2 = no3 + one + many + rest
print("\n==== sums_w2 ====")
print(f"patterns in the list with 3 absent: {sum(1 for p, G in sel if rk3(p) == 0)};  with 3 at rank 1 and one more prime: {sum(1 for p, G in r1 if len(p) == 2)};  with 3 at rank 1 and two or more: {sum(1 for p, G in r1 if len(p) > 2)}")
print(f"3 absent (list): {float(no3):.6f};  rest (all patterns with N > 33) < {up(rest, 7)}")
print(f"3 at rank 1, one more prime (d = 3 q^j):  this text {float(one):.6f}   e1's Lemma 3 {float(one_s):.6f}   ratio {float(one / one_s):.4f}")
print(f"3 at rank 1, two or more primes:           this text {float(many):.6f} (base weights)   e1's Lemma 3 {float(many_s):.6f}")
print(f"U_1* (e1, layers of two or four) < {up(U1, 7)};   U_2 (all even layers) < {up(U2, 7)}    exact U_2 = {U2}")
print(f"the first text's weights for 3 at rank 1: {float(sum(w1b(p, G) for p, G in r1)):.6f};  with them the sum is < {up(no3 + sum(w1b(p, G) for p, G in r1) + rest)}")
print("largest terms with 3 at rank 1 (this text):", [(str(p), str(w_all(p, G)), f"{float(w_all(p, G)):.6f}") for p, G in sorted(r1, key=lambda t: -w_all(*t))[:8]])
print("weights for 3 q^j by q and rank (this text | e1):", [(str(p[1]), str(w_all(p, G)), str(w_small(p, G))) for p, G in r1 if len(p) == 2 and p[1][0] <= 11 and p[1][1] <= 3])
S1 = Fr(4, 3) * (Fr(1, 8) + U2)
print(f"for comparison only (not a claim about any decoration with large layers): (4/3)(1/8 + U_2) = {float(S1):.6f};  with U_1*: {float(Fr(4, 3) * (Fr(1, 8) + U1)):.6f}")
print("\nNOT PROVED, what the sum would be under hypotheses:")
w15 = Fr(2053, 524288)
print(f"  (h1) if the pattern 15 had the weight 257/131072 (E0 and E1 not adding up at one cell): {float(U2 - w15 + Fr(257, 131072)):.6f}")
print(f"  (h2) (h1) and half the base weight for two or more primes: {float(U2 - w15 + Fr(257, 131072) - many + many_s):.6f}")
print(f"  (h3) only half the base weight for two or more primes: {float(U2 - many + many_s):.6f}")
E1_FRACTION = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)   # printed in e1's `sums_small.out`
print(f"\nU_1* computed here equals the fraction printed in e1's sums_small.out: {U1 == E1_FRACTION}")
