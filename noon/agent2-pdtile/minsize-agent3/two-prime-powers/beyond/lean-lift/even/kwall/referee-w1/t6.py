"""Referee's test of Theorem 6 of kwall/w1/result.md by exact counts over ALL signings (own program).
For a multiset B on Z_M: flat at d  <=>  sum eps_b X^(b mod d) = 0 modulo Phi_d over the integers.
Half of the signings are enumerated (first sign +); every event here is invariant under eps -> -eps.
usage: t6.py KIND N COUNT SEED"""
import sys, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-w1/abcd')
import numpy as np
from fractions import Fraction as Fr
from math import comb
import dlib
import rules
rules.run(22, quiet=True)

def pfac(M):
    f = {}; d = 3
    while M > 1:
        while M % d == 0: f[d] = f.get(d, 0) + 1; M //= d
        d += 2
    return f

_RT = {}
def rt(d):
    if d not in _RT: _RT[d] = dlib.redtable(d).astype(np.int64)
    return _RT[d]

def flats(M, B, rng):
    """dict d -> bool array over the 2^(n-1) signings with first sign +; and sigma array"""
    n = len(B); B = np.array(B) % M
    half = 2 ** (n - 1)
    bits = None
    out = {}
    def dbl(w):
        v = np.array([w[0]], dtype=np.int64)
        for k in range(1, n):
            v = np.concatenate([v + w[k], v - w[k]])
        return v
    sigma = dbl(np.ones(n, dtype=np.int64))
    for d in dlib.divisors(M):
        W = rt(d)[B % d]                                   # n x phi(d)
        g = np.array([rng.randrange(1, 2 ** 20) for _ in range(W.shape[1])], dtype=np.int64)
        v = dbl(W @ g)
        cand = np.nonzero(v == 0)[0]
        fl = np.zeros(half, dtype=bool)
        if len(cand):
            # bit j of the index (j = 0 .. n-2) set  <=>  sign of element n-1-j ... recover by the same doubling order
            # doubling: element k (k = 1..n-1) takes the index bit of weight 2^(k-1): upper half = minus
            E = 1 - 2 * ((cand[:, None] >> np.arange(n - 1)[None, :]) & 1)       # len x (n-1), element k = column k-1
            full = W[0][None, :] + E @ W[1:]
            fl[cand[(full == 0).all(axis=1)]] = True
        out[d] = fl
    assert (out[1] == (sigma == 0)).all()
    return out, sigma

def lpf(d):
    p = 1; q = 3
    while d > 1:
        while d % q == 0: d //= q; p = q
        q += 2
    return p
def vq(d, q):
    k = 0
    while d % q == 0: d //= q; k += 1
    return k

STAT = dict(multisets=0, live_levels=0, live_pos=0, deep_levels=0, deep_pos=0, full_groups=0, nosingle_groups=0,
            two_primes_live=0, two_primes_pos=0, levels3=0, fail=0)
MAXR = {}
def check(M, B, rng, tag=''):
    n = len(B); half = 2 ** (n - 1); den = half
    fl, sigma = flats(M, B, rng)
    ns0 = sigma != 0
    anyf = np.zeros(half, bool)
    for d in fl: anyf |= fl[d]
    xbar = Fr(int((anyf & ns0).sum()), den)
    three = np.zeros(half, bool)
    for d in fl:
        if d > 1 and lpf(d) == 3: three |= fl[d]
    x3 = Fr(int((three & ns0).sum()), den)
    fails = []
    if x3 > rules.xi(n): fails.append(('xi*', x3, rules.xi(n)))
    if n % 2 == 0 and n >= 10 and xbar > rules.XBAR[n]: fails.append(('xbar*', xbar, rules.XBAR[n]))
    total = x3
    cover = three.copy()
    npos_primes = 0; nlive_primes = 0
    info = []
    for q, e in pfac(M).items():
        if q < 5: continue
        live = []
        for i in range(1, e + 1):
            L = np.zeros(half, bool)
            for d in fl:
                if lpf(d) == q and vq(d, q) == i: L |= fl[d]
            groups = {}
            for b in B: groups.setdefault(b % q ** (i - 1), []).append(b)
            fulls = []
            for key, G in groups.items():
                sub = {}
                for b in G: sub[b % q ** i] = sub.get(b % q ** i, 0) + 1
                if len(sub) == q: fulls.append(tuple(sorted(sub.values(), reverse=True)))
            pL = Fr(int(L.sum()), den); pLs = Fr(int((L & ns0).sum()), den)
            if not fulls:
                continue                      # not live: Lemma P does not need this level (step-down)
            live.append((i, pL, pLs, fulls))
            cover |= L
        if live: nlive_primes += 1
        if len(live) >= 3: STAT['levels3'] += 1
        pos = False
        for j, (i, pL, pLs, fulls) in enumerate(live):
            STAT['live_levels'] += 1
            if pL > 0: STAT['live_pos'] += 1; pos = True
            best_sig = None
            for sizes in fulls:
                STAT['full_groups'] += 1
                if min(sizes) >= 2: STAT['nosingle_groups'] += 1
                R = n - sum(sizes)
                bR = rules.bb(R)
                lam_s = rules.phi(q, sizes, R, True)[0] * bR
                lam_n = rules.phi(q, sizes, R, False)[0] * bR
                rule = rules.phi(q, sizes, R, True)[1]
                if pLs > lam_s: fails.append(('lambda with sigma', q, i, sizes, R, pLs, lam_s))
                if pL > lam_n: fails.append(('lambda without sigma', q, i, sizes, R, pL, lam_n))
                key = (q, rule, min(sizes) >= 2)
                if lam_s > 0:
                    ratio = pLs / lam_s
                    if key not in MAXR or ratio > MAXR[key][0]: MAXR[key] = (ratio, pLs, lam_s, sizes, R, n)
                best_sig = lam_s if best_sig is None else min(best_sig, lam_s)
            if j == 0:
                total += best_sig
            else:
                STAT['deep_levels'] += 1
                if pL > 0: STAT['deep_pos'] += 1
                dbound = Fr(1, 2 ** (q - 1)) * rules.top(q, n - 2 * (q - 1))[0]
                if pL > dbound: fails.append(('deep', q, i, pL, dbound))
                key = (q, 'deep', None)
                if dbound > 0:
                    ratio = pL / dbound
                    if key not in MAXR or ratio > MAXR[key][0]: MAXR[key] = (ratio, pL, dbound, fulls[0], None, n)
                total += dbound
            info.append((q, i, str(pL), str(pLs)))
        if pos: npos_primes += 1
    if xbar > total: fails.append(('union', xbar, total))
    if (anyf & ns0 & ~cover).any(): fails.append(('Lemma P cover', int((anyf & ns0 & ~cover).sum())))
    if nlive_primes >= 2: STAT['two_primes_live'] += 1
    if npos_primes >= 2: STAT['two_primes_pos'] += 1
    STAT['multisets'] += 1
    if fails:
        STAT['fail'] += 1
        print('FAILURE', tag, M, sorted(B), fails); sys.stdout.flush()
    return xbar, x3, info

