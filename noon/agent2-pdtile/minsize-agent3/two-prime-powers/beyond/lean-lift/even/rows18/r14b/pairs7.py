"""R14b: seven pairs and four free elements.  B = two copies of D (seven elements, all = 0 mod 3) with P = {p, p'}
(= 1 mod 3) and Q = {q, q'} (= 2 mod 3).  A signing gives c in {-1,0,1}^7 (weight 2^zeros) and four signs; it is bad
at d iff 2*sum c_i z^(d_i) + s1 z^p + s2 z^p' + s3 z^q + s4 z^q' = 0.  Exact count of the bad signings outside sum 0.
Annealing with the first split (14,2,2) held; MODE notK: only multisets in which P or Q is NOT congruent modulo the
part of n made of the primes 5, 7, 11, 13 (the case that Theorem 2 of my text leaves open); MODE free: no condition.
usage: pairs7.py SEED SECONDS q1,q2,... MODE"""
import sys, time, random, itertools
import numpy as np
import lib18
A7 = np.array([c + s for c in itertools.product((-1, 0, 1), repeat=7) for s in itertools.product((-1, 1), repeat=4)], dtype=np.int64)
W7 = (2 ** (A7[:, :7] == 0).sum(axis=1)).astype(np.int64)
keep = (2 * A7[:, :7].sum(axis=1) + A7[:, 7:].sum(axis=1)) != 0
A7 = A7[keep]; W7 = W7[keep]; A7s = A7.copy(); A7s[:, :7] *= 2
_rng = np.random.default_rng(11)
def count7(L, n, divs):
    """L = seven elements (each doubled) + p, p', q, q'; bad signings outside sum 0 of the eighteen elements"""
    bad = np.zeros(len(A7s), bool)
    for d in divs:
        if d == 1: continue
        V = lib18.elem_vecs(L, d)
        v = _rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
        cand = np.nonzero(((A7s @ (V @ v)) == 0) & ~bad)[0]
        if len(cand):
            ok = ~np.any(A7s[cand] @ V != 0, axis=1); bad[cand[ok]] = True
    return int(W7[bad].sum())
def full(L): return sorted(list(L[:7]) * 2 + list(L[7:]))
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); qs = [int(x) for x in sys.argv[3].split(',')]; mode = sys.argv[4]
    rng = random.Random(seed); n = 1
    for q in qs: n *= q
    us = [(n // q) * pow(n // q, -1, q) for q in qs]
    crt = lambda comp: sum(u * r for u, r in zip(us, comp)) % n
    divs = lib18.divisors(n); m0 = n // qs[0]
    assert qs[0] % 3 == 0 and all(q % 3 for q in qs[1:]) and all(any(q % p == 0 for p in (5, 7, 11, 13)) for q in qs[1:])
    def okK(comps):
        notK = any(comps[7][j] != comps[8][j] for j in range(1, len(qs))) or any(comps[9][j] != comps[10][j] for j in range(1, len(qs)))
        return notK if mode == 'notK' else ((comps[7][1] != comps[8][1] or comps[9][1] != comps[10][1]) if mode == 'not5' else True)   # not5: P or Q not congruent modulo the second prime power (5)
    def rand_start():
        while True:
            comps = [[(0 if i < 7 else 1 if i < 9 else 2) + 3 * rng.randrange(qs[0] // 3)] + [rng.randrange(q) for q in qs[1:]] for i in range(11)]
            if rng.random() < 0.7:          # start near pairs: p' = p and q' = q except one component
                comps[8] = list(comps[7]); comps[10] = list(comps[9])
                i = rng.choice([8, 10]); j = rng.randrange(1, len(qs)); comps[i][j] = (comps[i][j] + 1 + rng.randrange(qs[j] - 1)) % qs[j]
            if okK(comps): return comps
    t0 = time.time(); best = (0, None); k = 0; starts = 0; hist = {}
    while time.time() - t0 < secs:
        starts += 1; comps = rand_start()
        cur = count7([crt(c) for c in comps], n, divs); k += 1; T = 60.0; stall = 0; steps = 0
        while time.time() - t0 < secs and steps < 7000:
            i = rng.randrange(11); j = rng.randrange(len(qs)); old = comps[i][j]
            if rng.random() < 0.5: new = (old % 3 + 3 * rng.randrange(qs[0] // 3)) if j == 0 else rng.randrange(qs[j])
            else:
                new = comps[rng.randrange(11)][j]
                if j == 0: new = old % 3 + 3 * (new // 3)
            if new == old: continue
            comps[i][j] = new
            if not okK(comps): comps[i][j] = old; continue
            c = count7([crt(x) for x in comps], n, divs); k += 1
            if c >= cur or rng.random() < np.exp((c - cur) / T):
                if c > cur: stall = 0
                cur = c
                if c > best[0]:
                    best = (c, [crt(x) for x in comps]); print('%.0f s: new best %d (with 48620: %d): %s' % (time.time() - t0, c, c + 48620, full(best[1])), flush=True)
            else: comps[i][j] = old
            stall += 1; steps += 1; T = max(1.0, T * 0.9993)
        hist[cur] = hist.get(cur, 0) + 1
    print('seed %d moduli %s (n = %d) mode %s: starts %d, counts %d, seconds %.0f' % (seed, qs, n, mode, starts, k, time.time() - t0))
    print('ends of starts (outside sum 0): %s' % sorted(hist.items(), reverse=True)[:12])
    B = full(best[1])
    print('BEST outside sum 0: %d; bad signings %d; B on Z_%d: %s; recount by lib18.count: %d' % (best[0], best[0] + 48620, n, B, lib18.count(B, n)))
