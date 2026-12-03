# w60_l1.py : the planner's constant 0.85 with the weights from a PLAIN LISTING only.
# (1) every pattern prime to 3 with kappa <= 60 listed from the definitions (largest prime q first, then the ranks
#     of the smaller primes with (j_p - 1)(p - 1) <= 60 - (q - 1)); tally (kappa+, need) against the formula's tally.
# (2) C60(201) := sum_{k<=60} w_k 2^(1-k) phi(201; 2k-2) + T60, T60 >= sum_{k>60} 2^(1-k/3) psi(k) (the count lemma
#     alone for every k > 60): an upper bound for r (U(r)/M(r) - W) at every odd r >= 201 that uses no count by formula.
import sys, time
from fractions import Fraction as Fr
from math import isqrt
from pat_l1 import primes_upto, tally_formula

t0 = time.time()
T = int(sys.argv[1]) if len(sys.argv) > 1 else 60
assert T % 3 == 0
ps = primes_upto(T + 1)
tal = {}
count = 0
for qi, q in enumerate(ps):
    smax = T - (q - 1)
    if smax < 0:
        break
    small = ps[:qi]
    # ranks of q: 1 .. 1 + smax // (q-1)
    for jq in range(1, 2 + smax // (q - 1)):
        sq = (jq - 1) * (q - 1)
        # iterative product over the smaller primes: state (s so far, number of primes so far capped at 2)
        stack = [(0, sq, 1)]          # (index in small, s, number of primes)
        while stack:
            i, s, npr = stack.pop()
            if i == len(small):
                count += 1
                kap = s + q - 1
                if npr == 1:
                    key = (kap, q + 2 * s)
                else:
                    key = (kap + 1, q + 2 * s if s > 0 else q + 1)
                tal[key] = tal.get(key, 0) + 1
                continue
            p = small[i]
            stack.append((i + 1, s, npr))                     # p absent
            j = 1
            while (j - 1) * (p - 1) <= smax:
                stack.append((i + 1, max(s, (j - 1) * (p - 1)), 2))
                j += 1
talF, _ = tally_formula(lambda q, s: s + q - 1 <= T)
print("(1) plain listing of the patterns prime to 3 with kappa <= %d: %d patterns, %d keys (kappa+, need); the formula: %d patterns, %d keys; equal: %s; seconds %.1f"
      % (T, count, len(tal), sum(talF.values()), len(talF), tal == talF, time.time() - t0))
w = {}
for (k, need), c in tal.items():
    if k <= T:
        w[k] = w.get(k, 0) + c
S = 10 ** 40
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)
PI_UP = Fr(31415926536, 10 ** 10)
CB_DN = Fr(12599, 10000)
assert CB_DN ** 3 < 2
main = Fr(0)
for k in range(4, T + 1):
    c = w.get(k, 0)
    if c:
        main += Fr(2 * c, 2 ** k) * 201 * (sqrt_up(Fr(202, 202 - (2 * k - 2))) - 1)
# a_61 = 2^(1 - 61/3) psi(61) = 2^(-19) * 2^(-1/3) * 2*60*sqrt(121 pi);  2^(-1/3) < 1/CB_DN
a61 = Fr(1, 2 ** (T // 3 - 1)) / CB_DN * 2 * T * sqrt_up(PI_UP * (2 * T + 1))     # a_(T+1), T a multiple of 3
ratio = (1 / CB_DN) * Fr(T + 1, T) * sqrt_up(Fr(2 * T + 3, 2 * T + 1))
T60 = a61 / (1 - ratio)
print("(2) main terms k <= T: <= %.7f; a_(T+1) < %.6e, ratio < %.6f, tail terms < %.6f; C_T(201) <= %.6f; <= 0.85: %s" % (
    float(main), float(a61), float(ratio), float(T60), float(main + T60), main + T60 <= Fr(85, 100)))
W60 = sum(Fr(2 * c, 2 ** k) for k, c in w.items())
# tail of the weight beyond 60 by the count lemma: < 7.7 * 2^(-20)
print("    W_T = %.15f; W < W_T + 7.7*2^(-T/3) = %.9f; < 0.190110 by the listing alone: %s" % (float(W60), float(W60 + Fr(77, 10) / 2 ** (T // 3)), W60 + Fr(77, 10) / 2 ** (T // 3) < Fr(190110, 10 ** 6)))
print("seconds %.1f" % (time.time() - t0))
