# (1) U(r) in exact integers at single sizes (a stream over the pairs (q, s); nothing kept but w_k and one sum for each size).
# (2) the far sizes by the weights (Statement 6 (vi)), exact fractions.
# (3) the lower bound (iv) in its general form; the tail sums beyond 400.
import sys, time
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import primes_from5, tally_dp, keys_of, M

t0 = time.time()
P = 10 ** 40
def sqrt_up(x): return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)
def sqrt_dn(x): return Fr(isqrt((x.numerator * P * P) // x.denominator), P)
def dec(x, places):
    v = (x.numerator * 10 ** places) // x.denominator
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
PI_LO = Fr(31415926535, 10 ** 10); PI_HI = Fr(31415926536, 10 ** 10)
C0 = Fr(190110, 10 ** 6)

targets = [int(x) for x in sys.argv[1:]] or [2001, 4001]
open('ufar-own.tsv', 'w').close()
R = max(targets)
hs = {r: (r + 1) // 2 for r in targets}
X = {r: 0 for r in targets}
w = [0] * (R + 2)
npairs = 0
ps = primes_from5(R)
for q, s, one, multi in tally_dp(ps, lambda q: (R - q) // 2):
    npairs += 1
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if need > R:
                continue
            w[k] += cnt
            for r in targets:
                if need <= r and k >= hs[r] + 1:
                    X[r] += cnt << (r - k)
print(f"(1) stream over {npairs} pairs (q, s) with q + 2s <= {R}: {time.time()-t0:.1f} s")
Uown = {}
try:
    for line in open('u-own-10001.tsv'):
        a = line.split('\t'); Uown[int(a[0])] = int(a[1])
except FileNotFoundError:
    pass
Ufar = {}
for r in targets:
    h = hs[r]
    A = 0
    for k in range(4, h + 1):
        if w[k]:
            A += (w[k] << (k - 1)) * comb(2 * (h - k) + 1, h - k)
    U = A + X[r]; Mr = M(r)
    Ufar[r] = U
    with open('ufar-own.tsv', 'a') as fh:
        fh.write(f"{r}\t{U:x}\n")
    sh = Fr(U, Mr)
    note = ''
    if r in Uown:
        note = f"; equal to my run over all sizes: {Uown[r] == U}"
    b1 = sh <= C0 + Fr(85, 100) / r
    b2 = sh <= C0 + Fr(822, 1000) / r
    b3 = sh <= Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)
    b4 = sh >= Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
    print(f"    r = {r}: U/M = {dec(sh, 12)} (cut off), U mod 10^12 = {U % 10**12:012d}{note}; ubar {b1}, 0.822 {b2}, ubar2 {b3}, lower (iv) {b4}; r(U/M - 0.190110) = {float(r * (sh - C0)):.6f}; rooms {float(C0 + Fr(85,100)/r - sh):.3e}, {float(C0 + Fr(822,1000)/r - sh):.3e}, {float(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r) - sh):.3e}, {float(sh - Fr(1901091159, 10 ** 10) - Fr(79341, 10 ** 5) / (r + 2)):.3e}")
t1 = time.time()
print(f"    {t1-t0:.1f} s")

# ---------- (2) by the weights
KW = 400
assert R >= 2 * KW + 1
W400 = sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, KW + 1))
A400 = sum(Fr((k - 1) * w[k], 2 ** (k - 1)) for k in range(4, KW + 1))
A100 = sum(Fr((k - 1) * w[k], 2 ** (k - 1)) for k in range(4, 101))
W100 = sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, 101))


def u400(r):
    # R(r, 2k-2) = g(h-k+1)/g(h) = product of 2j/(2j-1), j = h-k+2..h   (g(j)/g(j-1) = (2j-1)/(2j))
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1); k = 1
    for kk in range(2, KW + 1):
        j = h - kk + 2
        Rk *= Fr(2 * j, 2 * j - 1)
        if w[kk]:
            tot += Fr(w[kk], 2 ** (kk - 1)) * Rk
    return tot


