"""Role R888.  A search for a multiset of the row (8,8,8) with a large S' (against Lemma S888: |S'| <= 13824).
B on Z_(3m), m prime to 3, the classes X_j = the elements congruent to j modulo 3 (j_0 = 1); S' depends only on such a B.
FAST count of S' (used inside the walk only): a signing is bad at 3e (e | m) exactly if the three slices
s_j = sum over X_j of eps_b y^(b mod e) in Z[x]/Phi_e are equal (this is Lemma T's form, so the walk's count is NOT a test
of Statement C); the triples with equal slices, without those of sum 0 and those with three equal class sums.
Every END of a walk is recounted EXACTLY by pieces888.analyse, which asserts every clause, and the two counts of S' are asserted equal.
usage: srchs.py seconds seed m1,m2,..."""
import sys, time, random, itertools
import numpy as np
from pieces888 import analyse
SGN8 = np.array([[1 - 2 * ((x >> i) & 1) for i in range(8)] for x in range(256)], dtype=np.int64)
SUM8 = SGN8.sum(axis=1)
def polydiv_exact(a, b):
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, bj in enumerate(b): a[i + j] -= q[i] * bj
    assert not any(a)
    return q
CYC = {}
def cyclo(e):
    if e not in CYC:
        p = [-1] + [0] * (e - 1) + [1]
        for d in range(1, e):
            if e % d == 0: p = polydiv_exact(p, cyclo(d))
        CYC[e] = p
    return CYC[e]
RED = {}
def red(e):
    """x^r modulo Phi_e, r = 0 .. e-1, as integer rows of length phi(e)"""
    if e not in RED:
        P = cyclo(e); ph = len(P) - 1; rows = []; cur = [1] + [0] * (ph - 1)
        for r in range(e):
            rows.append(list(cur)); top = cur[-1]; cur = [0] + cur[:-1]
            if top:
                for i in range(ph): cur[i] -= top * P[i]
        RED[e] = np.array(rows, dtype=np.int64)
    return RED[e]
def sprime(m, R):
    """R: three lists of eight residues modulo m.  The set S' as sorted indices a + 256 b + 65536 c"""
    found = []
    for e in DIVS[m]:
        T = red(e); V = [SGN8 @ T[np.array(R[j]) % e] for j in range(3)]
        allv = np.concatenate(V); u, inv = np.unique(allv, axis=0, return_inverse=True); inv = inv.ravel()
        ids = [inv[:256], inv[256:512], inv[512:]]
        common = np.intersect1d(np.intersect1d(ids[0], ids[1]), ids[2])
        for v in common:
            L = [np.flatnonzero(ids[j] == v) for j in range(3)]
            by = [{} for j in range(3)]
            for j in range(3):
                for s in np.unique(SUM8[L[j]]): by[j][int(s)] = L[j][SUM8[L[j]] == s]
            for s1, A in by[0].items():
                for s2, Bq in by[1].items():
                    for s3, C in by[2].items():
                        if s1 + s2 + s3 == 0 or (s1 == s2 and s2 == s3): continue
                        found.append((A[:, None, None] + 256 * Bq[None, :, None] + 65536 * C[None, None, :]).ravel())
    if not found: return np.zeros(0, dtype=np.int64)
    return np.unique(np.concatenate(found))
def crt3(j, r, m): return (j * m * pow(m, -1, 3) + r * 3 * pow(3, -1, m)) % (3 * m)
def elements(m, R): return [crt3(j, r, m) for j in range(3) for r in R[j]]
DIVS = {}
def seeds(m, rng):
    """structured starts: residues modulo 5 by a way k, the other primes at random or in pairs"""
    out = []
    five = {'M3': [[0] * 8, [0] * 8, [1, 1, 2, 2, 3, 3, 4, 4]], 'M4': [[1, 1, 2, 2, 3, 3, 4, 4], [1, 1, 2, 2, 3, 3, 4, 4], [0] * 8],
            'M5': [[0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 1, 1, 3, 3, 4, 4], [0, 0, 1, 1, 2, 2, 4, 4]], 'M6': [[0, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 1, 2, 2, 3, 3], [0, 1, 1, 1, 2, 2, 4, 4]],
            'one8': [[0] * 8, [1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 1, 2, 3, 4]]}
    if m % 5 == 0:
        p5 = 5
        while m % (p5 * 5) == 0: p5 *= 5
        q = m // p5
        def lift(f, variant):
            r5 = f + (0 if variant == 'const' else 5 * rng.randrange(p5 // 5)); rq = 0 if variant == 'const' else rng.randrange(q)
            if q == 1: return r5 % m
            return (r5 * q * pow(q, -1, p5) + rq * p5 * pow(p5, -1, q)) % m
        for name, f in five.items():
            for variant in ('const', 'rand'):
                out.append((name + '-' + variant, [[lift(f[j][i], variant) for i in range(8)] for j in range(3)]))
    for t in range(3): out.append(('random', [[rng.randrange(m) for i in range(8)] for j in range(3)]))
    return out
def walk(m, R, rng, tend, primes):
    cur = len(sprime(m, R)); best = (cur, [list(x) for x in R]); steps = 0; stall = 0
    while time.time() < tend and stall < 700:
        j = rng.randrange(3); i = rng.randrange(8); old = R[j][i]
        kind = rng.random()
        if kind < 0.5: new = rng.randrange(m)
        elif kind < 0.8:                                   # change the residue modulo one prime power only
            p = rng.choice(primes); q = m // p; new = (old + q * rng.randrange(1, p)) % m
        else: new = R[j][rng.randrange(8)]                 # copy another element of the class
        if new == old: continue
        R[j][i] = new; val = len(sprime(m, R)); steps += 1
        if val >= cur:
            if val > cur: stall = 0
            else: stall += 1
            cur = val
            if cur > best[0]: best = (cur, [list(x) for x in R])
        else: R[j][i] = old; stall += 1
    return best, steps
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); ms = [int(x) for x in sys.argv[3].split(',')]
    rng = random.Random(seed); t0 = time.time(); overall = (-1, None, None); evals = 0; ends = 0
    for q, m in enumerate(ms):
        DIVS[m] = [e for e in range(2, m + 1) if m % e == 0]
        primes = []
        x = m
        for p in (5, 7, 11, 13, 17):
            pk = 1
            while x % p == 0: x //= p; pk *= p
            if pk > 1: primes.append(pk)
        tend_m = t0 + secs * (q + 1) / len(ms); bestm = (-1, None, None); round_ = 0
        while time.time() < tend_m:
            for name, R in seeds(m, rng):
                if time.time() >= tend_m: break
                (val, RR), steps = walk(m, [list(x) for x in R], rng, min(tend_m, time.time() + 9), primes); evals += steps; ends += 1
                if val > bestm[0]: bestm = (val, RR, name)
            round_ += 1
        val, RR, name = bestm
        B = elements(m, RR); r = analyse(3 * m, B, f'END of the best walk on Z_{3 * m} (start {name})')
        assert r['S'] == val, ('the fast count and the exact count differ', r['S'], val)
        print(f'   Z_{3 * m}: largest S\' met {val} (start {name}); exact recount equal (asserted); elements {sorted(B)}', flush=True)
        if val > overall[0]: overall = (val, 3 * m, sorted(B))
    print(f'srchs: seed {seed}, {evals} counts of S\' in {ends} walks, {round(time.time() - t0)} s; largest S\' met {overall[0]} on Z_{overall[1]}: {overall[2]}')
    assert overall[0] <= 13824
