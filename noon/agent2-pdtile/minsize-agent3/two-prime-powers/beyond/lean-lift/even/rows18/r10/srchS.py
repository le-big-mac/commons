r"""R10: a search AGAINST Lemma S where "closed" hangs on it: the largest |S'| under the heavy structures (4,4,4,4,2) and (6,4,4,2,2)
(Lemma S: at most 82 and 122; the row needs at most 112 and 144; the built tests met only 32 and 64).  Moduli 3*5*7 and 3*5*7*11,
classes (10,4,4) modulo 3 by position, the structure modulo 5 held (moves exchange the residues modulo 5 of two elements; the
residues modulo 7 and 11 move freely); annealing on |S'| = the signings bad at some d with 3 | d, outside sum 0, with class sums
not all equal (exact: lib18.elem_vecs, hash screen, whole vector).  ASSERTED for every multiset counted: |S'| at most the bound.
usage: srchS.py SEED SECONDS"""
import sys, time, numpy as np
import lib18
from t_row import crt
A = lib18.signs(18); A64 = A.astype(np.int64)
SC = A64[:, :10].sum(axis=1); SY = A64[:, 10:14].sum(axis=1); SZ = A64[:, 14:].sum(axis=1)
NEQ = ~((SC == SY) & (SY == SZ)); OUT = (SC + SY + SZ) != 0; MASK = NEQ & OUT
CLS = [0] * 10 + [1] * 4 + [2] * 4
def sprime(B, n, divs, rng):
    tot = np.zeros(len(A), dtype=bool)
    for d in divs:
        V = lib18.elem_vecs(B, d); v = rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
        cand = np.nonzero((A64 @ (V @ v) == 0) & MASK)[0]
        if len(cand): tot[cand[~np.any(A64[cand] @ V != 0, axis=1)]] = True
    return 2 * int(tot.sum())
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
    BOUND = {(4, 4, 4, 4, 2): 82, (6, 4, 4, 2, 2): 122}; best = {}; ncount = 0; nstart = 0
    while time.time() - t0 < secs:
        s = list(BOUND)[nstart % 2]; mods = [[5, 7], [5, 7, 11]][(nstart // 2) % 2]; nstart += 1
        n = 3
        for q in mods: n *= q
        divs = [d for d in lib18.divisors(n) if d % 3 == 0 and d > 3]
        r5 = [t for t, k in enumerate(s) for _ in range(k)]; rng.shuffle(r5)
        if rng.random() < 0.5:      # by pairs
            half = [t for t, k in enumerate(s) for _ in range(k // 2)]; rng.shuffle(half); r5 = [half[i // 2] for i in range(18)]
        res = [list(r5)] + [[int(rng.integers(q)) if rng.random() < 0.5 else 0 for _ in range(18)] for q in mods[1:]]
        elems = lambda rs: [crt([CLS[i]] + [r[i] for r in rs], [3] + mods) for i in range(18)]
        f = sprime(elems(res), n, divs, rng); ncount += 1; T = 8.0
        while T > 0.5 and time.time() - t0 < secs:
            new = [list(r) for r in res]; u = rng.random(); i, j = int(rng.integers(18)), int(rng.integers(18))
            if u < 0.5: new[0][i], new[0][j] = new[0][j], new[0][i]
            else:
                k = 1 + int(rng.integers(len(mods) - 1)); new[k][i] = int(rng.integers(mods[k])) if rng.random() < 0.5 else new[k][j]
            g = sprime(elems(new), n, divs, rng); ncount += 1
            assert g <= BOUND[s], ('Lemma S', s, n, elems(new), g)
            if g >= f or rng.random() < np.exp((g - f) / T): res, f = new, g
            if f > best.get(s, (-1,))[0]: best[s] = (f, n, sorted(elems(res)))
            T *= 0.98
    print('a search against Lemma S: seed %d, %.0f seconds, %d starts, %d exact counts of |S\'| on Z_105 and Z_1155, the structure modulo 5 held; asserted for every count: |S\'| <= 82 under (4,4,4,4,2), <= 122 under (6,4,4,2,2)' % (seed, time.time() - t0, nstart, ncount))
    for s, (f, n, B) in best.items(): print('  %s: largest |S\'| met %d (Lemma S: %d; the row needs %d), on Z_%d: %s' % (s, f, BOUND[s], {82: 112, 122: 144}[BOUND[s]], n, B))
