# w_l1.py : the weights of the patterns prime to 3 by kappa+, the limit W, the count lemma, and the constants C(r0).
#   w_k  = number of patterns e prime to 3 with kappa+(e) = k
#   W_K  = sum over k <= K of w_k 2^(1-k)            (exact fraction),  W = lim W_K
#   A_K  = sum over k <= K of (k-1) w_k 2^(1-k)
#   phi(r0; t) = r0 * (sqrt((r0+1)/(r0+1-t)) - 1)
#   C(r0) = sum over k <= 100 of w_k 2^(1-k) phi(r0; 2k-2)  +  T100,   T100 >= sum over k > 100 of 2^(1-k/3) psi(k),
#   psi(k) = 2 (k-1) sqrt(pi (2k-1)).
# Every number printed as "<=" or "<" is an upper bound formed in exact fractions with square roots rounded up
# (isqrt + 1); every number printed as ">=" a lower bound formed alike.
import sys, time
from fractions import Fraction as Fr
from math import isqrt, comb
from pat_l1 import tally_formula, tally_listing

t0 = time.time()
K2 = 400
S = 10 ** 40


def sqrt_up(x):          # x a Fraction >= 0; returns a Fraction >= sqrt(x)
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)


def sqrt_dn(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S), x.denominator * S)


def dec(x, d=18):         # decimal string of a Fraction, truncated toward 0 (x >= 0)
    n = x.numerator * 10 ** d // x.denominator
    s = str(n).rjust(d + 1, "0")
    return s[:-d] + "." + s[-d:]


# 1. the tally by the formula and by a plain listing
tal, npairs = tally_formula(lambda q, s: s + q - 1 <= K2)        # every pattern with kappa <= K2
TL = 44
talF, _ = tally_formula(lambda q, s: s + q - 1 <= TL)
talL, nlist = tally_listing(TL)
print("1. plain listing of the patterns prime to 3 with kappa <= %d: %d patterns, %d keys (kappa+, need);" % (TL, nlist, len(talL)))
print("   tally by the formula over the same range: %d patterns, %d keys; equal: %s" % (sum(talF.values()), len(talF), talF == talL))
w = {}
for (k, need), c in tal.items():
    if k <= K2:
        w[k] = w.get(k, 0) + c
print("   w_k for k = 4..24:", [w.get(k, 0) for k in range(4, 25)])
print("   parity: w_k = 0 or 1.. one-prime patterns have even kappa+, others odd; least k with w_k > 0:", min(w))
# need <= 2 kappa <= 2 kappa+ for every pattern in the tally
print("   need(e) <= 2 kappa+(e) - 3 in every key: %s; need >= kappa+ in every key: %s" % (
    all(need <= 2 * k - 3 for (k, need) in tal), all(need >= k for (k, need) in tal)))

# 2. the count lemma: #{e : kappa(e) <= t} <= C(2 tau, tau) - 1, tau = floor(t/3)
nk = {}
for (k, need), c in tal.items():
    # kappa = k for one prime (k even), k - 1 for more (k odd)
    kap = k if k % 2 == 0 else k - 1
    nk[kap] = nk.get(kap, 0) + c
cum = 0
worst = None
okc = True
for t in range(0, K2 + 1):
    cum += nk.get(t, 0)
    tau = t // 3
    bd = comb(2 * tau, tau) - 1
    if cum > bd:
        okc = False
    if cum > 0:
        ratio = Fr(cum, bd)
        if worst is None or ratio > worst[0]:
            worst = (ratio, t, cum, bd)
print("2. count lemma #{kappa(e) <= t} <= C(2 floor(t/3), floor(t/3)) - 1 for t = 0..%d: %s; closest at t = %d: %d against %d"
      % (K2, okc, worst[1], worst[2], worst[3]))
cumk = 0
okw = True
for k in range(0, K2 + 1):
    cumk += w.get(k, 0)
    if cumk ** 3 >= 4 ** k:           # cumk < 4^(k/3)
        okw = False
