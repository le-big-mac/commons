# The clause "no constant below 0.7934 can stand in place of 0.85 for all large r" (part 0, (v)):
# which constants c stand in 0.190110 + c/r, and from where.
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import primes_from5, tally_dp, keys_of, M

P = 10 ** 40
def sqrt_up(x): return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)
C0 = Fr(190110, 10 ** 6)
U = {}
for line in open('u-own-10001.tsv'):
    a = line.split('\t'); U[int(a[0])] = int(a[1])
D = {r: r * (Fr(U[r], M(r)) - C0) for r in U}
c = Fr(7934, 10 ** 4)
below = [r for r in sorted(D) if D[r] < c]
last_not = max(r for r in D if D[r] >= c)
print(f"(a) D(r) = r(U/M - 0.190110) from my exact U: D(r) >= 0.7934 last at r = {last_not} (D = {float(D[last_not]):.6f}); D(r) < 0.7934 at each of the {sum(1 for r in D if r > last_not)} odd r from {last_not + 2} to 10001: {all(D[r] < c for r in D if r > last_not)}")
print(f"    D falls at every step from 23 on: {all(D[r] < D[r - 2] for r in D if r >= 25)}; D(201) = {float(D[201]):.6f}, D(203) = {float(D[203]):.6f}: the least c for all odd r >= 201 in 0.190110 + c/r is D(201) if D falls for ever")
for cc in ('0.8197', '0.8196', '0.82'):
    f = [r for r in D if r >= 201 and D[r] > Fr(cc)]
    print(f"    c = {cc}: U/M <= 0.190110 + c/r fails at {f if f else 'no odd r from 201 to 10001'}")
# (b) by Statement 6 (iii) alone: ubar2(r) <= 0.190110 + c/r  <=>  (0.79342 - c) r + 6.59 <= (0.190110 - 0.1901091160) r^2
def by_iii(c):
    r = 201
    while not (Fr(79342, 10 ** 5) - c) * r + Fr(659, 100) <= (C0 - Fr(1901091160, 10 ** 10)) * r * r:
        r += 2
    return r
for cc in ('0.7934', '0.79', '0.75', '0.5', '0'):
    r1 = by_iii(Fr(cc))
    print(f"(b) by Statement 6 (iii): U/M <= 0.190110 + {cc}/r for every odd r >= {r1} (the least odd r >= 201 at which ubar2(r) <= 0.190110 + {cc}/r; the difference of the two rises from there)")
# (c) where the share itself goes below 0.190110: by the weights (Statement 6 (vi))
KW = 400
w = [0] * (KW + 3)
for q, s, one, multi in tally_dp(primes_from5(KW + 2), lambda q: KW - q + 1):
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if k <= KW: w[k] += cnt
def u400(r):
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1)
    for k in range(2, KW + 1):
        j = h - k + 2
        Rk *= Fr(2 * j, 2 * j - 1)
        if w[k]: tot += Fr(w[k], 2 ** (k - 1)) * Rk
    return tot
def top(r): return u400(r) + Fr(57, 10 ** 41) * sqrt_up(Fr(r + 2))
lo, hi = 400001, 1000001       # odd; u400(lo) > 0.190110, top(hi) < 0.190110
assert u400(lo) > C0 and top(hi) < C0
while hi - lo > 2:
    mid = (lo + hi) // 2
    if mid % 2 == 0: mid += 1
    if mid >= hi: mid = hi - 2
    if top(mid) < C0: hi = mid
    else: lo = mid
print(f"(c) by the weights: U({lo})/M({lo}) >= u_400 > 0.190110: {u400(lo) > C0}; U({hi})/M({hi}) <= u_400 + window < 0.190110: {top(hi) < C0}  (so 0.190110 + 0/r stands at r = {hi}; by (iii) it stands for every odd r >= {by_iii(Fr(0))})")
