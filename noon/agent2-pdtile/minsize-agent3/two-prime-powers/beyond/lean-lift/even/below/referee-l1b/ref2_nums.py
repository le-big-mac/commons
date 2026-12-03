# Second look: every number that the revision added or changed, by my own program (exact integers and fractions).
import json, re, time
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import primes_from5, tally_dp, keys_of, M

t0 = time.time()
P = 10 ** 40
def sqrt_up(x): return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)
def sqrt_dn(x): return Fr(isqrt((x.numerator * P * P) // x.denominator), P)
def cut(x, places):
    v = (x.numerator * 10 ** places) // x.denominator
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
def up(x, places):
    v = -((-x.numerator * 10 ** places) // x.denominator)
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
def sci_up(x, digits):      # x > 0, rounded up to 'digits' significant digits, as m.mmm e
    e = 0
    while x >= 10: x /= 10; e += 1
    while x < 1: x *= 10; e -= 1
    return f"{up(x, digits - 1)}e{e}"
def sci_cut(x, digits):
    e = 0
    while x >= 10: x /= 10; e += 1
    while x < 1: x *= 10; e -= 1
    return f"{cut(x, digits - 1)}e{e}"
C0 = Fr(190110, 10 ** 6)
PI_HI = Fr(31415926536, 10 ** 10); PI_LO = Fr(31415926535, 10 ** 10)

U = {}
for line in open('u-own-10001.tsv'):
    a = line.split('\t'); U[int(a[0])] = int(a[1])
Mr = {r: M(r) for r in U}
D = {r: r * (Fr(U[r], Mr[r]) - C0) for r in U}

# ---- 1. the least constant
c201 = D[201]
print(f"1. c201 = 201 (U(201)/M(201) - 0.190110) = {cut(c201, 15)} (cut off)")
ge = [r for r in D if r >= 203 and D[r] >= c201]
assert not ge
big = max((D[r], r) for r in D if r >= 203)
print(f"   odd r from 203 to 10001 with D(r) >= c201: {ge if ge else 'none'} (asserted); the largest D(r) there: {cut(big[0], 12)} (cut off) at r = {big[1]}")
n24 = [r for r in range(203, 250, 2)]
assert all(D[r] < c201 for r in n24)
print(f"   odd r from 203 to 249: {len(n24)} sizes, D(r) < c201 at each (asserted)")
f97 = [r for r in range(201, 10002, 2) if Fr(U[r], Mr[r]) > C0 + Fr(8197, 10 ** 4) / r]
f96 = [r for r in range(201, 10002, 2) if Fr(U[r], Mr[r]) > C0 + Fr(8196, 10 ** 4) / r]
assert f97 == [] and f96 == [201]
print(f"   0.190110 + 0.8197/r fails at {f97 if f97 else 'none'} of the {len(range(201, 10002, 2))} odd r from 201 to 10001; 0.190110 + 0.8196/r fails at {f96} (asserted)")
print(f"   0.8196 < c201 < 0.8197: {Fr(8196, 10**4) < c201 < Fr(8197, 10**4)}; D falls at every step from 201 to 10001: {all(D[r] < D[r-2] for r in range(203, 10002, 2))}")

# ---- weights: listing (k <= 100) and my count (k <= 1000)
J = json.load(open('list-100.json'))
wl = [0] * 102
for k, c in J['tally'].items():
    kk, need = (int(x) for x in k.split(','))
    if kk <= 100: wl[kk] += c
KB = 1000
w = [0] * (KB + 3); byk = {}
for q, s, one, multi in tally_dp(primes_from5(KB + 2), lambda q: KB - q + 1):
    byk[s + q - 1] = byk.get(s + q - 1, 0) + one + multi
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if k <= KB: w[k] += cnt
assert all(w[k] == wl[k] for k in range(101))
def C_up(r0, K=100): return sum(Fr(wl[k], 2 ** (k - 1)) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 3 - 2 * k)) - 1) for k in range(4, K + 1) if wl[k])
C251 = C_up(251) + Fr(4, 10 ** 6)
assert C251 <= Fr(8159810, 10 ** 7) < c201
print(f"   C(251) = {cut(C251, 10)}… <= 0.8159810 < c201 (asserted)")
# Step 4 for r >= 251 on my numbers: D(r) < 0.8159810 at every odd r from 251 to 10001
assert all(D[r] < Fr(8159810, 10 ** 7) for r in range(251, 10002, 2))
print(f"   D(r) < 0.8159810 at every odd r from 251 to 10001 (asserted; the proof's inequality on my U)")

