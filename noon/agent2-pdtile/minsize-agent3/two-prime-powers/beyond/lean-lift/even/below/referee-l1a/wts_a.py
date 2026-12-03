# wts_a.py (referee): the patterns prime to 3, counted three ways, and the numbers of Statements 5, 6, 7 (c).
#  way 1: a plain recursive listing from the definitions (kappa <= LIST)
#  way 2: a walk over the primes that carries, for the patterns on the primes below q, how many have each value of s
#         (no product formula)
#  way 3: the text's formula F(q, s) of Statement 5 (b)
# All arithmetic that decides an inequality: integers and fractions; square roots rounded UP by integer square roots.
import sys
from fractions import Fraction as Fr
from math import comb, isqrt

KMAX = 400
LIST = 44

def primes_upto(n):
    sv = bytearray([1]) * (n + 1); sv[0] = sv[1] = 0
    for i in range(2, isqrt(n) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    return [i for i in range(5, n + 1) if sv[i]]

P = primes_upto(KMAX + 2)

def keyof(q, s, nprimes):
    kap = s + q - 1
    kp = kap if nprimes == 1 else kap + 1
    need = q + 2 * s
    if nprimes >= 2 and s == 0:
        need = q + 1
    return kap, kp, need

# ---- way 1: plain listing: choose the set of primes and the ranks, smallest prime first, largest last
def listing(limit):
    tally = {}
    pats = []
    ps = [p for p in P if p - 1 <= limit]
    def rec(idx, s, npr, desc):
        # idx: next prime index to decide; patterns are closed when we decide that the last chosen prime is the largest
        for i in range(idx, len(ps)):
            p = ps[i]
            j = 1
            while True:
                sp = (j - 1) * (p - 1)
                s2 = max(s, sp)
                # as the largest prime: kappa = s2 + p - 1
                if s2 + p - 1 > limit and sp >= s:
                    break
                if s2 + p - 1 <= limit:
                    kap, kp, need = keyof(p, s2, npr + 1)
                    tally[(kap, kp, need)] = tally.get((kap, kp, need), 0) + 1
                    if kp <= 15:
                        pats.append((kp, need, desc + [(p, j)]))
                # go on with larger primes (they need s2 + p' - 1 <= limit for some p' > p)
                if i + 1 < len(ps) and s2 + ps[i + 1] - 1 <= limit:
                    rec(i + 1, s2, npr + 1, desc + [(p, j)])
                j += 1
    rec(0, 0, 0, [])
    return tally, pats

# ---- way 2: walk over the primes
def walk(kmax):
    tally = {}
    low = {}          # s -> number of nonempty patterns on the primes below q with s(e) = s
    for q in P:
        if q - 1 > kmax:
            break
        new = {}
        j = 1
        while (j - 1) * (q - 1) + q - 1 <= kmax + 1:
            sq = (j - 1) * (q - 1)
            # one prime
            kap, kp, need = keyof(q, sq, 1)
            if kp <= kmax:
                tally[(kap, kp, need)] = tally.get((kap, kp, need), 0) + 1
            new[sq] = new.get(sq, 0) + 1
            # more primes
            for s0, c in low.items():
                s = max(s0, sq)
                kap, kp, need = keyof(q, s, 2)
                if kp <= kmax + 1:
                    if kp <= kmax:
                        tally[(kap, kp, need)] = tally.get((kap, kp, need), 0) + c
                    new[s] = new.get(s, 0) + c
            j += 1
        for s, c in new.items():
            if s + q <= kmax + 2:      # may still be extended by a larger prime within the range
                low[s] = low.get(s, 0) + c
    return tally

# ---- way 3: the text's formula
def formula(kmax):
    tally = {}
    for qi, q in enumerate(P):
        if q - 1 > kmax:
            break
        def F(s):
            if s < 0:
                return 0
            v = 1 + s // (q - 1)
            for p in P[:qi]:
                v *= 2 + s // (p - 1)
            return v
        s = 0
        while s + q - 1 <= kmax:
            n = F(s) - F(s - 1)
            one = 1 if s % (q - 1) == 0 else 0
            if one:
                k = keyof(q, s, 1)
                if k[1] <= kmax:
                    tally[k] = tally.get(k, 0) + 1
            if n - one:
                k = keyof(q, s, 2)
                if k[1] <= kmax:
                    tally[k] = tally.get(k, 0) + (n - one)
            s += 1
    return tally

def dec(fr, places):
    # cut off (towards 0) decimal string of a nonnegative fraction
    n = fr.numerator * 10 ** places // fr.denominator
    s = str(n).rjust(places + 1, '0')
    return s[:-places] + '.' + s[-places:]

def sqrt_up(fr, places=40):
    # a fraction >= sqrt(fr)
    sc = 10 ** places
    n = fr.numerator * sc * sc // fr.denominator
    return Fr(isqrt(n) + 1, sc)

def sqrt_dn(fr, places=40):
    sc = 10 ** places
    n = fr.numerator * sc * sc // fr.denominator
    return Fr(isqrt(n), sc)

PI_UP = Fr(31415926536, 10 ** 10)
PI_DN = Fr(31415926535, 10 ** 10)

def main():
    t1, pats = listing(LIST)
    t2 = walk(KMAX)
    t3 = formula(KMAX)
    n1 = sum(t1.values())
    print('way 1 (listing, kappa <= %d): %d patterns, %d keys' % (LIST, n1, len(t1)))
    # compare on keys with kappa <= LIST
    t2s = {k: v for k, v in t2.items() if k[0] <= LIST}
    t3s = {k: v for k, v in t3.items() if k[0] <= LIST}
    print('way 2 equals way 1 on kappa <= %d: %s ; way 3 equals way 1: %s' % (LIST, t2s == t1, t3s == t1))
    print('way 2 equals way 3 on kappa+ <= %d: %s (%d keys, %d keys)' % (KMAX, t2 == t3, len(t2), len(t3)))
    assert t2s == t1 and t3s == t1 and t2 == t3
    T = t2
    # Statement 5 (a)
    bad = 0
    for (kap, kp, need), c in T.items():
        if kap % 2 or kap < 4: bad += 1
        if not (kp < need <= 2 * kp - 3): bad += 1
        if kp != kap and (kp % 2 == 0 or kp < 7): bad += 1
    print('Statement 5 (a): keys that break (kappa even >= 4; kappa+ < need <= 2 kappa+ - 3; parity of kappa+): %d of %d' % (bad, len(T)))
    assert bad == 0
    w = [0] * (KMAX + 1)
    for (kap, kp, need), c in T.items():
        w[kp] += c
    print('w_4..w_24:', w[4:25])
    text = [1, 0, 1, 1, 1, 0, 1, 4, 3, 9, 0, 4, 2, 22, 2, 46, 2, 25, 1, 122, 3]
    print('equal to the text\'s list of 21 numbers:', w[4:25] == text)
    assert w[4:25] == text
    # the small patterns
    pats.sort()
    for kp in (4, 6, 7, 8, 10, 11, 12, 13, 15):
        print('  kappa+ = %d:' % kp, '; '.join('·'.join('%d^%d' % pj for pj in d) + ' (need %d)' % nd for k, nd, d in pats if k == kp))
    # Statement 5 (c): count of patterns with kappa <= t
    bykap = [0] * (KMAX + 1)
    for (kap, kp, need), c in T.items():
        if kap <= KMAX: bykap[kap] += c
    # NOTE: T has every pattern with kappa+ <= KMAX; a pattern with several primes and kappa = KMAX has kappa+ = KMAX+1
    # and is not in T, so the count by kappa is whole only for t <= KMAX - 1.
    cum = 0; viol = 0; eq = []
    worst = None
    for t in range(0, KMAX):
        cum += bykap[t]
        tau = t // 3
        b = comb(2 * tau, tau) - 1
        if cum > b: viol += 1
        if cum == b and cum > 0: eq.append(t)
        if not (b < 4 ** tau): viol += 1
    print('Statement 5 (c) for t = 0..%d: violations %d; equality (count > 0) at t = %s' % (KMAX - 1, viol, eq))
    assert viol == 0
    viol = sum(1 for k in range(KMAX + 1) if Fr(w[k]) ** 3 >= 4 ** k)
    print('w_k < 4^(k/3) for k <= %d: violations %d' % (KMAX, viol))
    assert viol == 0
    # weights
    def WK(K): return sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, K + 1))
    def AK(K): return sum(Fr((k - 1) * w[k], 2 ** (k - 1)) for k in range(4, K + 1))
    for K in (12, 20, 40, 60, 72, 100, 150, 400):
        print('W_%d = %s' % (K, dec(WK(K), 24)))
    print('W_400 - W_100 = %.4e ; W_400 - W_72 = %.4e' % (float(WK(400) - WK(100)), float(WK(400) - WK(72))))
    for K in (40, 100, 400):
        print('A_%d = %s' % (K, dec(AK(K), 18)))
    # tail of W beyond 400: 7.7 * 2^(-400/3) < 5.7e-40 ?  cube both sides: 7.7^3 * 2^-400 < (5.7e-40)^3
    lhs = Fr(77, 10) ** 3 / 2 ** 400
    print('7.7*2^(-400/3) < 5.7e-40:', lhs < Fr(57, 10 ** 41) ** 3, ' and > 5.6e-40:', lhs > Fr(56, 10 ** 41) ** 3)
    # 2/(2^(1/3)-1) < 7.7  <=>  2^(1/3) > 1 + 2/7.7  <=> 2 > (1+2/7.7)^3
    print('2/(2^(1/3) - 1) < 7.7:', (1 + Fr(20, 77)) ** 3 < 2)
    W400 = WK(400)
    print('W_400 + 5.7e-40 < 0.19010911599666602645:', W400 + Fr(57, 10 ** 41) < Fr(19010911599666602645, 10 ** 20),
          '; W_400 > 0.19010911599666602644:', W400 > Fr(19010911599666602644, 10 ** 20))
    # T: a_k = 2^(1-k/3) psi(k), psi(k) = 2(k-1) sqrt(pi(2k-1))
    def a_up(k):
        # 2^(1-k/3) rounded up: 2 / 2^(k/3); 2^(k/3) >= cube root rounded down
        # use: 2^(-k/3) = (2^-k)^(1/3) ; upper bound by integer cube root
        sc = 10 ** 60
        n = sc ** 3 // 2 ** k          # floor of sc^3 * 2^-k
        c = int(round(n ** (1 / 3))) if n < 2 ** 900 else None
        # exact integer cube root, rounded up
        lo, hi = 0, 1
        while hi ** 3 <= n: hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid ** 3 <= n: lo = mid + 1
            else: hi = mid
        cr = Fr(lo + 1, sc)             # > 2^(-k/3)
        return 2 * cr * 2 * (k - 1) * sqrt_up(PI_UP * (2 * k - 1))
    a101 = a_up(101)
    # ratio bound: 2^(-1/3) (101/100) sqrt(203/201), with 2^(-1/3) < 1/1.2599
    ratio = Fr(10000, 12599) * Fr(101, 100) * sqrt_up(Fr(203, 201))
    Tb = a101 / (1 - ratio)
    print('a_101 <= %.7e ; ratio <= %.7f ; T < %.7e ; T < 4e-6: %s' % (float(a101), float(ratio), float(Tb), Tb < Fr(4, 10 ** 6)))
    a401 = a_up(401)
    ratio4 = Fr(10000, 12599) * Fr(401, 400) * sqrt_up(Fr(803, 801))
    print('beyond 400: sum of a_k < %.4e' % float(a401 / (1 - ratio4)))
    # plain sum of a_k for 101..3000 (floating point; a look, not a proof)
    import math
    print('plain sum of a_k, k = 101..3000 (floating): %.7e' % sum(2 ** (1 - k / 3) * 2 * (k - 1) * math.sqrt(math.pi * (2 * k - 1)) for k in range(101, 3001)))
    # the true far sum with the counted weights, 100 < k <= 400
    far = sum(float(Fr(w[k], 2 ** (k - 1))) * 2 * (k - 1) * math.sqrt(math.pi * (2 * k - 1)) for k in range(101, 401))
    print('sum over 100 < k <= 400 of w_k 2^(1-k) psi(k) (floating): %.4e' % far)
    # C(r0)
    def phi_up(r0, t):
        return r0 * (sqrt_up(Fr(r0 + 1, r0 + 1 - t)) - 1)
    def phi_dn(r0, t):
        return r0 * (sqrt_dn(Fr(r0 + 1, r0 + 1 - t)) - 1)
    def C(r0, K=100, up=True):
        f = phi_up if up else phi_dn
        return sum(Fr(w[k], 2 ** (k - 1)) * f(r0, 2 * k - 2) for k in range(4, K + 1))
    table = {201: '0.8219350', 251: '0.8159810', 301: '0.8120854', 401: '0.8072951', 601: '0.8025896', 801: '0.8002675',
             1001: '0.7988839', 2001: '0.7961378', 3001: '0.7952286', 3601: '0.7949262', 3801: '0.7948467',
             4001: '0.7947751', 6001: '0.7943225', 10001: '0.7939609', 20001: '0.7936900', 100001: '0.7934735'}
    okc = 0
    for r0, txt in table.items():
        cu = C(r0) + Fr(4, 10 ** 6)
        cd = C(r0, up=False) + Fr(4, 10 ** 6)
        good = cu <= Fr(txt) and cd > Fr(txt) - Fr(1, 10 ** 7)
        okc += good
        print('C(%d): %s (cut off; text %s) holds and is the next seventh place: %s' % (r0, dec(cd, 9), txt, good))
    print('rows of the table of C(r0) confirmed: %d of %d' % (okc, len(table)))
    # monotone in r0 on the table and limit
    A100 = AK(100)
    print('A_100 + 4e-6 = %s < 0.793420: %s' % (dec(A100 + Fr(4, 10 ** 6), 12), A100 + Fr(4, 10 ** 6) < Fr(793420, 10 ** 6)))
    # B of Step 5
    def lam_up(x):
        return (1 / sqrt_dn(1 - x) - 1) / x
    B = 0
    for k in range(4, 101):
        t = 2 * k - 2
        xt = Fr(t, 202)
        mu = (lam_up(xt) - Fr(1, 2)) / xt
        B += Fr(w[k], 2 ** (k - 1)) * mu * t * t
    print('B <= %s (text: 6.586168); B <= 6.59: %s' % (dec(B, 8), B <= Fr(659, 100)))
    print('W <= 0.1901091160: %s ; W_100 >= 0.1901091159: %s ; A_100 >= 0.79341: %s ; A_100 + 4e-6 <= 0.79342: %s' % (
        W400 + Fr(57, 10 ** 41) <= Fr(1901091160, 10 ** 10), WK(100) >= Fr(1901091159, 10 ** 10), A100 >= Fr(79341, 10 ** 5),
        A100 + Fr(4, 10 ** 6) <= Fr(79342, 10 ** 5)))
    # Statement 7 (c)
    txt7 = {25: '1.8569', 39: '1.0382', 51: '0.9379', 75: '0.8793', 101: '0.8540', 151: '0.8322'}
    beyond = a401 / (1 - ratio4)
    for r0, tx in txt7.items():
        K = (r0 - 1) // 2
        near = C(r0, K)
        farp = sum(Fr(w[k], 2 ** (k - 1)) * 2 * (k - 1) * sqrt_up(PI_UP * (2 * k - 1)) for k in range(K + 1, 401)) + beyond
        cp = near + farp
        print('C\'(%d), K = %d: %s (cut off); text %s; holds: %s; next fourth place: %s' % (r0, K, dec(cp, 7), tx, cp <= Fr(tx), cp > Fr(tx) - Fr(1, 10 ** 4)))
    # the listing alone up to 72 (the planner's two constants): W_72 + 7.7*2^(-24), and C with K = 72
    print('W_72 + 7.7*2^-24 = %s' % dec(WK(72) + Fr(77, 10) / 2 ** 24, 12))
    def a_plain_up(k):
        return a_up(k)
    a73 = a_up(73); ratio73 = Fr(10000, 12599) * Fr(73, 72) * sqrt_up(Fr(147, 145))
    c72 = C(201, 72) + a73 / (1 - ratio73)
    print('C(201) with K = 72 and the count bound beyond: %s (text: 0.823464)' % dec(c72, 8))
    # save the tally for the other program
    with open('w_a.txt', 'w') as f:
        for k in range(KMAX + 1):
            f.write('%d %d\n' % (k, w[k]))
    print('written: w_a.txt')

main()
