r"""R10: a search for many bad signings with the first split (10,4,4) held, on moduli n = 3*m (m prime to 3), where III is empty and
Bad \ F_0 = E u S' u N' with |E| = 6960: so the count minus 55580 is |S' u N'|, which my Theorem R bounds by 654 (the row closes if
it is at most 656).  Annealing on the residues modulo the prime powers of m; every count exact (hash screen, then whole vector);
the best of every modulus is recounted at the end with lib18.count and with the third referee's counter rcount.Counter.
usage: srch10.py SEED SECONDS M1,M2,..."""
import sys, time, numpy as np
import lib18, rcount
from t_row import crt
A = lib18.signs(18); A64 = A.astype(np.int64)
RNG = None
def count(B, n, divs):
    tot = np.zeros(len(A), dtype=bool)
    for d in divs:
        if d == 1: tot |= (A64.sum(axis=1) == 0); continue
        V = lib18.elem_vecs(B, d); v = RNG.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
        h = A64 @ (V @ v); cand = np.nonzero(h == 0)[0]
        if len(cand): tot[cand[~np.any(A64[cand] @ V != 0, axis=1)]] = True
    return 2 * int(tot.sum())
CLS = [0] * 10 + [1] * 4 + [2] * 4
def elems(res, comps): return [crt([CLS[i]] + [r[i] for r in res], [3] + comps) for i in range(18)]
SEEDS5 = [  # columns (C, Y, Z) by class modulo 5: the best structures of the run over Z_15, and some neighbours
    [(0, 4, 4), (2, 0, 0), (2, 0, 0), (2, 0, 0), (4, 0, 0)], [(0, 2, 4), (2, 0, 0), (2, 0, 0), (2, 2, 0), (4, 0, 0)],
    [(0, 2, 2), (0, 2, 2), (2, 0, 0), (4, 0, 0), (4, 0, 0)], [(0, 2, 4), (2, 0, 0), (2, 0, 0), (2, 0, 0), (4, 2, 0)],
    [(2, 0, 0), (2, 0, 0), (2, 0, 0), (2, 0, 0), (2, 4, 4)], [(2, 0, 0), (2, 0, 0), (2, 0, 0), (2, 0, 4), (2, 4, 0)],
    [(2, 2, 0), (2, 2, 0), (2, 0, 2), (2, 0, 2), (2, 0, 0)], [(1, 3, 3), (2, 0, 0), (2, 0, 0), (2, 0, 0), (3, 1, 1)]]
def start(rng, comps):
    res = []
    for q in comps:
        p = 5 if q % 5 == 0 else 7 if q % 7 == 0 else q
        u = rng.random()
        if p == 5 and u < 0.7:
            cols = SEEDS5[int(rng.integers(len(SEEDS5)))]; perm = rng.permutation(5); r = [None] * 18; pos = [0, 10, 14]
            for t, col in enumerate(cols):
                for c in range(3):
                    for _ in range(col[c]): r[pos[c]] = int(perm[t]); pos[c] += 1
        elif p == 7 and u < 0.7:
            s = [[4, 4, 2, 2, 2, 2, 2], [6, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 2]][int(rng.integers(3))]
            half = [t for t, k in enumerate(s) for _ in range(k // 2)]
            while len(half) < 9: half.append(int(rng.integers(7)))
            rng.shuffle(half); r = [half[i // 2] for i in range(18)]
        elif u < 0.85: h = [int(rng.integers(p)) for _ in range(9)]; r = [h[i // 2] for i in range(18)]
        else: r = [int(rng.integers(p)) for _ in range(18)]
        if q != p: r = [x + p * (int(rng.integers(q // p)) if rng.random() < 0.3 else 0) for x in r]
        res.append(r)
    for _ in range(int(rng.integers(0, 4))): move(rng, res, comps)
    return res
def move(rng, res, comps):
    k = int(rng.integers(len(comps))); q = comps[k]; r = res[k]; u = rng.random(); i = int(rng.integers(18))
    if u < 0.35: r[i] = int(rng.integers(q))
    elif u < 0.7: r[i] = r[int(rng.integers(18))]
    elif u < 0.9:     # two elements of one class modulo 3 with the same residue move together
        same = [j for j in range(18) if j != i and CLS[j] == CLS[i] and r[j] == r[i]]
        x = int(rng.integers(q)) if rng.random() < 0.5 else r[int(rng.integers(18))]
        r[i] = x
        if same: r[same[0]] = x
    else:             # exchange the residues (all components) of two elements
        j = int(rng.integers(18))
        for rr in res: rr[i], rr[j] = rr[j], rr[i]
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); ms = [int(x) for x in sys.argv[3].split(',')]
    rng = np.random.default_rng(seed); RNG = np.random.default_rng(seed + 1000); t0 = time.time(); best = {}; ncount = 0; nstart = 0
    while time.time() - t0 < secs:
        m = ms[nstart % len(ms)]; n = 3 * m; comps = [q for p, q in lib18.ppfac(m)]; divs = lib18.divisors(n); nstart += 1
        res = start(rng, comps); f = count(elems(res, comps), n, divs); ncount += 1; T = 24.0; steps = 0
        while T > 0.8 and time.time() - t0 < secs:
            new = [list(r) for r in res]; move(rng, new, comps); g = count(elems(new, comps), n, divs); ncount += 1; steps += 1
            if g >= f or rng.random() < np.exp((g - f) / T): res, f = new, g
            if f > best.get(m, (0,))[0]: best[m] = (f, sorted(elems(res, comps)))
            T *= 0.985
    print('seed %d, %.0f seconds, %d starts, %d exact counts; first split (10,4,4) held; moduli 3*m' % (seed, time.time() - t0, nstart, ncount))
    for m in ms:
        if m not in best: continue
        f, B = best[m]; n = 3 * m; f2 = lib18.count(B, n); f3 = rcount.Counter(n).count(B)
        assert f == f2 == f3, (f, f2, f3)
        print('  Z_%d: best %d bad signings (recounted by lib18.count: %d, by rcount: %d); |S\' u N\'| = %d (Theorem R: at most 654; the row needs 656): %s  classes modulo 5, 7: %s %s' % (n, f, f2, f3, f - 55580, B, lib18.classes(B, 5) if n % 5 == 0 else '', lib18.classes(B, 7) if n % 7 == 0 else ''))
    allb = max(v[0] for v in best.values())
    print('  LARGEST |S\' u N\'| met: %d' % (allb - 55580))