# ---- 2. the weights of (iii)
CB = (Fr(1), (Fr(7937005, 10 ** 7), Fr(7937006, 10 ** 7)), (Fr(6299605, 10 ** 7), Fr(6299606, 10 ** 7)))
assert CB[1][0] ** 3 < Fr(1, 2) < CB[1][1] ** 3 and CB[2][0] ** 3 < Fr(1, 4) < CB[2][1] ** 3
def tail_lo(K):
    c = Fr(1) if K % 3 == 0 else CB[K % 3][0]
    return Fr(77, 10) * c / 2 ** (K // 3)
def tail_hi(K):
    c = Fr(1) if K % 3 == 0 else CB[K % 3][1]
    return Fr(77, 10) * c / 2 ** (K // 3)
def WK(K): return sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, K + 1))
lim = Fr(1901091160, 10 ** 10)
no = [K for K in range(100, 124) if WK(K) + tail_lo(K) > lim]
yes = [K for K in range(100, 401) if WK(K) + tail_hi(K) <= lim]
assert no == list(range(100, 124)) and yes[0] == 124 and yes == list(range(124, 401))
print(f"2. W_K + 7.7*2^(-K/3) <= 0.1901091160: fails for each K from 100 to 123 (lower side of the cube root), holds for each K from 124 to 400 (upper side) (asserted)")
print(f"   W_124 + tail <= {up(WK(124) + tail_hi(124), 13)} (rounded up); W_123 + 7.7*2^(-41) = {cut(WK(123) + tail_lo(123), 13)} (cut off; exact tail)")
print(f"   W_100 + 7.7*2^(-100/3): between {cut(WK(100) + tail_lo(100), 16)} and {up(WK(100) + tail_hi(100), 16)}; <= 0.1901091167082: {WK(100) + tail_hi(100) <= Fr(1901091167082, 10**13)}; so W <= 0.1901091168 from k <= 100")
f3 = [r for r in range(201, 10002, 2) if Fr(U[r], Mr[r]) > Fr(1901091168, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)]
assert not f3
print(f"   (iii) with 0.1901091168 fails at none of the odd r from 201 to 10001 (asserted)")

# ---- 3. the sum beyond 400, the author's way (2^(1/3) > 1.2599, pi < 3.1415926536) and mine
CR = Fr(12599, 10 ** 4); assert CR ** 3 < 2
def a_coarse(k):     # 2^(1 - k/3) psi(k), with 2^(-1/3) < 1/1.2599
    e = 3 - k        # 2^(e/3)
    q, rem = divmod(e, 3)   # e = 3q + rem, rem in 0,1,2 ; 2^(e/3) = 2^q * 2^(rem/3) = 2^(q+1) * 2^(-(3-rem)/3) for rem > 0
    if rem == 0: p2 = Fr(2) ** q
    else: p2 = Fr(2) ** (q + 1) / CR ** (3 - rem)
    return p2 * 2 * (k - 1) * sqrt_up(PI_HI * (2 * k - 1))
