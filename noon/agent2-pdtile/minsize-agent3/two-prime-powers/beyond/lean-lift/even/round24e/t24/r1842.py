"""T24: the row (18,4,2).  Every count exact, from the definition (fast24).
usage: r1842.py named                 the best multiset of pairs known (Z_8505) with the pieces of Lemma R1842 and Remark R1842'
       r1842.py scan MOD KIND         complete scan of one neighbourhood of that multiset lifted to Z_MOD (MOD = 42525: a second
                                      level of 5; 59535: a second level of 7; 93555: with 11).  KIND single: one pair is replaced
                                      by two single elements, one of them moved in one digit of one prime (the first digit of 3
                                      held); KIND pair: one whole pair moved in one digit.
       r1842.py seed SEED SECONDS [MOD]  a climb from W18's class of eighteen with |Z(C)| = 8468 (single elements at 5), tripled,
                                      with a class of four and a class of two added; moves of single elements.
ASSERTED for EVERY multiset counted (function check): first split (18,4,2); Lemma T and (R0); |E| = 350064, E inside II;
|S'| <= 4a + 6b <= 13068 with a, b the signings of N'(X u Z) with equal, opposite signs on Z (counted exactly on the twenty
elements), a + b <= 2178, and b <= 2 |N'(X)| <= 1088 if the two elements of Z are congruent modulo the part of n prime to 3;
|III \\ F_0| <= 12 O(X) <= 107808 (O(X) the bad signings of X outside F_0, counted on X); |III \\ (F_0 u N'(B))| <= 12 |Z(X)| <= 101616
(Z(X) counted on X from W18's definition); |N'(B)| <= 30928; the whole at most 501868, and at most 495676."""
import sys, time, random
import numpy as np
import fast24, lib24t, tlib24
BEST = sorted(x for x in [1, 1, 747, 978, 3975, 4376, 4890, 5028, 5355, 5589, 5889, 8022] for _ in (0, 1))
C8468 = [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315]
def c2(x): return 2 * int(x.sum())
def zset(X, n):
    """|Z(X)| by W18's definition: bad at some 3^j e (j >= 1, 3 does not divide e) and at no divisor of this e (1 included); and O(X), |N'(X)|"""
    bs = {d: fast24.bad_set(X, d) for d in lib24t.divisors(n)}; Zs = np.zeros(len(bs[1]), dtype=bool); allbad = np.zeros(len(bs[1]), dtype=bool); N = np.zeros(len(bs[1]), dtype=bool)
    for d in bs:
        allbad |= bs[d]
        if d % 3: N |= bs[d]; continue
        e = d
        while e % 3 == 0: e //= 3
        low = np.zeros(len(bs[1]), dtype=bool)
        for e2 in lib24t.divisors(e): low |= bs[e2]
        Zs |= bs[d] & ~low
    return c2(Zs), c2(allbad & ~bs[1]), c2(N & ~bs[1])
_memo = {}
def check(B, n, full=True):
    p = fast24.pieces(B, n, want_sets=full); parts = p['parts']
    assert p['split'] == (18, 4, 2) and p['lemmaT'] and p['R0'] and p['E'] == 350064 and p['EinII'] and p['Np'] <= 30928, (B, n, p['split'])
    out = p['bad'] - p['F0']; assert out <= 501868 and out <= 495676 and p['IIrest'] <= 13068 and p['IIIF'] <= 107808 and p['IIIo'] <= 101616, (B, n, p)
    if full:
        X = [B[i] for i in parts[0]]; Zc = [B[i] for i in parts[2]]; A = X + Zc
        key = (tuple(sorted(X)), n)
        if key not in _memo: _memo[key] = zset(X, n)
        zX, oX, nX = _memo[key]
        pa = fast24.pieces(A, n, want_sets=True); s = pa['sets']; z1, z2 = [list(q) for q in pa['parts'] if len(q) == 1] if len(pa['parts']) == 3 else (None, None)
        # signs on the two elements of Z inside A (the last two elements of A)
        m = len(A); cs = fast24.class_sums([[m - 2], [m - 1]], m); eqs = cs[0] == cs[1]
        a_ = c2(s['Np'] & eqs); b_ = c2(s['Np'] & ~eqs); n3 = n
        while n3 % 3 == 0: n3 //= 3
        assert a_ + b_ == pa['Np'] <= 2178 and p['IIrest'] <= 4 * a_ + 6 * b_ <= 13068, (B, n, a_, b_, p['IIrest'])
        if (Zc[0] - Zc[1]) % n3 == 0: assert b_ <= 2 * nX <= 1088 and p['IIrest'] <= 10888, (B, n, b_, nX)
        assert zX <= 8468 and oX <= 8984 and p['IIIF'] <= 12 * oX and p['IIIo'] <= 12 * zX, (B, n, zX, oX, p['IIIF'], p['IIIo'])
        p.update(a=a_, b=b_, zX=zX, oX=oX, nX=nX); del p['sets']
    return p
