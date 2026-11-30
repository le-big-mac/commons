r"""R10, after the referees' reports: two searches AGAINST the sharper numbers, classes (10,4,4) modulo 3 by position, exact counts.
 s   : a heavy structure modulo 5 held (the five in turn; moves exchange the residues modulo 5 of two elements, the residues
       modulo 7, 11 move freely); annealing on |S'| (on |S' u N'| under (10,2,2,2,2)); ASSERTED for every count:
       |S'| <= 34, 66, 74, 130, 140 and |S' u N'| <= 578, 578, 556, 610, 552.
 low2: as low, every start from the builder n14, lower temperature.
 low : B NOT heavy (a move into a heavy structure is refused), starts from the builder n14 of the tests (many signings of N' of
       C u Y at 7 and 11 with N_5 empty), from structures of 5 with elements outside the full group, and from random residues;
       annealing on |S'| + |N'|; ASSERTED for every count: |N'| <= 428, |S'| + |N'| <= 596 (so |S' u N'| <= 610).
usage: srch3.py MODE SEED SECONDS"""
import sys, time, numpy as np
import lib18, t_row3
from t_row3 import crt, heavy, HV, SB, UB
A = lib18.signs(18); A64 = A.astype(np.int64)
SC = A64[:, :10].sum(axis=1); SY = A64[:, 10:14].sum(axis=1); SZ = A64[:, 14:].sum(axis=1)
OUT = (SC + SY + SZ) != 0; NEQ = ~((SC == SY) & (SY == SZ)) & OUT
CLS = [0] * 10 + [1] * 4 + [2] * 4
import two10
PAIRS = {s: [(kz, ky) for kz in two10.ks(s) for ky in two10.ks(s) if all(kz[t] + ky[t] <= s[t] for t in range(5)) and (two10.two_sided(s, kz, ky) or 0) > 0] for s in HV}
def sets(B, n, rng):
    """(|S'|, |N'|, |S' u N'|) exactly"""
    S = np.zeros(len(A), dtype=bool); Np = np.zeros(len(A), dtype=bool)
    for d in lib18.divisors(n):
        if d in (1, 3): continue
        V = lib18.elem_vecs(B, d); v = rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
        cand = np.nonzero((A64 @ (V @ v) == 0) & (NEQ if d % 3 == 0 else OUT))[0]
        if len(cand): (S if d % 3 == 0 else Np)[cand[~np.any(A64[cand] @ V != 0, axis=1)]] = True
    return 2 * int(S.sum()), 2 * int(Np.sum()), 2 * int((S | Np).sum())
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = np.random.default_rng(seed); t0 = time.time()
    best = {}; ncount = 0; nstart = 0; structs = list(HV)
    while time.time() - t0 < secs:
        mods = [[5, 7], [5, 7, 11], [5, 7], [25, 7]][nstart % 4] if mode == 's' else [[5, 7], [5, 7, 11]][nstart % 2]
        n = 3
        for q in mods: n *= q
        elems = lambda rs: [crt([CLS[i]] + [r[i] for r in rs], [3] + mods) for i in range(18)]
        if mode == 's':
            s = structs[nstart % 5]; r5 = [t for t, k in enumerate(s) for _ in range(k)]; rng.shuffle(r5)
            if rng.random() < 0.5:
                half = [t for t, k in enumerate(s) for _ in range(k // 2)]; rng.shuffle(half); r5 = [half[i // 2] for i in range(18)]
            if rng.random() < 0.4:      # the classes of four of the first split inside classes of 5, where the structure allows it
                big = [t for t, k in enumerate(s) if k >= 4]; c = big[int(rng.integers(len(big)))]; idx = [i for i in range(18) if r5[i] == c]
                for a, b in zip(list(range(10, 14)), idx): r5[a], r5[b] = r5[b], r5[a]
            if rng.random() < 0.6:      # a pair of vectors (k_Z, k_Y) for which the two-sided set of two10.py is not empty
                kz, ky = PAIRS[s][int(rng.integers(len(PAIRS[s])))]; perm = list(range(5)); r5 = []
                for role, vec in ((0, [s[t] - ky[t] - kz[t] for t in range(5)]), (1, ky), (2, kz)):
                    for t in range(5): r5 += [t] * vec[t]
            if mods[0] == 25: r5 = [x * 5 for x in r5] if rng.random() < 0.5 else [x + 5 * int(rng.integers(5)) for x in r5]
            res = [list(r5)] + [[int(rng.integers(q)) if rng.random() < 0.5 else 0 for _ in range(18)] for q in mods[1:]]
        else:
            s = None; u = rng.random() * (0.5 if mode == 'low2' else 1.0)
            if u < 0.5:
                B0, n0 = t_row3.build_n14(rng); res = [[b % q for b in B0] if n0 % q == 0 else [0] * 18 for q in mods]
            elif u < 0.8:
                sz = [[4, 4, 4, 2, 2], [4, 4, 2, 2, 2], [6, 4, 2, 2, 2], [8, 2, 2, 2, 2], [6, 2, 2, 2, 2]][int(rng.integers(5))]
                r5 = [t for t, k in enumerate(sz) for _ in range(k)]; r5 += [int(rng.integers(5)) for _ in range(18 - len(r5))]; rng.shuffle(r5)
                res = [r5] + [[int(rng.integers(q)) if rng.random() < 0.5 else 0 for _ in range(18)] for q in mods[1:]]
            else: res = [[int(rng.integers(q)) for _ in range(18)] for q in mods]
        nstart += 1
        def value(rs):
            global ncount
            B = elems(rs); h = heavy(B, n); hs = h[1] if h and h[1] in HV else None
            if mode in ('low', 'low2') and hs is not None: return None, None
            if mode == 's' and hs != s: return None, None
            S, Np, U = sets(B, n, rng); ncount += 1
            if hs is not None: assert S <= SB[hs] and U <= UB[hs] and Np <= HV[hs], ('heavy', hs, n, B, S, Np, U)
            else: assert Np <= 428 and S + Np <= 596 and U <= 610, ('not heavy', n, B, S, Np, U)
            return (U if (mode == 's' and s == (10, 2, 2, 2, 2)) else S if mode == 's' else S + Np), (S, Np, U, n, sorted(B))
        f, info = value(res)
        if f is None: continue
        T = 2.0 if mode == 'low2' else 8.0
        while T > 0.5 and time.time() - t0 < secs:
            new = [list(r) for r in res]; u = rng.random(); i, j = int(rng.integers(18)), int(rng.integers(18))
            if u < 0.45 and mode == 's': new[0][i], new[0][j] = new[0][j], new[0][i]
            elif u < 0.45: new[0][i] = int(rng.integers(mods[0])) if rng.random() < 0.5 else new[0][j]
            else:
                k = 1 + int(rng.integers(len(mods) - 1)); new[k][i] = int(rng.integers(mods[k])) if rng.random() < 0.5 else new[k][j]
            g, ginfo = value(new)
            if g is not None and (g >= f or rng.random() < np.exp((g - f) / T)): res, f, info = new, g, ginfo
            key = s if mode == 's' else 'not heavy'
            if f > best.get(key, (-1,))[0]: best[key] = (f, info)
            T *= 0.98
    print('search %s: seed %d, %.0f seconds, %d starts, %d exact counts; %s' % (mode, seed, time.time() - t0, nstart, ncount,
          'asserted for every count: |S\'| <= 34, 66, 74, 130, 140 and |S\' u N\'| <= 578, 578, 556, 610, 552 by structure' if mode == 's' else 'asserted for every count: |N\'| <= 428, |S\'| + |N\'| <= 596, |S\' u N\'| <= 610'))
    for key, (f, (S, Np, U, n, B)) in best.items(): print('  %s: largest value of the objective %d, with |S\'| %d, |N\'| %d, |S\' u N\'| %d, on Z_%d: %s' % (key, f, S, Np, U, n, B))
