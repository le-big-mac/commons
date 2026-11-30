"""R14b: nine pairs.  B = two copies of D, D nine elements of Z_n.  A signing of B gives c in {-1,0,1}^9 (a pair with
equal signs: +-1; with opposite signs: 0, in two ways), and it is bad at d iff sum c_i zeta^(d_i) = 0.  So the number
of bad signings outside "sum 0" is the sum of 2^(zeros of c) over the c with sum c != 0 that vanish at some d | n.
Exact (lib18's vectors; a random functional as a screen, then the whole vector).
Annealing over D with first split (7,1,1) at level 1 of 3 held (so B has (14,2,2)).
usage: pairs9.py SEED SECONDS q1,q2,...  [start: 'rand' or a list d1,...,d9]"""
import sys, time, random, itertools
import numpy as np
import lib18
A3 = np.array(list(itertools.product((-1, 0, 1), repeat=9)), dtype=np.int64)
A3 = A3[A3.sum(axis=1) != 0]
W3 = (2 ** (A3 == 0).sum(axis=1)).astype(np.int64)
_rng = np.random.default_rng(7)
def count9(D, n, divs=None):
    """bad signings outside sum 0 of the eighteen elements D + D"""
    bad = np.zeros(len(A3), bool)
    for d in (divs or lib18.divisors(n)):
        if d == 1: continue
        V = lib18.elem_vecs(D, d)
        v = _rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
        h = A3 @ (V @ v)
        cand = np.nonzero((h == 0) & ~bad)[0]
        if len(cand):
            ok = ~np.any(A3[cand] @ V != 0, axis=1)
            bad[cand[ok]] = True
    return int(W3[bad].sum())
def crt_maker(qs):
    n = 1
    for q in qs: n *= q
    us = [(n // q) * pow(n // q, -1, q) for q in qs]
    return n, (lambda comp: sum(u * r for u, r in zip(us, comp)) % n)
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); qs = [int(x) for x in sys.argv[3].split(',')]
    rng = random.Random(seed); n, crt = crt_maker(qs); divs = lib18.divisors(n)
    assert qs[0] % 3 == 0
    def rand_start():
        comps = []
        for i in range(9):
            r3 = 0 if i < 7 else i - 6
            c = [r3 + 3 * rng.randrange(qs[0] // 3)] + [rng.randrange(q) for q in qs[1:]]
            comps.append(c)
        return comps
    def from_list(L):
        comps = [[x % q for q in qs] for x in L]
        comps.sort(key=lambda c: c[0] % 3)
        assert [c[0] % 3 for c in comps] == [0] * 7 + [1, 2], comps
        return comps
    t0 = time.time(); best = (0, None); k = 0; starts = 0; hist = {}
    start_arg = sys.argv[4] if len(sys.argv) > 4 else 'rand'
    while time.time() - t0 < secs:
        starts += 1
        comps = rand_start() if start_arg == 'rand' else from_list([int(x) for x in start_arg.split(',')])
        if start_arg != 'rand':
            for _ in range(rng.randrange(0, 4)):
                i = rng.randrange(9); j = rng.randrange(len(qs))
                comps[i][j] = (comps[i][j] % 3 + 3 * rng.randrange(qs[0] // 3)) if j == 0 else rng.randrange(qs[j])
        cur = count9([crt(c) for c in comps], n, divs); k += 1
        T = 60.0; stall = 0; steps = 0; assert cur <= 8974, (cur, comps)
        while time.time() - t0 < secs and steps < 6000:
            i = rng.randrange(9); j = rng.randrange(len(qs)); old = comps[i][j]
            if rng.random() < 0.5:
                new = (old % 3 + 3 * rng.randrange(qs[0] // 3)) if j == 0 else rng.randrange(qs[j])
            else:
                i2 = rng.randrange(9); new = comps[i2][j]
                if j == 0: new = old % 3 + 3 * (new // 3)
            if new == old: continue
            comps[i][j] = new
            c = count9([crt(x) for x in comps], n, divs); k += 1; steps += 1; assert c <= 8974, (c, comps)   # Theorem 2: nine pairs satisfy (K)
            if c >= cur or rng.random() < np.exp((c - cur) / T):
                if c > cur: stall = 0
                cur = c
                if c > best[0]:
                    best = (c, [crt(x) for x in comps]); print('%.0f s: new best %d (with 48620: %d): %s' % (time.time() - t0, c, c + 48620, sorted(best[1])), flush=True)
            else:
                comps[i][j] = old
            stall += 1; T = max(1.0, T * 0.9992)
        hist[cur] = hist.get(cur, 0) + 1
    print('seed %d moduli %s (n = %d): starts %d, counts %d, seconds %.0f' % (seed, qs, n, starts, k, time.time() - t0))
    print('ends of starts (outside sum 0): %s' % sorted(hist.items(), reverse=True)[:12])
    B = sorted(best[1] * 2)
    print('BEST outside sum 0: %d; bad signings %d; B on Z_%d: %s; recount by lib18.count: %d' % (best[0], best[0] + 48620, n, B, lib18.count(B, n)))
