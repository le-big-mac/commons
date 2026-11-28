"""Recomputation, with my own library, of the facts of the referees' reports that the text now carries in their
wording (written after the two referees' reports; see the last section of result.md).  All signings, in pieces."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import numpy as np
from kodd_lib import values, signs, count_distinct, K_pair, divisors
from below import k_singles, primes_upto
def K_chunked(L, D, chunk=4096):
    r = len(D); E = signs(r); cs = co = 0
    for i in range(0, len(E), chunk):
        vals = values(L, D, E[i:i + chunk]); cols = [vals[d] for d in sorted(vals)]
        cs += int(count_distinct(cols, r % 2).sum()); co += int(count_distinct(cols, (r + 1) % 2).sum())
    return Fr(cs, len(E)), Fr(co, len(E))
# (a) referee A, required change 2: Lemma T's inequality is strict at 15 elements on Z_105
D = [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72]
ks, ko = K_pair(105, D)
b1, b2 = 70, 35; Lp = 35; Lpp = math.gcd(Lp, b1 - b2)
Do = [x % Lp for x in D]; Ds = [x % Lpp for x in D if x % 3 == 0] + [b1 % Lpp]
ko_o = K_pair(Lp, Do)[1]; ks_s = K_pair(Lpp, Ds)[0]
print(f"(a) Z_105 {D}: K_other(D) = {ko} = {Fr(ko.numerator * (16384 // ko.denominator), 1)}/16384; "
      f"K_other(D°) + K_same(D*)/2 = {ko_o + ks_s / 2} = {(ko_o + ks_s / 2) * 16384}/16384; strict: {ko < ko_o + ks_s / 2}")
# (b) referee A, required change 4: 59/128 in shape (OO)
D = [95, 283, 250, 195, 209, 55, 116, 237]
print(f"(b) Z_315 {D}: n_1 = {sum(1 for x in D if x % 3 == 1)}, n_2 = {sum(1 for x in D if x % 3 == 2)}; (K_same, K_other) = {K_pair(315, D)}")
# (c) referee B's largest value in shape (OO)
D = [140, 150, 175, 225, 350, 375, 450, 483, 504, 700, 910, 1125, 1190, 1197, 1281, 1350]
print(f"(c) Z_1575 {D} ({len(D)} elements): n_1 = {sum(1 for x in D if x % 3 == 1)}, n_2 = {sum(1 for x in D if x % 3 == 2)}; "
      f"(K_same, K_other) = {K_chunked(1575, D, 2048)}", flush=True)
# (d) referee B's largest value in shape (N): one element in each nonzero class modulo 5, 7, 11 on Z_385
s, o, c = k_singles([5, 7, 11])
print(f"(d) singles of 5, 7, 11 by Proposition P (below.py): K_other = {o} = {float(o):.6f}")
# (e) the column of coincidences in the table of section 8: both parities; the loss in K_other
for pm in (11, 13, 17, 23, 31):
    ps = primes_upto(pm); s, o, c = k_singles(ps)
    po = Fr(1); pmn = Fr(1)
    for p in ps: po *= 1 + Fr(1, 2**(p - 2)); pmn *= 1 - Fr(1, 2**(p - 2))
    loss = (po - pmn) / 2 - o
    print(f"(e) primes 3..{pm}: expected coincidences, both parities: {float(c):.4e}; loss in K_other: {float(loss):.4e}; "
          f"loss in K_same: {float((po + pmn) / 2 - s):.4e}")
# (f) referee B's remark on squarefree moduli: 1/2 + prod_{p>=5}(1+f_p) - 1 - (1/2) sum_{5<=p<q} f_p f_q, upper bound
PMAX = 199; Q5 = [p for p in primes_upto(PMAX) if p >= 5]
prod = Fr(1)
for p in Q5: prod *= 1 + Fr(1, 2**(p - 2))
prod_upper = prod * (1 + Fr(8, 3) / 2**PMAX)          # primes above 199: factor at most exp((4/3) 2^-199) <= 1 + (8/3) 2^-199
corrS_lower = Fr(1, 2) * sum(Fr(1, 2**(p - 2)) * Fr(1, 2**(q - 2)) for i, p in enumerate(Q5) for q in Q5[i + 1:])
val = Fr(1, 2) + prod_upper - 1 - corrS_lower
print(f"(f) squarefree, shape (S11): upper bound {float(val):.12f}  (< 0.6608872972: {val < Fr(6608872972, 10**10)})")
# (g) referee A's remark: without the term H
import json
B = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bounds.json')))
print("(g) 1/2 + A5 + C0 - corr_S, from the rounded numbers of bounds.json:", float(Fr(1, 2) + Fr(B['A5']) + Fr(B['C0']) - Fr(B['corrS'])))
