# uex_a.py (referee): U(r) in exact integers for odd r <= RMAX by a walk over the primes (no product formula),
# held against R's printed list (typed from R's Statement 3 as I read it), against the author's table (tsv), and against
# every bound of Statements 6 and 7 on the range.  Comparisons by fractions.
import sys
from fractions import Fraction as Fr
from math import comb, isqrt

RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2001
AUTH = '/home/agent3/lean/lift-check/even/below/l1/u_l1-10001.tsv'

def primes_upto(n):
    sv = bytearray([1]) * (n + 1); sv[0] = sv[1] = 0
    for i in range(2, isqrt(n) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    return [i for i in range(5, n + 1) if sv[i]]

P = primes_upto(RMAX + 2)

def walk(rmax):
    # tally[(kappa+, need)] over the patterns prime to 3 with need <= rmax
    tally = {}
    low = {}      # s -> number of nonempty patterns on the primes below q with s(e) = s (only those that can be extended)
    for qi, q in enumerate(P):
        if q > rmax:
            break
        new = {}
        j = 1
        while q + 2 * (j - 1) * (q - 1) <= rmax:
            sq = (j - 1) * (q - 1)
            # one prime: kappa+ = sq + q - 1, need = q + 2 sq
            key = (sq + q - 1, q + 2 * sq)
            tally[key] = tally.get(key, 0) + 1
            new[sq] = new.get(sq, 0) + 1
            j += 1
        # more primes: a lower nonempty pattern with s0, and a rank of q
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
        # drop what no larger prime can take within the range: need' >= nq + 2s (or nq + 1 for s = 0)
        low = {s: c for s, c in low.items() if (nq + 2 * s if s >= 1 else nq + 1) <= rmax}
    return tally

def dec(fr, places):
    neg = fr < 0
    if neg: fr = -fr
    n = fr.numerator * 10 ** places // fr.denominator
    s = str(n).rjust(places + 1, '0')
    return ('-' if neg else '') + s[:-places] + '.' + s[-places:]

def main():
    import time
    t0 = time.time()
    T = walk(RMAX)
    t1 = time.time()
    # by kappa+: list of (need, count)
    byk = {}
    for (k, need), c in T.items():
        assert k < need <= 2 * k - 3, (k, need)
        byk.setdefault(k, []).append((need, c))
    for k in byk:
        byk[k].sort()
    nkeys = len(T)
    del T
    ks = sorted(byk)
    ptr = {k: 0 for k in ks}
    cum = {k: 0 for k in ks}
    M = {}
    for i in range(1, RMAX + 1, 2):
        M[i] = comb(i, i // 2)
    U = {}
    npat = {}
    tot = 0
    for r in range(5, RMAX + 1, 2):
        u = 0
        for k in ks:
            if k >= r:
                break
            lst = byk[k]; p = ptr[k]
            while p < len(lst) and lst[p][0] <= r:
                cum[k] += lst[p][1]; tot += lst[p][1]; p += 1
            ptr[k] = p
            c = cum[k]
            if c:
                i = r - 2 * k + 2
                if i >= 1:
                    u += c * M[i] << (k - 1)
                else:
                    u += c << (r - k)
        U[r] = u
        npat[r] = tot
    t2 = time.time()
    print('RMAX %d: keys (kappa+, need) %d; patterns with need <= RMAX: %d digits; seconds: walk %.1f, sums %.1f' % (RMAX, nkeys, len(str(tot)), t1 - t0, t2 - t1))
    # --- R's printed lists (typed from R's Statement 3)
    RU = [2, 10, 36, 130, 494, 1780, 6370, 23750, 88876, 330946, 1241204, 4664560, 17713138, 67629926, 259283380, 996494992, 3844076506, 14857376820]
    RN = [1, 2, 3, 4, 9, 17, 18, 39, 75, 81, 158, 177, 197, 400, 679, 767, 941, 1679]
    eqU = sum(1 for i, m in enumerate(range(5, 41, 2)) if U[m] == RU[i])
    eqN = sum(1 for i, m in enumerate(range(5, 41, 2)) if npat[m] == RN[i])
    print('R\'s U(5..39): equal in %d of %d; R\'s counts of patterns: equal in %d of %d' % (eqU, len(RU), eqN, len(RN)))
    print('U(41), U(43), U(45) =', U[41], U[43], U[45], '; the text\'s: ', (U[41], U[43], U[45]) == (57576759682, 223575731366, 869751584036))
    # --- the author's table
    same = diff = 0
    with open(AUTH, encoding='utf-8') as f:
        next(f)
        for line in f:
            a = line.split('\t')
            r = int(a[0])
            if r > RMAX: break
            if int(a[2]) == U[r] and int(a[1]) == npat[r]: same += 1
            else: diff += 1
    print('the author\'s table u_l1-10001.tsv, odd r from 5 to %d: U(r) and count of patterns equal in %d rows, different in %d' % (RMAX, same, diff))
    # --- the shares
    sh = {r: Fr(U[r], M[r]) for r in U}
    c0 = Fr(190110, 10 ** 6)
    Wlo = Fr(19010911599666602644, 10 ** 20)      # below W (wts_a.out)
    Wup = Fr(19010911599666602645, 10 ** 20)      # above W
    rises = [r for r in range(7, RMAX + 1, 2) if sh[r] > sh[r - 2]]
    D = {r: r * (sh[r] - c0) for r in sh}
    Drises = [r for r in range(7, RMAX + 1, 2) if D[r] > D[r - 2]]
    print('odd r in 7..%d with U/M larger than at r - 2: %s' % (RMAX, rises))
    print('odd r in 7..%d with r(U/M - 0.190110) larger than at r - 2: %s' % (RMAX, Drises))
    DW = {r: r * (sh[r] - Wup) for r in sh}
    print('odd r in 7..%d with r(U/M - W) larger than at r - 2: %s' % (RMAX, [r for r in range(7, RMAX + 1, 2) if DW[r] > DW[r - 2]]))
    for r in (5, 7, 9, 11, 13, 25, 39, 99, 199, 201, 401, 601, 801, 1001, 2001, 3801):
        if r in sh:
            print('  r = %d: U/M = %s (cut off), r(U/M - 0.190110) = %s, r(U/M - W) = %s' % (r, dec(sh[r], 9), dec(D[r], 7), dec(DW[r], 7)))
    rr = [r for r in range(25, 200, 2)]
    m = max(rr, key=lambda r: D[r]); print('largest r(U/M - 0.190110) on 25..199: %s at %d' % (dec(D[m], 7), m))
    E = {r: r * r * (sh[r] - c0 - Fr(8, 10) / r) for r in rr}
    m = max(rr, key=lambda r: E[r]); print('largest r^2 (U/M - 0.190110 - 0.80/r) on 25..199: %s at %d' % (dec(E[m], 5), m))
    rr2 = [r for r in range(201, RMAX + 1, 2)]
    if rr2:
        m = max(rr2, key=lambda r: D[r]); print('largest r(U/M - 0.190110) on 201..%d: %s at %d' % (RMAX, dec(D[m], 7), m))
    # --- Statement 6 on 201..RMAX
    Ctab = {201: '0.8219350', 251: '0.8159810', 301: '0.8120854', 401: '0.8072951', 601: '0.8025896', 801: '0.8002675',
            1001: '0.7988839', 2001: '0.7961378', 3001: '0.7952286', 3601: '0.7949262', 3801: '0.7948467', 4001: '0.7947751'}
    def test(name, lo, f, upper=True):
        fails = []; least = None
        for r in range(lo, RMAX + 1, 2):
            room = f(r) - sh[r] if upper else sh[r] - f(r)
            if room < 0: fails.append(r)
            if least is None or room < least[0]: least = (room, r)
        n = len(range(lo, RMAX + 1, 2))
        if n:
            print('%s: odd r from %d to %d: fails at %d of %d %s; least room %.3e at %d' % (name, lo, RMAX, len(fails), n, fails[:12], float(least[0]), least[1]))
        return fails
    test('(ii) 0.190110 + 0.85/r', 201, lambda r: c0 + Fr(85, 100) / r)
    test('(ii) 0.190110 + 0.822/r', 201, lambda r: c0 + Fr(822, 1000) / r)
    for r0, tx in Ctab.items():
        if r0 <= RMAX:
            test('(i) W + C(%d)/r, W taken from below' % r0, r0, lambda r: Wlo + Fr(tx) / r)
    test('(iii) 0.1901091160 + 0.79342/r + 6.59/r^2', 201, lambda r: Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r))
    test('(iv) lower 0.1901091159 + 0.79341/(r+2)', 201, lambda r: Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2), upper=False)
    test('(iv) lower, from 199', 199, lambda r: Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2), upper=False)
    # least constant in the planner's form on the range
    print('201 (U(201)/M(201) - 0.190110) = %s ; is 0.190110 + 0.8197/r >= U/M on 201..%d:' % (dec(D[201], 9), RMAX))
    test('    0.190110 + 0.8197/r', 201, lambda r: c0 + Fr(8197, 10000) / r)
    test('    0.190110 + 0.8196/r (should fail at 201)', 201, lambda r: c0 + Fr(8196, 10000) / r)
    # --- Statement 7
    test('7 (a) 0.190110 + 1.2143/r', 25, lambda r: c0 + Fr(12143, 10000) / r)
    test('7 (a) 0.190110 + 0.80/r + 10.4/r^2', 25, lambda r: c0 + Fr(8, 10) / r + Fr(104, 10) / (r * r))
    for r0, c in ((39, '0.9928'), (51, '0.9246'), (75, '0.8727'), (101, '0.8494'), (151, '0.8292')):
        test('7 (b) from %d: 0.190110 + %s/r' % (r0, c), r0, lambda r: c0 + Fr(c) / r)
        # is the constant the next fourth place of the value at r0 ?
        print('     r0 (U/M - 0.190110) at %d = %s' % (r0, dec(D[r0], 7)))
    for r0, c in ((25, '1.8569'), (39, '1.0382'), (51, '0.9379'), (75, '0.8793'), (101, '0.8540'), (151, '0.8322')):
        test('7 (c) from %d: W + %s/r (W from below)' % (r0, c), r0, lambda r: Wlo + Fr(c) / r)
    # 7 (d): below 25
    f1 = [r for r in range(5, 25, 2) if sh[r] > c0 + Fr(12143, 10000) / r]
    f2 = [r for r in range(5, 25, 2) if sh[r] > c0 + Fr(8, 10) / r + Fr(104, 10) / (r * r)]
    print('7 (d): 0.190110 + 1.2143/r false at r =', f1, '; 0.190110 + 0.80/r + 10.4/r^2 false at r =', f2)
    print('       U(13)/M(13) = %s, 0.190110 + 1.2143/13 = %s' % (dec(sh[13], 6), dec(c0 + Fr(12143, 10000) / 13, 6)))
    # the term of the pattern 5
    def term5(r):
        i = r - 6
        cs = Fr(M[i], 2 ** i) if i >= 1 else Fr(1, 2)
        return Fr(1, 8) * cs / Fr(M[r], 2 ** r)
    print('the term of the pattern 5 at r = 5, 7, 9, 201:', ', '.join(dec(term5(r), 6) for r in (5, 7, 9, 201)))
    # (1/2)/c_r
    for r in (201,):
        print('(1/2)/c_%d = %s' % (r, dec(Fr(1, 2) / Fr(M[r], 2 ** r), 4)))
    # (vi): the window by the weights (w from wts_a.py)
    w = {}
    for line in open('w_a.txt'):
        k, c = line.split(); w[int(k)] = int(c)
    def g(h): return Fr(comb(2 * h, h), 4 ** h)
    for r in (801, 1001, 2001):
        if r <= RMAX:
            h = (r + 1) // 2
            u400 = sum(Fr(w[k], 2 ** (k - 1)) * g(h - k + 1) for k in range(4, 401)) / g(h)
            d = sh[r] - u400
            # 5.7e-40 sqrt(r+2): compare squares
            print('(vi) at %d: U/M - u_400 = %.3e, >= 0: %s, below 5.7e-40 sqrt(r+2): %s' % (r, float(d), d >= 0, d * d < Fr(57, 10 ** 41) ** 2 * (r + 2)))
    # Step 0's enlarged sum against U/M (what dropping need <= r costs): at 25, 51, 101, 201
    for r in (25, 51, 101, 201):
        h = (r + 1) // 2
        tot = sum(Fr(w[k], 2 ** (k - 1)) * g(max(1, h - k + 1)) for k in range(4, 401)) / g(h)
        print('the sum over all patterns with kappa+ <= 400 less U/M at %d: %.3e' % (r, float(tot - sh[r])))

main()