def show(B, n, p):
    return 'Z_%d: %d bad signings = 2704156 + E %d + S\' %d (4a + 6b = %d with a = %d, b = %d) + III outside F_0 %d (outside N\' too: %d; 12 |Z(X)| = %d, 12 O(X) = %d) + N\' %d [the pieces overlap by %d]; classes modulo 5: %s, modulo 7: %s; %s' % (
        n, p['bad'], p['E'], p['IIrest'], 4 * p['a'] + 6 * p['b'], p['a'], p['b'], p['IIIF'], p['IIIo'], 12 * p['zX'], 12 * p['oX'], p['Np'], p['F0'] + p['E'] + p['IIrest'] + p['IIIF'] + p['Np'] - p['bad'],
        lib24t.classes(B, 5), lib24t.classes(B, 7), sorted(B))
def lift(B, n, n0=8505):
    """the multiset on Z_n0 lifted to Z_n (n0 | n): the new digits are 0 (x mod p^(k+1) = x mod p^k) and x = 0 modulo a new prime"""
    out = []
    for x in B:
        res = []
        for p_, q in lib24t.ppfac(n):
            q0 = 1
            while n0 % (q0 * p_) == 0: q0 *= p_
            res.append((q, x % q0 if q0 > 1 else 0))
        out.append(tlib24.crt(res))
    return out