def C_up(r0): return sum(Fr(w[k], 2 ** (k - 1)) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 3 - 2 * k)) - 1) for k in range(4, 101) if w[k]) + Fr(4, 10 ** 6)


print("(2) u_400(r) and the window of Statement 6 (vi); upper end against the bounds, u_400 against the lower bound (iv):")
for r in (801, 2001, 10001, 20001, 50001, 100001, 1000001, 10000001, 1000000001):
    u = u400(r)
    win = Fr(57, 10 ** 41) * sqrt_up(Fr(r + 2))
    top = u + win
    inw = ''
    ex = Uown.get(r) or Ufar.get(r)
    if ex:
        sh = Fr(ex, M(r))
        inw = f"; exact U/M in the window: {u <= sh <= top}"
    b0 = top <= W400 + C_up(r) / r
    b1 = top <= C0 + Fr(85, 100) / r
    b2 = top <= C0 + Fr(822, 1000) / r
    b3 = top <= Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)
    b4 = u >= Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
    print(f"    r = {r}: u_400 = {dec(u, 30)}; r(u_400 - W_400) = {dec(r * (u - W400), 9)}{inw}; W_400 + C(r)/r {b0}, ubar {b1}, 0.822 {b2}, ubar2 {b3}, lower (iv) {b4}")

# ---------- (3) the lower bound (iv), general form: U/M >= W_K + A_K/(r+2), K >= 4, odd r >= 2K - 1
if Uown:
    n = 0; v = 0; least = None
    WK = Fr(0); AK = Fr(0)
    for K in range(1, 1001):
        WK += Fr(w[K], 2 ** (K - 1)); AK += Fr((K - 1) * w[K], 2 ** (K - 1))
        if K < 4: continue
        for r in (2 * K - 1, 2 * K + 1, 2 * K + 51, 4 * K + 1, 9999):
            if r in Uown and r >= 2 * K - 1:
                n += 1
                room = Fr(Uown[r], M(r)) - WK - AK / (r + 2)
                if room < 0: v += 1
                if least is None or room < least[0]: least = (room, K, r)
    print(f"(3) U/M >= W_K + A_K/(r+2) for K = 4..1000 at r = 2K-1, 2K+1, 2K+51, 4K+1, 9999: {n} cases, exceptions {v}; least room {float(least[0]):.3e} at K = {least[1]}, r = {least[2]}")
    # one below the range: r = 2K - 3
    v = [K for K in range(4, 1001) if (2 * K - 3) in Uown and Fr(Uown[2 * K - 3], M(2 * K - 3)) < sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, K + 1)) + sum(Fr((k - 1) * w[k], 2 ** (k - 1)) for k in range(4, K + 1)) / (2 * K - 1)][:10] if False else None

# the tail sums: sum over k > K of 2^(1-k/3) psi(k)
def pow2_third_up(k):
    c = [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][k % 3]
    return 2 * c / 2 ** (k // 3)
def psi_up(k): return 2 * (k - 1) * sqrt_up(PI_HI * (2 * k - 1))
for K in (100, 400):
    a1 = pow2_third_up(K + 1) * psi_up(K + 1)
    ratio = Fr(7937006, 10 ** 7) * Fr(K + 1, K) * sqrt_up(Fr(2 * K + 3, 2 * K + 1))
    crude = a1 / (1 - ratio)
    fine = sum(pow2_third_up(k) * psi_up(k) for k in range(K + 1, K + 1500))
    fine += pow2_third_up(K + 1500) * psi_up(K + 1500) / (1 - ratio)
    print(f"    tail beyond {K}: a_(K+1) <= {float(a1):.6e}, ratio <= {float(ratio):.6f}, a_(K+1)/(1 - ratio) <= {float(crude):.6e}; by summation <= {float(fine):.6e}")
print(f"    A_400 = {dec(A400, 20)}; A_100 = {dec(A100, 20)}; W_100 = {dec(W100, 26)}; W_400 = {dec(W400, 26)}")
print(f"all {time.time()-t0:.1f} s")