def a_fine(k):
    c = [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][k % 3]
    return 2 * c / 2 ** (k // 3) * 2 * (k - 1) * sqrt_up(PI_HI * (2 * k - 1))
for K in (100, 400):
    rc = (1 / CR) * Fr(K + 1, K) * sqrt_up(Fr(2 * K + 3, 2 * K + 1))
    rf = Fr(7937006, 10 ** 7) * Fr(K + 1, K) * sqrt_up(Fr(2 * K + 3, 2 * K + 1))
    coarse = a_coarse(K + 1) / (1 - rc); fine = a_fine(K + 1) / (1 - rf)
    summ = sum(a_fine(k) for k in range(K + 1, K + 1500)) + a_fine(K + 1500) / (1 - rf)
    print(f"3. beyond {K}: a_(K+1)/(1 - ratio) with 2^(1/3) > 1.2599: {sci_up(coarse, 7)} (rounded up; a <= {sci_up(a_coarse(K+1), 7)}, ratio <= {up(rc, 7)}); with my finer cube root: {sci_up(fine, 7)}; by summation <= {sci_up(summ, 7)}")
assert a_coarse(401) / (1 - (1 / CR) * Fr(401, 400) * sqrt_up(Fr(803, 801))) < Fr(229, 10 ** 37)

# ---- 4. the two listing constants, the author's way
for T in (60, 72):
    main = C_up(201, T)
    rc = (1 / CR) * Fr(T + 1, T) * sqrt_up(Fr(2 * T + 3, 2 * T + 1))
    tl = a_coarse(T + 1) / (1 - rc)
    WT = sum(Fr(wl[k], 2 ** (k - 1)) for k in range(4, T + 1)) + Fr(77, 10) / 2 ** (T // 3)
    print(f"4. listing to {T}: main {cut(main, 9)}… + tail {cut(tl, 9)}… = {cut(main + tl, 9)}… -> rounded up {up(main + tl, 6)}; W_{T} + 7.7*2^(-{T//3}) = {cut(WT, 13)}… -> rounded up {up(WT, 9)}")

# ---- 6. B
def lam_up(x): return (sqrt_up(1 / (1 - x)) - 1) / x
def lam_dn(x): return (sqrt_dn(1 / (1 - x)) - 1) / x
Bup = Fr(0); Bdn = Fr(0)
for k in range(4, 101):
    if wl[k]:
        t = 2 * k - 2; xt = Fr(t, 202)
        Bup += Fr(wl[k], 2 ** (k - 1)) * (lam_up(xt) - Fr(1, 2)) / xt * t * t
        Bdn += Fr(wl[k], 2 ** (k - 1)) * (lam_dn(xt) - Fr(1, 2)) / xt * t * t
print(f"6. B between {cut(Bdn, 14)} and {up(Bup, 14)}; rounded up at the eighth place {up(Bup, 8)}, at the sixth {up(Bup, 6)}")

# ---- 7. Statement 7 (d)
f1 = [r for r in range(5, 24, 2) if Fr(U[r], Mr[r]) > C0 + Fr(12143, 10 ** 4) / r]
f2 = [r for r in range(5, 24, 2) if Fr(U[r], Mr[r]) > C0 + Fr(80, 100) / r + Fr(104, 10) / (r * r)]
assert f1 == [13, 15, 17, 19, 21, 23] and f2 == [21, 23]
print(f"7. odd r from 5 to 23: first bound of 7 (a) fails at {f1}, second at {f2} (asserted)")

# ---- 8. equality in Statement 5 (c)
cum = 0; eq = []; viol = []
for t in range(0, KB + 1):
    cum += byk.get(t, 0)
    b = comb(2 * (t // 3), t // 3) - 1
    if cum == b: eq.append(t)
    if cum > b: viol.append(t)
assert eq == [0, 1, 2, 4, 5] and not viol
print(f"8. #(kappa <= t) = C(2 tau, tau) - 1 exactly at t = {eq} among t = 0..{KB}; above it at none (asserted)")

# ---- 9. equality in (B3)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def E(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(x, y, z), min(x, y, z) + 1) if (x + s) % 2 == 0 and s != 0)
no = ne = 0; bad = 0
for x in range(1, 40, 2):
    for y in range(1, 40, 2):
        for z in range(1, 40, 2):
            e = (E(x, y, z) == M(x) * Z(y + z)); no += e
            if e != (min(y, z) == 1): bad += 1
for x in range(2, 41, 2):
    for y in range(2, 41, 2):
        for z in range(2, 41, 2):
            e = (E(x, y, z) == comb(x, x // 2 + 1) * (Z(y + z) - Z(y) * Z(z))); ne += e
            if e != (min(y, z) == 2): bad += 1
assert bad == 0 and no == 780 and ne == 780
print(f"9. (B3): equality in (c) in {no} of 8000 ordered odd triples, exactly those with min(y, z) = 1; in the finer form of (b) in {ne} of 8000 ordered even triples, exactly those with min(y, z) = 2 (asserted)")

# ---- 10. Remark V
c = Fr(7934, 10 ** 4)
ok = [r for r in range(2397, 10002, 2) if D[r] <= c]
assert len(ok) == len(range(2397, 10002, 2)) and D[2395] > c
print(f"10. D(r) <= 0.7934 at each of the {len(ok)} odd r from 2397 to 10001, and D(2395) = {cut(D[2395], 9)} > 0.7934 (asserted)")
def by_iii(cc, start=201):
    r = start
    while not (Fr(79342, 10 ** 5) - cc) * r + Fr(659, 100) <= (C0 - Fr(1901091160, 10 ** 10)) * r * r: r += 2
    return r
assert C0 - Fr(1901091160, 10 ** 10) == Fr(884, 10 ** 9) and Fr(79342, 10 ** 5) - c == Fr(2, 10 ** 5)
r1 = by_iii(c); r2 = by_iii(Fr(0))
assert r1 == 2743 and r2 == 897543
# 'each left side falls': the inequality fails at the size before and holds at the size found
print(f"    least odd r >= 201 with ubar2(r) <= 0.190110 + 0.7934/r: {r1}; with ubar2(r) <= 0.190110: {r2} (asserted; 0.79342 - 0.7934 = 0.00002 and 0.190110 - 0.1901091160 = 0.000000884 exactly)")
def u400(r):
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1)
    for k in range(2, 401):
        j = h - k + 2
        Rk *= Fr(2 * j, 2 * j - 1)
        if w[k]: tot += Fr(w[k], 2 ** (k - 1)) * Rk
    return tot
top = u400(897533) + Fr(57, 10 ** 41) * sqrt_up(Fr(897535))
assert top < C0 < u400(897531)
print(f"    by the window of (vi): U(897533)/M <= {cut(top, 15)}… < 0.190110 < {cut(u400(897531), 15)}… <= U(897531)/M (asserted)")

# ---- 11. Statement 7 at 103..199 a second way (the author's: all patterns with kappa+ <= 100, no 'need <= r')
def cst(i): return Fr(M(i), 2 ** i) if i >= 1 else Fr(1, 2)
worst = None; fails = []; maxal_c = Fr(0); maxal_f = Fr(0)
t100c = Fr(77, 10) / CR / 2 ** 33; t100f = tail_hi(100)
for r in range(103, 200, 2):
    cr = cst(r)
    s = sum(Fr(wl[k], 2 ** (k - 1)) * cst(r - 2 * k + 2) for k in range(4, 101) if wl[k]) / cr
    al = t100c / (2 * cr)
    maxal_c = max(maxal_c, al); maxal_f = max(maxal_f, t100f / (2 * cr))
    upper = s + al
    assert Fr(U[r], Mr[r]) <= upper      # (my first form of this line asserted U/M <= s, which is not so: the patterns with kappa+ > 100 are in U)
    bounds = [("1.2143", C0 + Fr(12143, 10 ** 4) / r), ("0.80, 10.4", C0 + Fr(8, 10) / r + Fr(104, 10) / (r * r))]
    for r0, cc in ((39, 9928), (51, 9246), (75, 8727), (101, 8494), (151, 8292)):
        if r >= r0: bounds.append((f"0.{cc}", C0 + Fr(cc, 10 ** 4) / r))
    for name, b in bounds:
        room = b - upper
        if room < 0: fails.append((r, name))
        if worst is None or room < worst[0]: worst = (room, r, name)
assert not fails
print(f"11. odd r from 103 to 199, sum over kappa+ <= 100 without 'need <= r' plus the allowance: below every bound of 7 (a), (b) that applies: fails none (asserted); least room {sci_cut(worst[0], 5)} at r = {worst[1]} against {worst[2]}")
print(f"    largest allowance 7.7*2^(-100/3)*(1/2)/c_r: with 2^(-1/3) < 1/1.2599: {sci_up(maxal_c, 5)} (rounded up); with my finer cube root: {sci_up(maxal_f, 5)}")
print(f"all {time.time()-t0:.1f} s")
