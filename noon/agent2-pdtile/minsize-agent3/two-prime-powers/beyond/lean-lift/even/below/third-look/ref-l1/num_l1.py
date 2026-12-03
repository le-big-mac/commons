# Numbers of the changed sentences of L1, formed again (integers and fractions only; own count of the patterns).
import sys, time
from fractions import Fraction as F
from math import comb, isqrt
t0 = time.time()

def M(r): return comb(r, r // 2)
def c(r): return F(M(r), 2 ** r)          # r >= 1
def R(m, t): return c(m - t) / c(m)        # 0 <= t <= m-1

# ---------- 1. Step 3 ----------
print('1. Step 3')
P = 10 ** 40
def sqrt_up(fr):   # upper bound of sqrt of a positive fraction, 40 places
    return F(isqrt(fr.numerator * P * P // fr.denominator) + 1, P)
def sqrt_dn(fr):
    return F(isqrt(fr.numerator * P * P // fr.denominator), P)
assert F(12599, 10000) ** 3 < 2
pi_up = F(31415926536, 10 ** 10)
def cut(x, n): return str(int(x * 10 ** n))
def up(x, n):
    v = x * 10 ** n
    return str(int(v) + (0 if v == int(v) else 1))
rho_up = F(10000, 12599) * F(101, 100) * sqrt_up(F(203, 201)); rho_dn = F(10000, 12599) * F(101, 100) * sqrt_dn(F(203, 201))
print('   rho = (1/1.2599)(101/100)sqrt(203/201): cut 12 places', cut(rho_dn, 12), cut(rho_up, 12), '; < 0.805630:', rho_up < F(805630, 10 ** 6), '; < 0.805629:', rho_up < F(805629, 10 ** 6))
abar_up = F(1, 2 ** 32) * F(10000, 12599) ** 2 * 200 * sqrt_up(201 * pi_up); abar_dn = F(1, 2 ** 32) * F(10000, 12599) ** 2 * 200 * sqrt_dn(201 * pi_up)
print('   abar*1e7: cut', cut(abar_dn * 10 ** 7, 12), cut(abar_up * 10 ** 7, 12), '; < 7.371756e-7:', abar_up < F(7371756, 10 ** 13))
q_up = abar_up / (1 - rho_up); q_dn = abar_dn / (1 - rho_dn)
print('   abar/(1-rho)*1e6: cut', cut(q_dn * 10 ** 6, 12), cut(q_up * 10 ** 6, 12), '; < 3.792629e-6:', q_up < F(3792629, 10 ** 12), '; < 3.792628e-6:', q_up < F(3792628, 10 ** 12), '; < 4e-6:', q_up < F(4, 10 ** 6))
x = F(7371756, 10 ** 13) / (1 - F(805630, 10 ** 6))
print('   7.371756e-7/(1-0.805630) *1e6 =', cut(x * 10 ** 6, 9), '; < 3.79265e-6:', x < F(379265, 10 ** 11))
assert F(7937006, 10 ** 7) ** 3 > F(1, 2)
y = F(7937006, 10 ** 7) * F(101, 100) * sqrt_up(F(203, 201))
print('   with 2^(-1/3) < 0.7937006 (cube above 1/2: True): ratio bound cut', cut(y, 9), '; < 0.805616:', y < F(805616, 10 ** 6))
# the ratio a_(k+1)/a_k falls with k from 101 on?  (k/(k-1))^2 (2k+1)/(2k-1) at k and k+1, k = 101..3000
ok = all(F(k, k - 1) ** 2 * F(2 * k + 1, 2 * k - 1) >= F(k + 1, k) ** 2 * F(2 * k + 3, 2 * k + 1) for k in range(101, 3001))
print('   squared ratio without 2^(-2/3) does not rise from k to k+1, k = 101..3000:', ok)
# hand line: 2.3284e-10*0.63 < 1.467e-10 ; *200*25.13 < 7.38e-7 ; /0.194 < 3.81e-6
print('   by hand: 2.3284*0.63 =', 2.3284 * 0.63, '<1.467;  1.467e-10*200*25.13 =', F(1467, 10 ** 13) * 200 * F(2513, 100) < F(738, 10 ** 9), ' 7.38e-7/0.194 < 3.81e-6:', F(738, 10 ** 9) / F(194, 1000) < F(381, 10 ** 8), '; 1-0.805630 >= 0.194:', 1 - F(805630, 10 ** 6) >= F(194, 1000))

# ---------- 2. one step, caution (2) ----------
print('2. Statement 1 (d), (e) in use (caution (2))')
cc = {}
def cF(r):
    if r not in cc: cc[r] = c(r)
    return cc[r]
def RR(m, t): return cF(m - t) / cF(m)
for m in (601, 602, 603):
    bad = [t for t in range(0, m) if RR(m + 1, t) > RR(m, t)]
    print('   m = %d: R(m+1,t) > R(m,t) for %d of the %d t; all of them odd: %s; every odd t among them: %s' % (m, len(bad), m, all(t % 2 for t in bad), len(bad) == len([t for t in range(m) if t % 2]) if bad else '-'))
exc = 0; tot = 0
for m in (601, 602, 603):
    for n in range(m + 1, 605):
        for t in range(0, m):
            if m % 2 == 1 or n % 2 == 0 or t % 2 == 0:
                tot += 1
                if RR(n, t) > RR(m, t): exc += 1
print('   m in 601..603, m < n <= 604, (m odd or n even or t even): cases %d, exceptions %d' % (tot, exc))
# the rule on a range: m <= 120, n <= m+14
e1 = e2 = e3 = 0; n1 = n2 = n3 = 0; holds = fails = 0; f_next = 0; n_next = 0
for m in range(1, 121):
    for t in range(0, m):
        a = RR(m, t)
        for n in range(m + 1, m + 15):
            b = RR(n, t)
            if m % 2 == 1:
                n1 += 1; e1 += b > a
            elif n % 2 == 0:
                n2 += 1; e2 += b > a
            elif t % 2 == 0:
                n3 += 1; e3 += b > a
            else:   # m even, t odd, n odd
                if n == m + 1:
                    n_next += 1; f_next += b > a
                else:
                    if b > a: fails += 1
                    else: holds += 1
print('   m <= 120, m < n <= m+14: odd m: %d cases, %d exceptions; even m, even n: %d, %d; even m, odd n, even t: %d, %d' % (n1, e1, n2, e2, n3, e3))
print('   even m, odd t: at n = m+1 the bound fails in %d of %d; at the odd n >= m+3 it fails in %d and holds in %d' % (f_next, n_next, fails, holds))
h605 = [t for t in range(1, 602, 2) if RR(605, t) <= RR(602, t)]
print('   m = 602, n = 605, odd t: R(605,t) <= R(602,t) for %d of 301 odd t (the least such t: %s); fails for %d' % (len(h605), h605[0] if h605 else None, 301 - len(h605)))
print('   m = 602, every odd n from 603 to 641, t = 1: fails at all:', all(RR(n, 1) > RR(602, 1) for n in range(603, 642, 2)))

# ---------- 3. the patterns prime to 3: tally (kappa+, need) by the count formula, and by a plain listing for small kappa ----------
KMAX = 800
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]
PR = [p for p in primes_upto(KMAX + 2) if p >= 5]
tally = {}
def add(k, nd, v):
    if v: tally[(k, nd)] = tally.get((k, nd), 0) + v
for qi, q in enumerate(PR):
    smaller = PR[:qi]
    def Fq(s):
        if s < 0: return 0
        v = 1 + s // (q - 1)
        for p in smaller: v *= 2 + s // (p - 1)
        return v
    prev = 0
    s = 0
    while s + q - 1 <= KMAX:
        cur = Fq(s); d = cur - prev; prev = cur
        one = 1 if s % (q - 1) == 0 else 0
        if one: add(s + q - 1, q + 2 * s, 1)
        add(s + q, (q + 2 * s) if s > 0 else q + 1, d - one)
        s += 1
w = {}
for (k, nd), v in tally.items():
    if k <= KMAX: w[k] = w.get(k, 0) + v
print('3. weights: w_4..w_24 =', [w.get(k, 0) for k in range(4, 25)])
print('   as the text has them:', [w.get(k, 0) for k in range(4, 25)] == [1, 0, 1, 1, 1, 0, 1, 4, 3, 9, 0, 4, 2, 22, 2, 46, 2, 25, 1, 122, 3])
# plain listing, kappa <= 40
def listing(KL):
    tl = {}
    pl = [p for p in primes_upto(KL + 2) if p >= 5]
    def rec(i, chosen):
        # chosen: list of (p, j)
        if chosen:
            q = max(p for p, j in chosen); s = max((j - 1) * (p - 1) for p, j in chosen)
            kap = s + q - 1
            if kap <= KL:
                kp = kap if len(chosen) == 1 else kap + 1
                nd = q + 2 * s if not (len(chosen) >= 2 and s == 0) else q + 1
                tl[(kp, nd)] = tl.get((kp, nd), 0) + 1
        for i2 in range(i, len(pl)):
            p = pl[i2]
            if p - 1 > KL: break
            j = 1
            while j * (p - 1) <= KL:      # j_p (p-1) <= kappa is necessary
                rec(i2 + 1, chosen + [(p, j)])
                j += 1
    rec(0, [])
    return tl
KL = 40
tl = listing(KL)
# compare on keys whose kappa <= KL: kappa+ <= KL for one prime (even k), kappa+ <= KL+1 for more (odd k)
mine = {key: v for key, v in tally.items() if (key[0] % 2 == 0 and key[0] <= KL) or (key[0] % 2 == 1 and key[0] <= KL + 1)}
print('   plain listing kappa <= %d: %d patterns, %d keys; equal to the formula tally: %s' % (KL, sum(tl.values()), len(tl), tl == mine))
W400 = sum(F(w.get(k, 0), 2 ** (k - 1)) for k in range(4, 401))
print('   W_400 cut 24 places: 0.' + cut(W400, 24).rjust(24, '0'))

# ---------- 4. exact U(r), odd r <= 799 ----------
def U(r):
    tot = 0
    for (k, nd), v in tally.items():
        if nd <= r:
            i = r - 2 * k + 2
            tot += v * (2 ** (k - 1) * M(i) if i >= 1 else 2 ** (r - k))
    return tot
print('4. exact U(r) (all patterns with need <= r are in the tally for r <= %d)' % KMAX)
print('   U(41), U(43), U(45) =', U(41), U(43), U(45), '; as the text:', (U(41), U(43), U(45)) == (57576759682, 223575731366, 869751584036))
Uv = {r: U(r) for r in range(5, 800, 2)}
Mv = {r: M(r) for r in range(5, 800, 2)}
above = [r for r in range(5, 200, 2) if Uv[r] * 10 ** 6 > 190110 * Mv[r]]
print('   U(r)/M(r) > 0.190110 at %d of the %d odd r from 5 to 199' % (len(above), len(range(5, 200, 2))))
c201 = 201 * (F(Uv[201], Mv[201]) - F(190110, 10 ** 6))
print('   c201 cut 12 places: 0.' + cut(c201, 12))
# the bound of Remark V (d) below 801, exactly
def dbound(r): return F(Uv[r], Mv[r]) <= F(190110, 10 ** 6) + F(7934, 10000) / r
hold_small = [r for r in range(5, 800, 2) if dbound(r)]
print('   0.190110 + 0.7934/r holds among the odd r from 5 to 799 at:', hold_small)
prod = {r: r * (F(Uv[r], Mv[r]) - F(190110, 10 ** 6)) for r in range(5, 800, 2)}
rise = [r for r in range(7, 800, 2) if prod[r] > prod[r - 2]]
print('   r(U/M - 0.190110) larger than at r-2, odd r from 7 to 799, at:', rise)

# ---------- 5. the window of Statement 6 (vi): u_400(r) <= U/M <= u_400(r) + 5.7e-40 sqrt(r+2), r >= 801 ----------
SH = 260
ONE = 1 << SH
wk = [(k, w[k]) for k in range(4, 401) if w.get(k, 0)]
def window(r):
    """integers lo, hi with lo/2^(SH+400) <= u_400(r) <= hi/2^(SH+400)"""
    h = (r + 1) // 2
    lo = hi = ONE     # R(r, 2k-2) for k = 1
    slo = shi = 0
    j = h
    for k in range(2, 401):
        # R_k = R_(k-1) * 2j/(2j-1), j = h-k+2
        lo = (lo * 2 * j) // (2 * j - 1)
        hi = -((-hi * 2 * j) // (2 * j - 1))
        j -= 1
        v = w.get(k, 0)
        if v:
            slo += v * lo << (401 - k)
            shi += v * hi << (401 - k)
    return slo, shi
SC = 1 << (SH + 400)
def tail_up(r):   # 5.7e-40 * sqrt(r+2), upper bound as a fraction
    return F(57, 10 ** 41) * F(isqrt((r + 2) * 10 ** 20) + 1, 10 ** 10)
T19 = F(190110, 10 ** 6)
# test of the window against the exact U at 801? (not in the tally) -- test at 799 is outside (vi); compare with exact fractions at one size instead
def u400_exact(r):
    h = (r + 1) // 2
    tot = F(0); Rk = F(1); j = h
    for k in range(2, 401):
        Rk *= F(2 * j, 2 * j - 1); j -= 1
        if w.get(k, 0): tot += F(w[k], 2 ** (k - 1)) * Rk
    return tot
lo, hi = window(897531); ex = u400_exact(897531)
print('5. window: fixed-point bounds enclose the exact fraction at 897531:', F(lo, SC) <= ex <= F(hi, SC), '; width', float(F(hi - lo, SC)))
print('   u_400(897531) - 0.190110 = %.6e (exact fraction, to float); *1e12 cut 3 places: %s' % (float(ex - T19), cut((ex - T19) * 10 ** 12, 3)))
ex33 = u400_exact(897533) + tail_up(897533)
print('   0.190110 - upper end at 897533, *1e12 cut 3 places:', cut((T19 - ex33) * 10 ** 12, 3))
# (c), (e)
res = []
for r in range(897533, 897545, 2):
    lo, hi = window(r); res.append((r, F(hi, SC) + tail_up(r) < T19))
print('   (e) upper end of the window below 0.190110:', res)
# (f): the lower bound (iv)
def iv(r): return F(1901091159, 10 ** 10) + F(79341, 10 ** 5) / (r + 2)
print('   (f) (iv) above 0.190110 at 897419: %s; at 897421: %s; 0.190110 - 0.1901091159 = %s; 0.79341/0.0000008841 = %.4f' % (iv(897419) > T19, iv(897421) > T19, str(float(T19 - F(1901091159, 10 ** 10))), float(F(79341, 10 ** 5) / F(8841, 10 ** 10))))
lows = []
for r in range(897421, 897535, 2):
    lo, hi = window(r); lows.append((r, lo, hi))
n_above = sum(1 for r, lo, hi in lows if r <= 897531 and F(lo, SC) > T19)
falls = all(lows[i + 1][2] < lows[i][1] for i in range(len(lows) - 1) if lows[i][0] <= 897531)
print('   lower end above 0.190110 at %d of the %d odd r from 897421 to 897531; u_400 falls strictly from each of them to the next (56 steps, the last to 897533): %s' % (n_above, len([1 for r, lo, hi in lows if r <= 897531]), falls))
print('   lower end at 897533 above 0.190110:', F(lows[-1][1], SC) > T19, ' (upper end below, see (e))')
# (b): least odd r
def b1(r): return F(2, 10 ** 5) / r + F(659, 100) / (r * r) <= F(884, 10 ** 9)
def b2(r): return F(79342, 10 ** 5) / r + F(659, 100) / (r * r) <= F(884, 10 ** 9)
def b2s(r): return F(79342, 10 ** 5) / r + F(659, 100) / (r * r) < F(884, 10 ** 9)
print('   (b) first condition: 2741 %s, 2743 %s; second: 897541 %s, 897543 %s; strict at 897543: %s' % (b1(2741), b1(2743), b2(897541), b2(897543), b2s(897543)))
print('   ubar2(897543) < 0.190110 strictly:', F(1901091160, 10 ** 10) + F(79342, 10 ** 5) / 897543 + F(659, 100) / 897543 ** 2 < T19)
# (a)/(d) by the window, odd r from 801 to 10001
cnt_ok = 0; fail_list = []; undecided = []
first_ok = None
for r in range(801, 10002, 2):
    lo, hi = window(r)
    bound = T19 + F(7934, 10000) / r
    if F(hi, SC) + tail_up(r) <= bound:
        if r >= 2397: cnt_ok += 1
        else: fail_list.append(('holds below 2397', r))
    elif F(lo, SC) > bound:
        if r >= 2397: fail_list.append(('fails', r))
    else:
        undecided.append(r)
lo, hi = window(2395)
print('   (a)/(d) by the window: U/M <= 0.190110 + 0.7934/r at %d of the %d odd r from 2397 to 10001; exceptions/oddities: %s; undecided: %s' % (cnt_ok, len(range(2397, 10002, 2)), fail_list[:5], undecided[:5]))
print('   at 2395 the lower end is above the bound:', F(lo, SC) > T19 + F(7934, 10000) / 2395, '; 2395*(u_400 - 0.190110) cut 9 places: 0.' + cut(2395 * (F(lo, SC) - T19), 9))
nf = sum(1 for r in range(801, 2396, 2) if F(window(r)[0], SC) > T19 + F(7934, 10000) / r)
print('   the bound fails (lower end above it) at %d of the %d odd r from 801 to 2395' % (nf, len(range(801, 2396, 2))))
print('   counts: odd r 2397..10001: %d; 897421..897531: %d; 5..199: %d; 203..249: %d; odd t below 602: %d' % (len(range(2397, 10002, 2)), len(range(897421, 897532, 2)), len(range(5, 200, 2)), len(range(203, 250, 2)), len(range(1, 602, 2))))
print('seconds %.1f' % (time.time() - t0))
