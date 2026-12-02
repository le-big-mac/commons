"""Role R888.  Statement U (i), (ii) (R886's Statement U16 (i), (ii)) against exact counts: multisets A of sixteen elements,
N'(A) counted exactly over all 65536 signings (exactn.Signings.bad_at at every divisor of the modulus; the moduli are prime
to 3).  ASSERTED on each: |N'(A)| <= 136; if A is not large: |N'(A)| <= 96; if A is large at level i: the signings with five
equal class sums other than 0 have the sums +-2, number 128, 120 or 112, lie in N'(A), and at most 8 signings of N'(A) are others.
Draws: sizes at 5 from a list of lists (large lists, lists near them, (5,5,2,2,2), (10,...)), sizes at 7 from templates
((10,1^6), (8,3,1^5), (7,4,1^5), (6,5,1^5), (4,2^6), (2^7)+2, (3,1^6)+(1^7), pools), second digits and 11, 13 from small pools.
usage: u16test.py seconds seed"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
LARGE = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}
A16 = np.arange(65536); S16 = exactn.Signings(16)
SG = np.array([[1 - 2 * ((x >> q) & 1) for q in range(16)] for x in range(65536)], dtype=np.int8)
SUM = SG.sum(axis=1)
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
FIVES = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 4, 4), (6, 6, 2, 2), (5, 5, 2, 2, 2), (5, 5, 2, 2, 2), (5, 5, 2, 2, 2), (8, 6, 2), (12, 4), (11, 5), (9, 7), (4, 4, 3, 3, 2), (6, 3, 3, 2, 2), (10, 2, 2, 1, 1), (7, 3, 2, 2, 2),
         (4, 4, 4, 3, 1), (8, 4, 4), (16,), (6, 4, 4, 2), (5, 4, 3, 2, 2), (4, 3, 3, 3, 3), (12, 1, 1, 1, 1), (7, 5, 2, 1, 1), (9, 4, 1, 1, 1), (11, 2, 1, 1, 1)]
SEVENS = [(10, 1, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2), (6, 3, 3, 1, 1, 1, 1), (16,), (8, 8), (2, 2, 2, 2, 2, 2, 2, 2), (3, 1, 1, 1, 1, 1, 1, 7), (9, 2, 1, 1, 1, 1, 1), (5, 5, 2, 1, 1, 1, 1)]
def draw(rng, mods):
    n = 1
    for m in mods: n *= m
    cols = []
    for m in mods:
        p = 5 if m % 5 == 0 else (7 if m % 7 == 0 else m)
        if p == 5 and rng.random() < 0.85: sz = rng.choice(FIVES)
        elif p == 7 and rng.random() < 0.8: sz = rng.choice(SEVENS)
        else: sz = None
        if sz is None:
            pool = [rng.randrange(m) for i in range(rng.choice((1, 2, 3, 5, 8)))]; col = [rng.choice(pool) for i in range(16)]
        else:
            cl = rng.sample(range(p), min(p, len(sz))); col = []
            for c, s in zip(cl, sz[:p]): col += [c] * s
            while len(col) < 16: col.append(rng.choice(cl))
            col = col[:16]
            if m > p:                         # second digits
                pool = [rng.randrange(m // p) for i in range(rng.choice((1, 2, 3, 5)))]
                if rng.random() < 0.3: col = [c + p * (i % (m // p)) for i, c in enumerate(col)]       # spread: full groups at the second level
                else: col = [c + p * rng.choice(pool) for c in col]
        rng.shuffle(col); cols.append(col)
    return n, [crt([cols[j][i] for j in range(len(mods))], mods) for i in range(16)]
def fives_at(A, n):
    """one full group (5,5,2,2,2) at the first live level of 5"""
    i = 1
    while n % 5 ** i == 0:
        if len({a % 5 ** (i - 1) for a in A}) == 1:
            cl = {}
            for a in A: cl[a % 5 ** i] = cl.get(a % 5 ** i, 0) + 1
            if len(cl) == 5: return tuple(sorted(cl.values(), reverse=True)) == (5, 5, 2, 2, 2)
        i += 1
    return False
def large_at(A, n):
    i = 1
    while n % 5 ** i == 0:
        if len({a % 5 ** (i - 1) for a in A}) == 1:
            cl = {}
            for a in A: cl.setdefault(a % 5 ** i, []).append(a)
            if len(cl) == 5 and tuple(sorted((len(v) for v in cl.values()), reverse=True)) in LARGE: return i
        i += 1
    return None
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    MODS = [(5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 7, 13), (25,), (5, 11), (25, 7, 11), (5, 7, 11, 13), (125,)]
    done = 0; nlarge = 0; best_not = (-1, None); best = (-1, None); hist = {}; nfives = 0; best_f = (-1, None); best_o = (-1, None)
    while time.time() - t0 < secs:
        mods = MODS[done % len(MODS)]; n, A = draw(rng, mods); done += 1
        Nm = np.zeros(65536, dtype=bool)
        for e in exactn.divisors(n): Nm[S16.bad_at(A, e)] = True
        Np = Nm & (SUM != 0); nA = int(Np.sum()); assert nA <= 136, (n, A, nA)
        i = large_at(A, n)
        if i is None:
            assert nA <= 96, ('NOT LARGE AND ABOVE 96', n, A, nA)
            fv = fives_at(A, n); nfives += fv
            assert fv or nA <= 80, ('NEITHER LARGE NOR FIVES AND ABOVE 80', n, A, nA)
            if fv and nA > best_f[0]: best_f = (nA, (n, sorted(A)))
            if not fv and nA > best_o[0]: best_o = (nA, (n, sorted(A)))
            if nA > best_not[0]: best_not = (nA, (n, sorted(A)))
            b = min(nA // 10 * 10, 90); hist[b] = hist.get(b, 0) + 1
        else:
            nlarge += 1; keys = sorted({a % 5 ** i for a in A}); cs = np.zeros((5, 65536), dtype=np.int16)
            for q, a in enumerate(A): cs[keys.index(a % 5 ** i)] += SG[:, q]
            N5 = (cs == cs[0]).all(axis=0) & (cs[0] != 0); sz = tuple(sorted((sum(1 for a in A if a % 5 ** i == key) for key in keys), reverse=True))
            assert (np.abs(cs[0][N5]) == 2).all() and int(N5.sum()) == LARGE[sz] and not (N5 & ~Np).any() and nA - int(N5.sum()) <= 8, (n, A)
        if nA > best[0]: best = (nA, (n, sorted(A)))
    print(f'u16test: seed {seed}, {done} multisets of sixteen elements counted exactly in {round(time.time() - t0)} s ({nlarge} of them large); every clause asserted, no assertion failed')
    print(f'   largest |N\'| of one that is not large: {best_not[0]} (bound 96) at Z_{best_not[1][0]} {best_not[1][1]}; largest |N\'| of all: {best[0]} (bound 136)')
    print(f'   those that are not large, by |N\'| (from, how many): {sorted(hist.items())}')
    print(f'   Statement U (v) asserted: one full group (5,5,2,2,2) at the first live level ("fives"): {nfives} multisets, largest |N\'| {best_f[0]} (bound 96); neither large nor fives: largest |N\'| {best_o[0]} (bound 80)')
