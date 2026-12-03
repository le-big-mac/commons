# The weights w_k, the count formula and the count bound of Statement 5, W, A, the table C(r0), B, T,
# Statement 6 (i), (vi) against my own U(r), and the constants of Statement 7 (c).
# Exact integers and fractions; every square root rounded up (or down where the lower side is wanted).
import sys, json, time
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import primes_from5, tally_dp, keys_of, M

t0 = time.time()
P = 10 ** 40


def sqrt_up(x):      # x a Fraction >= 0
    return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)


def sqrt_dn(x):
    return Fr(isqrt((x.numerator * P * P) // x.denominator), P)


def dec(x, places):  # cut off
    s = '-' if x < 0 else ''
    x = abs(x)
    v = (x.numerator * 10 ** places) // x.denominator
    return f"{s}{v // 10**places}.{v % 10**places:0{places}d}"


PI_LO = Fr(31415926535, 10 ** 10); PI_HI = Fr(31415926536, 10 ** 10)

# ---------- 1. the listing
J = json.load(open('list-100.json'))
TL = J['T']
tallyL = {tuple(int(x) for x in k.split(',')): c for k, c in J['tally'].items()}
bykL = {int(k): c for k, c in J['bykappa'].items()}
wL = {}
for (k, need), c in tallyL.items():
    if k <= TL:
        wL[k] = wL.get(k, 0) + c
text_w = [1, 0, 1, 1, 1, 0, 1, 4, 3, 9, 0, 4, 2, 22, 2, 46, 2, 25, 1, 122, 3]
mine = [wL.get(k, 0) for k in range(4, 25)]
print(f"1. w_4..w_24 by my listing: {mine}")
print(f"   the text's: {text_w}; equal: {mine == text_w}")
print(f"   w_k = 0 for k <= {TL} at k = {[k for k in range(1, TL + 1) if wL.get(k, 0) == 0]}")
print(f"   w_k, k = 25..40: {[wL.get(k, 0) for k in range(25, 41)]}")
print(f"   w_97..w_100: {[wL.get(k, 0) for k in range(97, 101)]}")

# ---------- 2. the count formula of Statement 5 (b), from its words
KBIG = 1000
ps = primes_from5(KBIG + 2)


def F(q, s):
    if s < 0:
        return 0
    v = 1 + s // (q - 1)
    for p in ps:
        if p >= q:
            break
        v *= 2 + s // (p - 1)
    return v


def formula_tally(K):
    """keys (kappa+, need) -> number, for kappa <= K, by F(q, s) - F(q, s-1)."""
    tal = {}
    byk = {}
    for q in ps:
        if q - 1 > K:
            break
        for s in range(0, K - q + 2):
            n = F(q, s) - F(q, s - 1)
            one = 1 if s % (q - 1) == 0 else 0
            byk[s + q - 1] = byk.get(s + q - 1, 0) + n
            if one:
                key = keys_of(q, s, False); tal[key] = tal.get(key, 0) + 1
            if n - one:
                key = keys_of(q, s, True); tal[key] = tal.get(key, 0) + n - one
            assert n - one >= 0
    return tal, byk


talF, bykF = formula_tally(TL)
print(f"2. the formula of Statement 5 (b) against my listing, kappa <= {TL}: keys {len(talF)} and {len(tallyL)}, equal: {talF == tallyL}; numbers by kappa equal: {bykF == bykL}")

# my count by (q, s) (refcore.tally_dp) for kappa <= KBIG
talD = {}; bykD = {}
for q, s, one, multi in tally_dp(ps, lambda q: KBIG - q + 1):
    bykD[s + q - 1] = bykD.get(s + q - 1, 0) + one + multi
    if one:
        key = keys_of(q, s, False); talD[key] = talD.get(key, 0) + 1
    if multi:
        key = keys_of(q, s, True); talD[key] = talD.get(key, 0) + multi
sub = {k: c for k, c in talD.items() if k[0] <= TL + 1 and (k[0] <= TL or k[0] % 2 == 1)}
talF4, bykF4 = formula_tally(400)
talD4 = {}
for q in ps:
    if q - 1 > 400: break
for (k, need), c in talD.items():
    # kappa = k (one prime, k even) or k - 1 (more, k odd)
    kap = k if k % 2 == 0 else k - 1
    if kap <= 400:
        talD4[(k, need)] = c
print(f"   the formula against my count by (q, s), kappa <= 400: keys {len(talF4)} and {len(talD4)}, equal: {talF4 == talD4}")
print(f"   my count by (q, s) against my listing, kappa <= {TL}: equal: {all(talD.get(k) == c for k, c in tallyL.items())}")
w = [0] * (KBIG + 2)
for (k, need), c in talD.items():
    if k <= KBIG:
        w[k] += c
assert all(w[k] == wL.get(k, 0) for k in range(0, TL + 1))

# ---------- 3. the count bound of Statement 5 (c)
cum = 0; worst = []; viol = []
NK = {}
for t in range(0, KBIG + 1):
    cum += bykD.get(t, 0)
    NK[t] = cum
    tau = t // 3
    bound = comb(2 * tau, tau) - 1
    if cum > bound: viol.append(t)
    if bound > 0:
        worst.append((Fr(cum, bound), t, cum, bound))
cumL = 0
for t in range(0, TL + 1):
    cumL += bykL.get(t, 0)
    assert cumL == NK[t]
worst.sort(reverse=True)
print(f"3. #(kappa <= t) <= C(2 tau, tau) - 1, tau = floor(t/3): t = 0..{TL} by the listing (equal to the count by (q, s)), t = 0..{KBIG} by the count: violations {viol if viol else 'none'}")
print("   nearest: " + "; ".join(f"t = {t}: {c} against {b}" for _, t, c, b in worst[:8]))
print("   t: number, bound: " + "; ".join(f"{t}: {NK[t]}, {comb(2*(t//3), t//3) - 1}" for t in (0, 3, 4, 5, 6, 8, 9, 10, 12, 30, 60, 72, 100)))
v2 = [k for k in range(1, KBIG + 1) if w[k] * w[k] * w[k] >= 4 ** k]
print(f"   w_k < 4^(k/3) for k <= {KBIG}: violations {v2 if v2 else 'none'}")

# ---------- 4. W and A
def WK(K): return sum(Fr(w[k], 2 ** (k - 1)) for k in range(1, K + 1))
def AK(K): return sum(Fr((k - 1) * w[k], 2 ** (k - 1)) for k in range(1, K + 1))
# tail bound 7.7 * 2^(-K/3): 2^(-K/3) rounded up
def tail(K):
    # 2^(-K/3) = 2^(-(K//3)) * 2^(-(K%3)/3); 2^(-1/3) < 0.7937006, 2^(-2/3) < 0.6299606
    c = [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][K % 3]
    return Fr(77, 10) * c / 2 ** (K // 3)
assert Fr(7937006, 10 ** 7) ** 3 > Fr(1, 2) and Fr(6299606, 10 ** 7) ** 3 > Fr(1, 4)
print("4. W_K (cut off) and the tail bound 7.7*2^(-K/3) of Statement 5 (c):")
for K in (12, 20, 40, 60, 72, 100, 150, 400, 1000):
    print(f"   K = {K}: W_K = {dec(WK(K), 30)}, tail < {float(tail(K)):.4e}; A_K = {dec(AK(K), 18)}")
W100 = WK(100); W400 = WK(400); W1000 = WK(1000)
print(f"   by the listing alone (k <= 100): {dec(W100, 16)} <= W < {dec(W100 + tail(100), 16)}")
print(f"   with the count to 400: {dec(W400, 44)} <= W < {dec(W400 + tail(400), 44)}")
print(f"   with the count to 1000: {dec(W1000, 60)} <= W < {dec(W1000 + tail(1000), 60)}")
print(f"   0.19010911599666602644 < W < 0.19010911599666602645 : {Fr(19010911599666602644, 10**20) < W400 and W400 + tail(400) < Fr(19010911599666602645, 10**20)}")
print(f"   W_400 - W_100 = {float(W400 - W100):.4e}; W_400 - W_72 = {float(W400 - WK(72)):.4e}; W_1000 - W_400 = {float(W1000 - W400):.4e}")
print(f"   W < 0.190110 by the listing alone: {W100 + tail(100) < Fr(190110, 10**6)}; W <= 0.1901091160 needs: W_400 + tail = {dec(W400 + tail(400), 14)}; W_100 >= 0.1901091159: {W100 >= Fr(1901091159, 10**10)}")
print(f"   A_100 >= 0.79341: {AK(100) >= Fr(79341, 10**5)}; A_100 + 4e-6 = {dec(AK(100) + Fr(4, 10**6), 12)} <= 0.79342: {AK(100) + Fr(4, 10**6) <= Fr(79342, 10**5)}")

# ---------- 8. T (before the table, which takes 4e-6)
def psi_up(k): return 2 * (k - 1) * sqrt_up(PI_HI * (2 * k - 1))
def psi_dn(k): return 2 * (k - 1) * sqrt_dn(PI_LO * (2 * k - 1))
def pow2_third_up(k):   # 2^(1 - k/3), rounded up
    c = [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][k % 3]
    return 2 * c / 2 ** (k // 3)
def pow2_third_dn(k):
    c = [Fr(1), Fr(7937005, 10 ** 7), Fr(6299605, 10 ** 7)][k % 3]
    return 2 * c / 2 ** (k // 3)
assert Fr(7937005, 10 ** 7) ** 3 < Fr(1, 2) and Fr(6299605, 10 ** 7) ** 3 < Fr(1, 4)
Tup = sum(pow2_third_up(k) * psi_up(k) for k in range(101, 1201))
Tdn = sum(pow2_third_dn(k) * psi_dn(k) for k in range(101, 1201))
a1201 = pow2_third_up(1201) * psi_up(1201)
Tup += a1201 / (1 - Fr(805629, 10 ** 6))     # ratio a_(k+1)/a_k < 0.805629 for k >= 101 (the text's bound; falls with k)
print(f"8. T = sum over k > 100 of 2^(1-k/3) psi(k): between {float(Tdn):.6e} and {float(Tup):.6e}; below 4e-6: {Tup < Fr(4, 10**6)}; a_101 <= {float(pow2_third_up(101) * psi_up(101)):.6e}; a_102/a_101 about {float(pow2_third_up(102) * psi_up(102) / (pow2_third_up(101) * psi_up(101))):.6f}")
far = sum(Fr(w[k], 2 ** (k - 1)) * psi_up(k) for k in range(101, 401))
far1000 = sum(Fr(w[k], 2 ** (k - 1)) * psi_up(k) for k in range(101, 1001))
print(f"   the far sum itself with my counted weights: k = 101..400: {float(far):.4e}; k = 101..1000: {float(far1000):.4e}")

# ---------- 5. the table of C(r0)
def phi_up(r, t): return r * (sqrt_up(Fr(r + 1, r + 1 - t)) - 1)
def phi_dn(r, t): return r * (sqrt_dn(Fr(r + 1, r + 1 - t)) - 1)
def C_up(r0, ww=w): return sum(Fr(ww[k], 2 ** (k - 1)) * phi_up(r0, 2 * k - 2) for k in range(4, 101) if ww[k]) + Fr(4, 10 ** 6)
def C_dn(r0, ww=w): return sum(Fr(ww[k], 2 ** (k - 1)) * phi_dn(r0, 2 * k - 2) for k in range(4, 101) if ww[k]) + Fr(4, 10 ** 6)
text_C = {201: '0.8219350', 251: '0.8159810', 301: '0.8120854', 401: '0.8072951', 601: '0.8025896', 801: '0.8002675', 1001: '0.7988839', 2001: '0.7961378', 3001: '0.7952286', 3601: '0.7949262', 3801: '0.7948467', 4001: '0.7947751', 6001: '0.7943225', 10001: '0.7939609', 20001: '0.7936900', 100001: '0.7934735'}
print("5. C(r0) = sum_(k=4..100) w_k 2^(1-k) phi(r0; 2k-2) + 4e-6, w_k from my plain listing, roots rounded up:")
wl = [0] * 102
for k, c in wL.items(): wl[k] = c
allok = True
Cmine = {}
for r0, tx in text_C.items():
    cu = C_up(r0, wl); cd = C_dn(r0, wl)
    Cmine[r0] = cu
    up7 = -((-cu.numerator * 10 ** 7) // cu.denominator)     # rounded up at the seventh place
    ok = (f"0.{up7:07d}" == tx)
    allok = allok and ok
    print(f"   r0 = {r0}: {dec(cu, 12)} (lower side {dec(cd, 12)}); rounded up at the 7th place 0.{up7:07d}; the text {tx}; {'equal' if ok else 'DIFFERENT'}; C <= text: {cu <= Fr(tx)}")
print(f"   sixteen sizes, all equal to the text: {allok}")
print(f"   limit A_100 + 4e-6 = {dec(AK(100) + Fr(4, 10**6), 12)} < 0.793420: {AK(100) + Fr(4, 10**6) < Fr(793420, 10**6)}")

# ---------- 6. C(r0) does not rise
tm = time.time()
prev_dn = None; rises = []; n = 0
for r0 in range(201, 6002, 2):
    cu = C_up(r0, wl); cd = C_dn(r0, wl)
    if prev_dn is not None:
        n += 1
        if not cu < prev_dn: rises.append(r0)
    prev_dn = cd
print(f"6. upper side of C(r0) below the lower side of C(r0 - 2) at every odd r0 from 203 to 6001 ({n} steps): exceptions {rises if rises else 'none'}; {time.time()-tm:.1f} s")
seq = [201, 251, 301, 401, 601, 801, 1001, 2001, 3001, 3601, 3801, 4001, 6001, 10001, 20001, 100001, 1000001, 100000001]
ok = all(C_up(seq[i + 1], wl) < C_dn(seq[i], wl) for i in range(len(seq) - 1))
print(f"   and along {seq}: falls at every step: {ok}; C(100000001) <= {dec(C_up(100000001, wl), 10)}")
# each phi separately: phi(r+2; t) <= phi(r; t)
badphi = 0; nphi = 0
for r in list(range(201, 1200, 2)):
    for t in range(6, 199, 2):
        nphi += 1
        if not phi_up(r + 2, t) < phi_dn(r, t): badphi += 1
print(f"   phi(r+2; t) < phi(r; t) (upper against lower) for odd r = 201..1199, even t = 6..198: {nphi} pairs, exceptions {badphi}")

# ---------- 7. B of Step 5
def lam_up(x): return (sqrt_up(1 / (1 - x)) - 1) / x
Bup = Fr(0)
for k in range(4, 101):
    if wl[k]:
        t = 2 * k - 2
        xt = Fr(t, 202)
        mu = (lam_up(xt) - Fr(1, 2)) / xt
        Bup += Fr(wl[k], 2 ** (k - 1)) * mu * t * t
print(f"7. B = sum_(k<=100) w_k 2^(1-k) mu_(2k-2) (2k-2)^2 <= {dec(Bup, 8)} (rounded up: {float(Bup):.6f}); the text: 6.586168; <= 6.59: {Bup <= Fr(659, 100)}")

# ---------- 9. Statement 6 (i), (vi) against my own U(r)
U = {}
try:
    for line in open('u-own-10001.tsv'):
        a = line.split('\t'); U[int(a[0])] = int(a[1])
except FileNotFoundError:
    pass
if U:
    RM = max(U)
    Mr = {}
    m = M(5)
    # M(r) for odd r by the definition (comb), kept
    for r in range(5, RM + 1, 2): Mr[r] = comb(r, r // 2)
    print(f"9. (i): U(r)/M(r) <= W_400 + C(r0)/r (W_400 <= W: the harder side), my U(r) to {RM}, C(r0) mine (rounded up), every odd r from r0:")
    for r0 in [x for x in text_C if x <= RM]:
        c = Cmine[r0]; fails = 0; n = 0; least = None
        for r in range(r0, RM + 1, 2):
            room = W400 + c / r - Fr(U[r], Mr[r]); n += 1
            if room < 0: fails += 1
            if least is None or room < least[0]: least = (room, r)
        room0 = W400 + c / r0 - Fr(U[r0], Mr[r0])
        print(f"   r0 = {r0}: {n} sizes, fails {fails}; room at r0 {float(room0):.3e}; least room {float(least[0]):.3e} at {least[1]}")
    print("   (vi): u_400(r) <= U/M <= u_400(r) + 5.7e-40 sqrt(r+2):")
    def cc(i): return Fr(M(i), 2 ** i)
    for r in (799, 801, 1001, 2001, 3801, 10001):
        if r in U:
            cr = cc(r)
            u400 = sum(Fr(w[k], 2 ** (k - 1)) * cc(r - 2 * k + 2) / cr for k in range(4, 401) if w[k])
            sh = Fr(U[r], Mr[r])
            win = Fr(57, 10 ** 41) * sqrt_dn(Fr(r + 2))
            print(f"   r = {r}: U/M - u_400 = {float(sh - u400):.4e}; window {float(win):.4e}; inside: {0 <= sh - u400 <= win}")
    # Step 0's upper bound against U: sum over all patterns with kappa+ <= 400
    print("   the sum over all patterns with kappa+ <= 400 (no 'need <= r') minus U/M:")
    def rho(k, r):
        i = r - 2 * k + 2
        return (cc(i) if i >= 1 else Fr(1, 2)) / cc(r)
    for r in (25, 51, 101, 201):
        tot = sum(Fr(w[k], 2 ** (k - 1)) * rho(k, r) for k in range(4, 401) if w[k])
        print(f"   r = {r}: {float(tot - Fr(U[r], Mr[r])):.4e}")

    # ---------- 10. Statement 7 (c)
    print("10. Statement 7 (c): C' = sum_(k<=K) w_k 2^(1-k) phi(r0; 2k-2) + sum_(K<k<=400) w_k 2^(1-k) psi(k) + 2.3e-35, K = (r0-1)/2:")
    for r0, tx in ((25, '1.8569'), (39, '1.0382'), (51, '0.9379'), (75, '0.8793'), (101, '0.8540'), (151, '0.8322')):
        K = (r0 - 1) // 2
        c = sum(Fr(w[k], 2 ** (k - 1)) * phi_up(r0, 2 * k - 2) for k in range(4, K + 1) if w[k])
        c += sum(Fr(w[k], 2 ** (k - 1)) * psi_up(k) for k in range(K + 1, 401) if w[k]) + Fr(23, 10 ** 36)
        fails = 0; least = None
        for r in range(r0, RM + 1, 2):
            room = W400 + Fr(tx) / r - Fr(U[r], Mr[r])
            if room < 0: fails += 1
            if least is None or room < least[0]: least = (room, r)
        print(f"   r0 = {r0}: C' <= {dec(c, 8)}; the text {tx}; C' <= text: {c <= Fr(tx)}; U/M <= W_400 + {tx}/r on {r0}..{RM}: fails {fails}, least room {float(least[0]):.3e} at {least[1]}")
print(f"all {time.time()-t0:.1f} s")