def digits_moves(x, n):
    """all y that differ from x in ONE digit of ONE prime (the first digit of 3 held)"""
    out = []
    for p_, q in lib24t.ppfac(n):
        k = 1; lev = 0
        while k < q:
            if not (p_ == 3 and lev == 0):
                for t in range(1, p_):
                    r = (x % q + t * k) % (k * p_) + (x % q) // (k * p_) * (k * p_)
                    r = (x % q) - ((x % q) // k % p_) * k + (((x % q) // k + t) % p_) * k
                    out.append(tlib24.crt([(qq, r if qq == q else x % qq) for pp, qq in lib24t.ppfac(n)]))
            k *= p_; lev += 1
    return out
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'named':
        p = check(BEST, 8505); print('the best multiset of pairs known in the row (18,4,2): ' + show(BEST, 8505, p)); assert p['bad'] == 3194388
        for n in (42525, 59535):
            B = lift(BEST, n); p = check(B, n); print('lifted: ' + show(B, n, p)); assert p['bad'] == 3194388
    elif what == 'scan':
        n = int(sys.argv[2]); kind = sys.argv[3]; B0 = lift(BEST, n); base = check(B0, n, full=False)['bad']; t0 = time.time(); nb = 0; best = (0, None); hist = {}
        vals = sorted(set(B0))
        for v in vals:
            idx = [i for i, x in enumerate(B0) if x == v]
            for y in digits_moves(v, n):
                B = list(B0)
                for i in (idx[:1] if kind == 'single' else idx[:2]): B[i] = y
                if fast24.split3(B, n)[1] != (18, 4, 2): continue
                p = check(B, n, full=False); nb += 1; hist[p['bad'] - base] = hist.get(p['bad'] - base, 0) + 1
                if p['bad'] > best[0]: best = (p['bad'], sorted(B))
        top = sorted(hist.items(), reverse=True)[:6]
        print('scan %s on Z_%d around the best multiset of pairs (%d): %d multisets in %.0f seconds, every one checked; the largest count %d (%+d) at %s; the largest differences with their numbers of multisets: %s' % (kind, n, base, nb, time.time() - t0, best[0], best[0] - base, best[1], top))
    elif what == 'seed':
        seed, secs = int(sys.argv[2]), float(sys.argv[3]); n = int(sys.argv[4]) if len(sys.argv) > 4 else 8505; rng = random.Random(seed); t0 = time.time(); nb = 0; best = (0, None)
        a = tlib24.v3(n); rest = [q for p_, q in lib24t.ppfac(n) if q % 3]; n3 = 3 ** a
        while time.time() - t0 < secs:
            # C tripled: 3c modulo 3^a (c on Z_405 = 81*5: its residue modulo 81 is kept, the top digit free), modulo 5 as c, modulo the other primes random from a palette
            pal = {q: rng.sample(range(q), rng.randint(2, min(q, 7))) for q in rest if q % 5}
            memo = {}
            def other(key, x5):
                if key not in memo: memo[key] = [(q, x5 % q if q % 5 == 0 else rng.choice(pal[q])) for q in rest]
                return memo[key]
            B = [tlib24.crt([(n3, (3 * c) % n3)] + other(('c', c if rng.random() < 0.8 else rng.random()), c)) for c in C8468]
            y3 = 1 + 3 * rng.randrange(n3 // 3); z3 = 2 + 3 * rng.randrange(n3 // 3)
            add5 = rng.choice([[1, 1, 1, 2, 3, 4], [0, 0, 1, 2, 3, 4]]); rng.shuffle(add5)
            for i in range(6):
                B.append(tlib24.crt([(n3, y3 if i < 4 else z3)] + [(q, (add5[i] + 5 * rng.randrange(q // 5)) % q if q % 5 == 0 else rng.choice(pal[q])) for q in rest]))
            if fast24.split3(B, n)[1] != (18, 4, 2): continue
            p = check(B, n, full=False); nb += 1; cur = p['bad']; stale = 0
            while stale < 60 and time.time() - t0 < secs:
                B2 = list(B); i = rng.randrange(24); q = rng.choice(rest + ([n3] if i >= 18 else []))
                if q == n3: y = tlib24.crt([(n3, (B2[i] % 3 + 3 * rng.randrange(n3 // 3)) % n3)] + [(qq, B2[i] % qq) for qq in rest])
                else: y = tlib24.crt([(qq, rng.randrange(q) if qq == q else B2[i] % qq) for pp, qq in lib24t.ppfac(n)])
                for jx in [jj for jj in range(24) if B[jj] == B[i]][:rng.choice([1, 2, 4])]: B2[jx] = y
                if q == n3 and rng.random() < 0.7:
                    for jx in (range(18, 22) if i < 22 else range(22, 24)): B2[jx] = tlib24.crt([(n3, y % n3)] + [(qq, B2[jx] % qq) for qq in rest])
                if fast24.split3(B2, n)[1] != (18, 4, 2): continue
                p2 = check(B2, n, full=False); nb += 1
                if p2['bad'] >= cur:
                    stale = 0 if p2['bad'] > cur else stale + 1; B, cur = B2, p2['bad']
                else: stale += 1
            if cur > best[0]: best = (cur, sorted(B))
        p = check(best[1], n); print('seed %d on Z_%d: climbs from W18\'s class with |Z(C)| = 8468, tripled, with a class of four and a class of two: %d multisets in %.0f seconds, every one checked; the largest: %s' % (seed, n, nb, time.time() - t0, show(best[1], n, p)))