def crt(res, mods):
    M = 1
    for m in mods: M *= m
    x = 0
    for r, m in zip(res, mods):
        Mi = M // m
        x += r * Mi * pow(Mi, -1, m)
    return x % M

def make(kind, n, rng):
    """returns (M, B)"""
    if kind == 'ns5':        # full group of 5, no single element, subclasses of two to four (five), x-free or 3-tree
        while True:
            sizes = [rng.choice([2, 3, 3, 4, 4, 5]) for _ in range(5)]
            if sum(sizes) <= n and (n - sum(sizes)) != 1 and n - sum(sizes) <= 4: break
        t = rng.choice([1, 3, 9, 9])
        M = 5 * t
        pool = rng.choice([[0], [0], list(range(min(t, 3))), [0, t // 3] if t > 1 else [0], list(range(t))])
        B = []
        for cl, r in enumerate(sizes):
            for _ in range(r): B.append(crt([cl, rng.choice(pool)], [5, t]))
        # the outside: none here (all of B is one group at level 1); extra elements go into subclasses
        while len(B) < n: B.append(crt([rng.randrange(5), rng.choice(pool)], [5, t]))
        return M, B
    if kind == 'ns7':        # full group of 7 without single elements, subclasses of two, three or four
        while True:
            sizes = [rng.choice([2, 2, 3, 3, 4]) for _ in range(7)]
            if sum(sizes) == n: break
        t = rng.choice([1, 1, 3, 5, 9, 15])
        M = 7 * t
        pool = rng.choice([[0], [0], list(range(min(t, 3))), list(range(t)), [0, 1]])
        pool = [p % t for p in pool]
        B = []
        for cl, r in enumerate(sizes):
            for _ in range(r): B.append(crt([cl, rng.choice(pool)], [7, t]))
        return M, B
    if kind == 'sing5':      # full group of 5 with single elements and a heavy subclass shaped for powers of 3; R >= 0
        k = rng.choice([3, 4, 4])
        R = rng.choice([0, 0, 0, 2, 4])
        t = rng.choice([3, 9, 9, 27])
        M = 5 * t if R == 0 else 25 * t
        heavy = n - R - k if k == 4 else n - R - k - 2
        B = []
        b0 = rng.randrange(t)
        for cl in range(1, k + 1): B.append(crt([cl, b0], [5, t]))
        if k == 3:
            for _ in range(2): B.append(crt([4, (b0 + rng.choice([0, 0, t // 3, 2 * t // 3])) % t], [5, t]))
        style = rng.choice(['A', 'A', 'rand3', 'few'])
        for j in range(heavy):
            if style == 'A':
                r = b0 if j < heavy - 2 else (b0 + (j - heavy + 3) * (t // 3)) % t if rng.random() < .8 else rng.randrange(t)
            elif style == 'rand3': r = (b0 + rng.randrange(3) * (t // 3)) % t
            else: r = rng.choice([b0, b0, (b0 + 1) % t, (b0 + t // 3) % t])
            B.append(crt([0, r], [5, t]))
        if R:
            # the outside: another group at level 1 does not exist (level 1 has one group), so use level 2: put G in class 0 mod 5... simpler: outside = equal pairs in another class modulo 5 at level 2
            B = [crt([5 * (b % 5), b % t], [25, t]) for b in B]          # G becomes a group at level 2 inside class 0 mod 5
            for _ in range(R // 2):
                c1 = rng.randrange(1, 5); r = rng.randrange(t); e = crt([c1 + 5 * rng.randrange(5), r], [25, t])
                B += [e, e]
        return M, B
    if kind == 'deep2':      # two live levels of 5 on Z_(25 t): C_1..C_4 pairs of equal elements, C_0 a full group at level 2
        t = rng.choice([1, 3, 9])
        M = 25 * t
        B = []
        extra = n - 8
        r0 = rng.randrange(t)
        for c1 in range(1, 5):
            e = crt([c1 + 5 * rng.randrange(5), rng.randrange(t)], [25, t]); B += [e, e]
        sizes = [1] * 5
        for _ in range(extra - 5): sizes[rng.choice([0, 0, 1, 2, 3, 4])] += 1
        for c2, r in enumerate(sizes):
            for _ in range(r): B.append(crt([5 * c2, (r0 + rng.choice([0, 0, 0, t // 3 if t > 1 else 0])) % t], [25, t]))
        return M, B
    if kind == 'deep3':      # three live levels of 5 on Z_(125 t)
        t = rng.choice([1, 3])
        M = 125 * t
        B = []
        r0 = rng.randrange(t)
        for c1 in range(1, 5):
            e = crt([c1 + 5 * rng.randrange(25), rng.randrange(t)], [125, t]); B += [e, e]
        for c2 in range(1, 5):
            e = crt([5 * c2 + 25 * rng.randrange(5), rng.randrange(t)], [125, t]); B += [e, e]
        extra = n - 16
        sizes = [1] * 5
        for _ in range(extra - 5): sizes[rng.choice([0, 0, 1, 2, 3, 4])] += 1
        for c3, r in enumerate(sizes):
            for _ in range(r): B.append(crt([25 * c3, r0], [125, t]))
        return M, B
    if kind == 'two':        # 5 and 7 live at once on Z_35, Z_105, Z_315
        t = rng.choice([1, 3, 3, 9])
        M = 35 * t
        style = rng.choice(['grid', 'grid', 'rand'])
        B = []
        if style == 'grid':
            # a product-like set: residues mod 5 and mod 7 arranged so that slices can be equal
            A5 = list(range(5)); A7 = list(range(7))
            for j in range(n):
                a = j % 5 if j < 10 else rng.randrange(5)
                b = j % 7 if j < 14 else rng.randrange(7)
                B.append(crt([a, b, rng.choice([0, 0, 0, rng.randrange(t)])], [5, 7, t]))
        else:
            for j in range(n):
                B.append(crt([j % 5, (j * 3) % 7 if j < 7 else rng.randrange(7), rng.randrange(min(t, 3))], [5, 7, t]))
        return M, B
    if kind == 'tree3':      # heavy in the tree of 3 and a full group of 5 or 7 with single elements
        q = rng.choice([5, 7])
        t = rng.choice([9, 27])
        M = q * t
        B = []
        b0 = rng.randrange(t)
        for cl in range(1, q): B.append(crt([cl, b0], [q, t]))
        heavy = n - (q - 1)
        # the heavy subclass: shape (m-2, 1, 1) or (r, 2, 2) around b0 modulo 3
        for j in range(heavy):
            r = rng.choice([b0] * 5 + [(b0 + t // 3) % t, (b0 + 2 * t // 3) % t, (b0 + t // 9) % t])
            B.append(crt([0, r], [q, t]))
        return M, B
    raise ValueError(kind)

if __name__ == '__main__':
    kind, n, count, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    best = (Fr(0), None)
    npos = 0
    for it in range(count):
        M, B = make(kind, n, rng)
        assert len(B) == n, (kind, n, len(B))
        xbar, x3, info = check(M, B, rng, kind)
        if xbar > 0: npos += 1
        if xbar > best[0]: best = (xbar, (M, sorted(B), str(x3), info))
    print('kind %s  n = %d  multisets %d  xbar > 0 in %d  largest xbar = %s = %.6f (bound xbar* = %s = %.6f) at %s' % (
        kind, n, STAT['multisets'], npos, best[0], float(best[0]), rules.XBAR.get(n), float(rules.XBAR.get(n, 0)), best[1]))
    print('  counts:', STAT)
    for key in sorted(MAXR, key=str):
        r = MAXR[key]
        print('  largest P/bound for (q, rule, no single) = %s: %.4f  (P = %s, bound = %s, sizes %s, R = %s, n = %s)' % (key, float(r[0]), r[1], r[2], r[3], r[4], r[5]))
    print('DONE failures = %d' % STAT['fail'])