print("   #{kappa+(e) <= k} < 4^(k/3) for k = 0..%d: %s" % (K2, okw))

# 3. W_K, A_K, and the tail bound  V(K) := sum_{k>K} w_k 2^(1-k) < 2^(1-K/3)/(2^(1/3)-1) < 7.7 * 2^(-K/3)
print("3. W_K = sum_{k<=K} w_k 2^(1-k) and A_K = sum_{k<=K} (k-1) w_k 2^(1-k), exact, digits cut off:")
WK = {}
AK = {}
accW = Fr(0)
accA = Fr(0)
for k in range(0, K2 + 1):
    c = w.get(k, 0)
    if c:
        accW += Fr(2 * c, 2 ** k)
        accA += Fr(2 * c * (k - 1), 2 ** k)
    WK[k] = accW
    AK[k] = accA
for K in (12, 20, 40, 60, 100, 150, 200, 300, 400):
    # 2^(-K/3) <= upper bound: cube root by integers: 2^(-K/3) = (2^(-K))^(1/3)
    num = 77 * 10 ** 60
    # upper bound for 7.7 * 2^(-K/3): smallest integer x with (x/10^61)^3 >= 7.7^3 * 2^(-K) is found by integer cube root
    lo, hi = 0, 10 ** 63
    target_num = 77 ** 3 * 10 ** 180          # (x/10^61)^3 >= (77/10)^3 / 2^K  <=>  x^3 * 2^K >= 77^3 * 10^180
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 * 2 ** K >= target_num:
            hi = mid
        else:
            lo = mid + 1
    tailb = Fr(lo, 10 ** 61)
    print("   K = %3d: W_K = %s  A_K = %s  tail of the weight < 7.7*2^(-K/3) < %.3e" % (K, dec(WK[K], 24), dec(AK[K], 15), float(tailb)))
print("   7.7 >= 2/(2^(1/3)-1): %s (2^(1/3) > 1.2599 because 1.2599^3 = %s < 2; 2/0.2599 = %s)" % (
    Fr(12599, 10000) ** 3 < 2 and Fr(2) / (Fr(12599, 10000) - 1) < Fr(77, 10), float(Fr(12599, 10000) ** 3), dec(Fr(2) / (Fr(12599, 10000) - 1), 6)))
print("   W_400 - W_100 = %.3e, W_400 - W_200 = %.3e, W_400 - W_40 = %.3e" % (float(WK[400] - WK[100]), float(WK[400] - WK[200]), float(WK[400] - WK[40])))
print("   0.190109116 < W_100: %s; W_400 + 7.7*2^(-400/3) < 0.190109117: %s; W < 0.190110 by W_100 + 7.7*2^(-100/3): %s" % (
    WK[100] > Fr(190109116, 10 ** 9), WK[400] + Fr(77, 10) / 2 ** 133 < Fr(190109117, 10 ** 9), WK[100] + Fr(77, 10) / 2 ** 33 < Fr(190110, 10 ** 6)))

# 4. T100 >= sum_{k>100} 2^(1-k/3) * 2 (k-1) sqrt(pi (2k-1)):  first term a_101 and ratio bound
PI_UP = Fr(31415926536, 10 ** 10)
PI_DN = Fr(31415926535, 10 ** 10)
CB_DN = Fr(12599, 10000)          # 2^(1/3) > 1.2599
assert CB_DN ** 3 < 2
# 2^(-1/3) < 1/CB_DN ; 2^(1 - 101/3) = 2^(-32) * 2^(-2/3) < 2^(-32) / CB_DN^2
a101 = Fr(1, 2 ** 32) / CB_DN ** 2 * 200 * sqrt_up(PI_UP * 201)
ratio = (1 / CB_DN) * Fr(101, 100) * sqrt_up(Fr(203, 201))       # a_(k+1)/a_k <= this for k >= 101
T100 = a101 / (1 - ratio)
print("4. T100: a_101 < %.6e, ratio of consecutive terms < %s, so T100 < %.6e; < 4e-6: %s" % (float(a101), dec(ratio, 6), float(T100), T100 < Fr(4, 10 ** 6)))
T100 = Fr(4, 10 ** 6)

