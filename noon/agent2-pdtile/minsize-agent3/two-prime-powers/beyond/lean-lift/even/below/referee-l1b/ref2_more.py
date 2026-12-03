# Second look: three more checks.
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import primes_from5, tally_dp, keys_of, M
P = 10 ** 40
def sqrt_up(x): return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)
def cut(x, places):
    v = (x.numerator * 10 ** places) // x.denominator
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
# (1) referee l1a's weights (its file w_a.txt) against my count
KW = 400
w = [0] * (KW + 3)
for q, s, one, multi in tally_dp(primes_from5(KW + 2), lambda q: KW - q + 1):
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if k <= KW: w[k] += cnt
wa = {}
for l in open('/home/agent3/lean/lift-check/even/below/referee-l1a/w_a.txt'):
    a = l.split()
    if len(a) == 2: wa[int(a[0])] = int(a[1])
d = [k for k in range(0, KW + 1) if wa.get(k) != w[k]]
print(f"(1) referee l1a's w_k (w_a.txt, k = {min(wa)}..{max(wa)}) against my count: different at {d if d else 'none'} of {len(wa)} values")
# (2) the caution (2) of the paragraph before Statement 1: from m to m + 1
c = {r: Fr(M(r), 2 ** r) for r in range(1, 606)}
def R(m, t): return c[m - t] / c[m]
for m in (601, 602, 603):
    up_ = [t for t in range(0, m) if R(m + 1, t) > R(m, t)]
    kind = 'none' if not up_ else ('exactly the odd t' if up_ == list(range(1, m, 2)) else 'other')
    print(f"(2) m = {m}: R(m+1, t) > R(m, t) for {len(up_)} of the {m} values t = 0..{m-1}: {kind}")
allm = all(R(m, t) <= R(601, t) for m in (602, 603, 604) for t in range(0, 601))
print(f"    R(m, t) <= R(601, t) for m = 602, 603, 604 and every t = 0..600: {allm}")
# (3) T as the author's program forms it (2^(1/3) > 1.2599, pi < 3.1415926536)
CR = Fr(12599, 10 ** 4); PI_HI = Fr(31415926536, 10 ** 10)
a101 = Fr(1, 2 ** 32) / CR ** 2 * 200 * sqrt_up(PI_HI * 201)          # 2^(1-101/3) = 2^(-32) 2^(-2/3)
ratio = (1 / CR) * Fr(101, 100) * sqrt_up(Fr(203, 201))
T = a101 / (1 - ratio)
print(f"(3) with 2^(1/3) > 1.2599: a_101 <= {cut(a101 * 10**7, 9)}e-7 (cut off), ratio <= {cut(ratio, 9)} (cut off), a_101/(1 - ratio) = {cut(T * 10**6, 9)}e-6 (cut off)")
print(f"    the text's chain: 7.371756e-7/(1 - 0.805629) = {cut(Fr(7371756, 10**13) / (1 - Fr(805629, 10**6)) * 10**6, 9)}e-6 (cut off) < 3.792628e-6: {Fr(7371756, 10**13) / (1 - Fr(805629, 10**6)) < Fr(3792628, 10**12)}; a_101 < 7.371756e-7: {a101 < Fr(7371756, 10**13)}; ratio (coarse) < 0.805629: {ratio < Fr(805629, 10**6)}")
fr = Fr(7937006, 10 ** 7) * Fr(101, 100) * sqrt_up(Fr(203, 201))
print(f"    with 2^(-1/3) < 0.7937006: ratio <= {cut(fr, 9)} < 0.805629: {fr < Fr(805629, 10**6)}")
# (4) the sizes between 897533 and 897543 by the window of (vi)
def u400(r):
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1)
    for k in range(2, KW + 1):
        j = h - k + 2
        Rk *= Fr(2 * j, 2 * j - 1)
        if w[k]: tot += Fr(w[k], 2 ** (k - 1)) * Rk
    return tot
C0 = Fr(190110, 10 ** 6)
res = []
for r in range(897525, 897546, 2):
    lo = u400(r); hi = lo + Fr(57, 10 ** 41) * sqrt_up(Fr(r + 2))
    res.append((r, 'above' if lo > C0 else ('below' if hi < C0 else 'undecided')))
print("(4) U(r)/M(r) against 0.190110 by the window of (vi):", res)
