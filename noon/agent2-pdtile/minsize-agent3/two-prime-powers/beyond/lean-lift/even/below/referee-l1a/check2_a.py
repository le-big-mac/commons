# check2_a.py (referee l1a, second look): the clauses added at the revision, each ASSERTED.
# U(r) by my own walk over the primes (as in uex_a.py), weights by my own walk (as in wts_a.py; no product formula).
import sys, time
from fractions import Fraction as Fr
from math import comb, isqrt

RMAX = 10001
KMAX = 402

def primes_upto(n):
    sv = bytearray([1]) * (n + 1); sv[0] = sv[1] = 0
    for i in range(2, isqrt(n) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    return [i for i in range(5, n + 1) if sv[i]]

def walk_need(rmax):
    P = primes_upto(rmax + 2)
    tally = {}
    low = {}
    for qi, q in enumerate(P):
        if q > rmax:
            break
        new = {}
        j = 1
        while q + 2 * (j - 1) * (q - 1) <= rmax:
            sq = (j - 1) * (q - 1)
            key = (sq + q - 1, q + 2 * sq)
            tally[key] = tally.get(key, 0) + 1
            new[sq] = new.get(sq, 0) + 1
            j += 1
        for s0, c in low.items():
            j = 1
            while True:
                sq = (j - 1) * (q - 1)
                s = s0 if s0 > sq else sq
                need = q + 2 * s if s >= 1 else q + 1
                if need > rmax:
                    if sq >= s0:
                        break
                    j += 1
                    continue
                key = (s + q, need)
                tally[key] = tally.get(key, 0) + c
                new[s] = new.get(s, 0) + c
                j += 1
        nq = P[qi + 1] if qi + 1 < len(P) else rmax + 10
        for s, c in new.items():
            low[s] = low.get(s, 0) + c
        low = {s: c for s, c in low.items() if (nq + 2 * s if s >= 1 else nq + 1) <= rmax}
    return tally

def walk_kappa(kmax):
    # (kappa, kappa+) -> number of patterns, for every pattern with kappa <= kmax
    P = primes_upto(kmax + 2)
    tally = {}
    low = {}
    for q in P:
        if q - 1 > kmax:
            break
        new = {}
        j = 1
        while (j - 1) * (q - 1) + q - 1 <= kmax:
            sq = (j - 1) * (q - 1)
            key = (sq + q - 1, sq + q - 1)
            tally[key] = tally.get(key, 0) + 1
            new[sq] = new.get(sq, 0) + 1
            for s0, c in low.items():
                s = max(s0, sq)
                if s + q - 1 <= kmax:
                    key = (s + q - 1, s + q)
                    tally[key] = tally.get(key, 0) + c
                    new[s] = new.get(s, 0) + c
            j += 1
        # lower patterns with s0 > every sq of q that fits: they are taken in the loop above only for the ranks that fit;
        # a lower pattern with s0 and rank 1 of q (sq = 0) is always among them if s0 + q - 1 <= kmax.
        for s, c in new.items():
            low[s] = low.get(s, 0) + c
    return tally

def dec(fr, places):
    neg = fr < 0
    if neg: fr = -fr
    n = fr.numerator * 10 ** places // fr.denominator
    s = str(n).rjust(places + 1, '0')
    return ('-' if neg else '') + s[:-places] + '.' + s[-places:]

def sqrt_up(fr, places=45):
    sc = 10 ** places
    return Fr(isqrt(fr.numerator * sc * sc // fr.denominator) + 1, sc)

def cbrt_up_2pow(k, places=50):
    # a fraction > 2^(-k/3)
    sc = 10 ** places
    n = sc ** 3 // 2 ** k
    lo, hi = 0, 1
    while hi ** 3 <= n: hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 <= n: lo = mid + 1
        else: hi = mid
    return Fr(lo + 1, sc)

def cbrt_dn_2pow(k, places=50):
    sc = 10 ** places
    n = sc ** 3 // 2 ** k
    lo, hi = 0, 1
    while hi ** 3 <= n: hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 <= n: lo = mid + 1
        else: hi = mid
    return Fr(lo - 1, sc)

t0 = time.time()
# ------------------------------------------------------------------ weights
TK = walk_kappa(KMAX)
w = [0] * (KMAX + 2)
bykap = [0] * (KMAX + 1)
for (kap, kp), c in TK.items():
    bykap[kap] += c
    if kp <= KMAX: w[kp] += c
old = {}
for line in open('w_a.txt'):
    k, c = line.split(); old[int(k)] = int(c)
assert all(w[k] == old[k] for k in range(0, 401)), 'weights differ from the first look'
print('weights by this walk equal to w_a.txt (first look) for k = 0..400: asserted')
def WK(K): return sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, K + 1))
def AK(K): return sum(Fr((k - 1) * w[k], 2 ** (k - 1)) for k in range(4, K + 1))
# Statement 5 (c): equality set for t = 0..400
cum = 0; eq = []
for t in range(0, 401):
    cum += bykap[t]
    tau = t // 3
    b = comb(2 * tau, tau) - 1
    assert cum <= b, t
    if cum == b: eq.append(t)
assert eq == [0, 1, 2, 4, 5], eq
print('Statement 5 (c), t = 0..400: no violation; equality exactly at t =', eq, ': asserted')
# 124
c0 = Fr(190110, 10 ** 6)
tgt = Fr(1901091160, 10 ** 10)
def tail_up(K): return Fr(77, 10) * cbrt_up_2pow(K)
def tail_dn(K): return Fr(77, 10) * cbrt_dn_2pow(K)
for K in range(100, 124):
    assert WK(K) + tail_dn(K) > tgt, K
assert WK(124) + tail_up(124) <= tgt
print('W_K + 7.7*2^(-K/3) <= 0.1901091160: false for K = 100..123, true at K = 124: asserted')
W100up = WK(100) + tail_up(100)
assert W100up < Fr(1901091167082, 10 ** 13) and W100up > Fr(1901091167081, 10 ** 13)
print('W_100 + 7.7*2^(-100/3) = %s (cut off); < 0.1901091167082 and <= 0.1901091168: asserted' % dec(W100up, 16))
Wup = WK(400) + Fr(57, 10 ** 41)
assert Wup < Fr(19010911599666602645, 10 ** 20) < c0
print('seconds so far %.1f' % (time.time() - t0))

# ------------------------------------------------------------------ U(r) to RMAX
T = walk_need(RMAX)
byk = {}
for (k, need), c in T.items():
    byk.setdefault(k, []).append((need, c))
del T
for k in byk: byk[k].sort()
ks = sorted(byk)
ptr = {k: 0 for k in ks}; cumk = {k: 0 for k in ks}
M = {i: comb(i, i // 2) for i in range(1, RMAX + 1, 2)}
U = {}
for r in range(5, RMAX + 1, 2):
    u = 0
    for k in ks:
        if k >= r: break
        lst = byk[k]; p = ptr[k]
        while p < len(lst) and lst[p][0] <= r:
            cumk[k] += lst[p][1]; p += 1
        ptr[k] = p
        c = cumk[k]
        if c:
            i = r - 2 * k + 2
            u += (c * M[i] << (k - 1)) if i >= 1 else (c << (r - k))
    U[r] = u
del byk
print('U(r) for the odd r from 5 to %d by my walk; seconds so far %.1f' % (RMAX, time.time() - t0))
assert U[39] == 14857376820 and U[45] == 869751584036
sh = {r: Fr(U[r], M[r]) for r in U}
D = {r: r * (sh[r] - c0) for r in sh}

# ---- (ii')
c201 = D[201]
print('c_201 = %s (cut off)' % dec(c201, 15))
assert Fr(8196, 10 ** 4) < c201 < Fr(8197, 10 ** 4)
assert all(D[r] < c201 for r in range(203, 250, 2))
n1 = len(range(203, 250, 2))
assert all(D[r] < c201 for r in range(251, RMAX + 1, 2))
mx = max(range(203, RMAX + 1, 2), key=lambda r: D[r])
print('(ii\'): D(r) < c_201 at each of the %d odd r from 203 to 249, and at every odd r from 251 to %d: asserted; the largest after 201: %s (cut off) at %d' % (n1, RMAX, dec(D[mx], 9), mx))
assert mx == 203 and dec(D[203], 9) == '0.819356162'
# the proof beyond 249: (i) with r0 = 251, C(251) <= 0.8159810, W < 0.190110
def phi_up(r0, t): return r0 * (sqrt_up(Fr(r0 + 1, r0 + 1 - t)) - 1)
C251 = sum(Fr(w[k], 2 ** (k - 1)) * phi_up(251, 2 * k - 2) for k in range(4, 101)) + Fr(4, 10 ** 6)
assert C251 <= Fr(8159810, 10 ** 7) < c201
print('C(251) <= 0.8159810 < c_201: asserted (so for odd r >= 251: r(U/M - 0.190110) < r(U/M - W) <= C(251) < c_201, given W < 0.190110)')
f97 = [r for r in range(201, RMAX + 1, 2) if D[r] > Fr(8197, 10 ** 4)]
f96 = [r for r in range(201, RMAX + 1, 2) if D[r] > Fr(8196, 10 ** 4)]
assert f97 == [] and f96 == [201]
print('0.190110 + 0.8197/r fails at none of the %d odd r from 201 to %d; 0.190110 + 0.8196/r fails at %s only: asserted' % (len(range(201, RMAX + 1, 2)), RMAX, f96))

# ---- Remark V (a)
lim = Fr(7934, 10 ** 4)
assert D[2395] > lim
assert all(D[r] <= lim for r in range(2397, RMAX + 1, 2))
above = [r for r in range(201, 2397, 2) if D[r] <= lim]
print('Remark V (a): D(2395) > 0.7934; D(r) <= 0.7934 at each of the %d odd r from 2397 to %d: asserted; odd r from 201 to 2395 with D(r) <= 0.7934: %d' % (len(range(2397, RMAX + 1, 2)), RMAX, len(above)))
print('   D(2395) = %s, D(2397) = %s (cut off)' % (dec(D[2395], 9), dec(D[2397], 9)))
# ---- Remark V (b): thresholds of (iii)
gap = c0 - Fr(1901091160, 10 ** 10)
assert gap == Fr(884, 10 ** 9)
def lhs1(r): return Fr(2, 10 ** 5) / r + Fr(659, 100) / (r * r)
def lhs2(r): return Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)
assert lhs1(2741) > gap >= lhs1(2743)
assert lhs2(897541) > gap >= lhs2(897543)
print('Remark V (b): 0.00002/r + 6.59/r^2 <= 0.000000884 fails at 2741 and holds at 2743; 0.79342/r + 6.59/r^2 <= 0.000000884 fails at 897541 and holds at 897543: asserted (each left side falls with r)')
# (iii) with 0.1901091168 on the range
assert all(sh[r] <= Fr(1901091168, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r) for r in range(201, RMAX + 1, 2))
print('(iii) with 0.1901091168 holds at every odd r from 201 to %d: asserted' % RMAX)

# ---- Remark V (c): the window of (vi)
def u400(r):
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1)
    for k in range(2, 401):
        i = h - k + 2
        Rk *= Fr(2 * i, 2 * i - 1)
        if w[k]: tot += Fr(w[k], 2 ** (k - 1)) * Rk
    return tot
def window(r):
    lo = u400(r)
    return lo, lo + Fr(57, 10 ** 41) * sqrt_up(Fr(r + 2))
lo, up = window(897531); assert lo > c0
print('Remark V (c): at 897531 the lower end of the window is above 0.190110 by %.3e: asserted' % float(lo - c0))
for r in (897533, 897535, 897537, 897539, 897541, 897543):
    lo, up = window(r); assert up < c0, r
    print('   at %d the upper end of the window is below 0.190110 by %.3e: asserted' % (r, float(c0 - up)))
# at 801..10001 my exact share lies in the window (three sizes)
for r in (801, 2001, 10001):
    lo, up = window(r); assert lo <= sh[r] <= up

# ---- part 4, item 11: Statement 7 (a), (b) at 103..199 without U(r)
def g(h): return Fr(comb(2 * h, h), 4 ** h)
t100 = tail_up(100)
least = None; maxallow = 0
for r in range(103, 200, 2):
    h = (r + 1) // 2
    S = sum(Fr(w[k], 2 ** (k - 1)) * g(max(1, h - k + 1)) for k in range(4, 101)) / g(h)
    allow = t100 * Fr(1, 2) / g(h)
    if allow > maxallow: maxallow = allow
    ub = S + allow
    assert ub >= sh[r]
    bounds = [('a1', c0 + Fr(12143, 10 ** 4) / r), ('a2', c0 + Fr(8, 10) / r + Fr(104, 10) / (r * r))]
    for r0, cc in ((39, '0.9928'), (51, '0.9246'), (75, '0.8727'), (101, '0.8494'), (151, '0.8292')):
        if r >= r0: bounds.append((cc, c0 + Fr(cc) / r))
    for name, b in bounds:
        assert ub <= b, (r, name)
        if least is None or b - ub < least[0]: least = (b - ub, r, name)
print('item 11: at each of the %d odd r from 103 to 199 the sum over kappa+ <= 100 (no "need <= r") plus 7.7*2^(-100/3)*(1/2)/c_r is at or above U/M and below every bound of Statement 7 (a), (b) that applies: asserted' % len(range(103, 200, 2)))
print('   the largest allowance %.4e; the least room %.4e at r = %d against %s' % (float(maxallow), float(least[0]), least[1], least[2]))

# ---- table (g), column "lower (iv)", cut off
cells = {201: '0.194017539', 401: '0.192077875', 601: '0.191424887', 1001: '0.190900152', 2001: '0.190505226', 3601: '0.190329324', 3801: '0.190317743', 4001: '0.190307319', 10001: '0.190188433'}
for r, tx in cells.items():
    v = Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
    assert dec(v, 9) == tx, (r, dec(v, 9), tx)
    assert sh[r] >= v
print('table (g), "lower (iv)": the nine cells are the values cut off at the ninth place: asserted')

# ---- (B3) equality rule
def Cb(n, k): return comb(n, k) if 0 <= k <= n else 0
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
ne = no = 0; nte = nto = 0
for x in range(1, 32, 2):
    for y in range(1, 32, 2):
        for z in range(1, 32, 2):
            nto += 1
            E = sum(Cb(x, (x + s) // 2) * Cb(y, (y + s) // 2) * Cb(z, (z + s) // 2) for s in range(-31, 32, 2))
            eqq = (E == comb(x, x // 2) * Z(y + z))
            assert eqq == (min(y, z) == 1), (x, y, z)
            no += eqq
for x in range(2, 33, 2):
    for y in range(2, 33, 2):
        for z in range(2, 33, 2):
            nte += 1
            E = sum(Cb(x, (x + s) // 2) * Cb(y, (y + s) // 2) * Cb(z, (z + s) // 2) for s in range(-32, 33, 2) if s != 0)
            eqq = (E == Cb(x, x // 2 + 1) * (Z(y + z) - Z(y) * Z(z)))
            assert eqq == (min(y, z) == 2), (x, y, z)
            ne += eqq
print('(B3): equality in (c) exactly if min(y, z) = 1 on %d ordered triples of odd sizes up to 31 (%d equalities); in the finer form of (b) exactly if min(y, z) = 2 on %d ordered triples of even sizes up to 32 (%d equalities): asserted' % (nto, no, nte, ne))
print('total seconds %.1f' % (time.time() - t0))