# 5. C(r0)
def phi_up(r0, t):
    return r0 * (sqrt_up(Fr(r0 + 1, r0 + 1 - t)) - 1)

def C_up(r0):
    acc = Fr(0)
    for k in range(4, 101):
        c = w.get(k, 0)
        if c:
            acc += Fr(2 * c, 2 ** k) * phi_up(r0, 2 * k - 2)
    return acc + T100

print("5. C(r0) = sum_{k<=100} w_k 2^(1-k) phi(r0; 2k-2) + 4e-6 (upper bounds, 7 places, rounded up):")
Cs = {}
for r0 in (201, 251, 301, 401, 601, 801, 1001, 2001, 3001, 3601, 3801, 4001, 6001, 10001, 20001, 100001):
    c = C_up(r0)
    Cs[r0] = c
    cu = Fr(c.numerator * 10 ** 7 // c.denominator + 1, 10 ** 7)
    print("   r0 = %6d: C(r0) <= %s ; W + C/r0 <= %s" % (r0, dec(cu, 7), dec(WK[400] + Fr(77, 10) / 2 ** 133 + cu / r0 + Fr(1, 10 ** 12), 9)))
print("   limit of C(r0): A_100 + 4e-6 <= %s" % dec(AK[100] + T100 + Fr(1, 10 ** 9), 9))
print("   C(201) <= 0.85: %s; C(201) <= 0.8224: %s" % (Cs[201] <= Fr(85, 100), Cs[201] <= Fr(8224, 10000)))
# ubar(r) = 0.190110 + 0.85/r against W + C(201)/r : W < 0.190110 and C(201) < 0.85

# 6. the lower bound  U(r)/M(r) >= W_100 + A_100/(r+2)  (odd r >= 201)
print("6. lower bound W_100 + A_100/(r+2): W_100 = %s, A_100 = %s" % (dec(WK[100], 12), dec(AK[100], 9)))

# 7. what the same method gives from a smaller r0: K = (r0+1)/2 - 1 (so that 2K-2 < r0+1 with x = t/(r0+1) < 1),
#    terms k > K by psi(k) with the exact weights up to 400 and the generic bound beyond
def psi_up(k):
    return 2 * (k - 1) * sqrt_up(PI_UP * (2 * k - 1))

def tail400():
    # sum_{k>400} 2^(1-k/3) psi(k) <= a_401 / (1 - ratio400)
    a = Fr(2, 2 ** 133) / CB_DN ** 2 * psi_up(401)           # 2^(1-401/3) = 2 * 2^(-133) * 2^(-2/3)
    rat = (1 / CB_DN) * Fr(401, 400) * sqrt_up(Fr(803, 801))
    return a / (1 - rat)

t400 = tail400()
print("7. the method from a smaller r0 (K = (r0-1)/2; exact weights with psi(k) for K < k <= 400; generic beyond: < %.2e):" % float(t400))
for r0 in (25, 39, 51, 75, 101, 151, 201):
    K = min(100, (r0 - 1) // 2)
    acc = Fr(0)
    for k in range(4, K + 1):
        c = w.get(k, 0)
        if c:
            acc += Fr(2 * c, 2 ** k) * phi_up(r0, 2 * k - 2)
    rest = Fr(0)
    for k in range(K + 1, K2 + 1):
        c = w.get(k, 0)
        if c:
            rest += Fr(2 * c, 2 ** k) * psi_up(k)
    print("   r0 = %3d: K = %3d, near terms <= %.6f, far terms <= %.6f, sum %.6f" % (r0, K, float(acc), float(rest + t400), float(acc + rest + t400)))
print("seconds %.1f" % (time.time() - t0))
