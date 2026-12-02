"""Reader of the numbers, section 47.  Exact count of bad signings of a multiset on Z_n, written from the definition.

A signing eps is bad at d (d | n) iff sum_b eps_b zeta^b = 0 at the primitive d-th roots zeta.
Criterion A (main, integers only): f = sum_b eps_b delta_{b mod d} on Z_d; the operator
   T = prod_{p | d} ( p*I - sum_{k<p} Shift^{k d/p} )
multiplies the Fourier coefficient at j by prod_p p*[p does not divide j], so T f = 0 iff the transform of f
vanishes at every j prime to d, i.e. at every primitive d-th root.  T delta_r is an integer vector with small support,
so eps is bad at d iff eps . W = 0 for the integer matrix W with rows T delta_{b mod d}.
Criterion B (cross-check, integers only): sum over primitive zeta of |sum eps_b zeta^b|^2 = eps R eps^T with
   R_ij = c_d(b_i - b_j) (Ramanujan sum = sum_{e | gcd(d, b_i-b_j)} mu(d/e) e); R is positive semidefinite,
   so bad at d iff eps R = 0.
All 2^m signings: a random integer functional of W is summed over all signings by doubling (int64, bounds asserted);
its zeros are a superset of the bad signings; each is then tested exactly with the whole of W (and with R).
Index j of a signing: bit i set means sign -1 for element number i.
usage: cnt24.py test | odd | even
"""
import sys, re, math, random, time
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divs(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [x * p**k for x in ds for k in range(a + 1)]
    return sorted(ds)

def mobius(n):
    f = factor(n)
    if any(a > 1 for a in f.values()): return 0
    return -1 if len(f) % 2 else 1

def ram(d, t):
    g = math.gcd(d, t % d) if t % d else d
    return sum(mobius(d // e) * e for e in divs(g))

def tdelta(d, r):
    v = {r % d: 1}
    for p in sorted(factor(d)):
        w = {}
        step = d // p
        for x, c in v.items():
            w[x] = w.get(x, 0) + p * c
            for k in range(p):
                y = (x + k * step) % d
                w[y] = w.get(y, 0) - c
        v = {x: c for x, c in w.items() if c != 0}
    return v

def wmatrix(L, d):
    rows = [tdelta(d, b) for b in L]
    cols = sorted(set(x for v in rows for x in v))
    pos = {x: j for j, x in enumerate(cols)}
    W = np.zeros((len(L), max(1, len(cols))), dtype=np.int64)
    for i, v in enumerate(rows):
        for x, c in v.items():
            W[i, pos[x]] = c
    # drop repeated columns (exactly equal or zero): the condition eps.W = 0 is unchanged
    seen = set(); keep = []
    for j in range(W.shape[1]):
        key = tuple(int(x) for x in W[:, j])
        if any(key) and key not in seen and tuple(-x for x in key) not in seen:
            seen.add(key); keep.append(j)
    if not keep: keep = [0]
    return W[:, keep]

def rmatrix(L, d):
    m = len(L)
    R = np.zeros((m, m), dtype=np.int64)
    cache = {}
    for i in range(m):
        for j in range(m):
            t = (L[i] - L[j]) % d
            if t not in cache: cache[t] = ram(d, t)
            R[i, j] = cache[t]
    return R

def signs(idx, m):
    return (1 - 2 * ((idx[:, None] >> np.arange(m, dtype=np.int64)[None, :]) & 1)).astype(np.int64)

def bad_at(L, d, rng):
    """sorted array of the indices of the signings bad at d, exact; also the number of candidates"""
    m = len(L)
    W = wmatrix(L, d)
    K = W.shape[1]
    c = [rng.randrange(1, 1 << 24) for _ in range(K)]
    h = [sum(int(W[i, j]) * c[j] for j in range(K)) for i in range(m)]
    assert sum(abs(x) for x in h) < 2**62
    s = np.zeros(1, dtype=np.int64)
    for i in range(m):
        hi = np.int64(h[i])
        s = np.concatenate([s + hi, s - hi])
    cand = np.flatnonzero(s == 0).astype(np.int64)
    del s
    R = rmatrix(L, d)
    assert int(np.abs(W).max()) * m < 2**40 and int(np.abs(R).max()) * m < 2**40
    okA = np.zeros(len(cand), dtype=bool); okB = np.zeros(len(cand), dtype=bool)
    chunk = max(1, 8_000_000 // max(K, m))
    for a in range(0, len(cand), chunk):
        E = signs(cand[a:a + chunk], m)
        okA[a:a + chunk] = ~np.any(E @ W, axis=1)
        okB[a:a + chunk] = ~np.any(E @ R, axis=1)
    assert np.array_equal(okA, okB), 'criteria A and B differ at d = %d' % d
    return cand[okA], len(cand), K

def count(L, n, label, verbose=True):
    m = len(L); rng = random.Random(20261202)
    bad = np.zeros(1 << m, dtype=bool)
    first = {}; at = {}
    t0 = time.time()
    for d in divs(n):
        idx, ncand, K = bad_at(L, d, rng)
        new = int(np.count_nonzero(~bad[idx])) if len(idx) else 0
        bad[idx] = True
        at[d] = len(idx)
        if new: first[d] = new
        if verbose:
            print('  d = %7d  columns %6d  candidates %8d  bad at d %8d  new %8d  (%.0f s)' % (d, K, ncand, len(idx), new, time.time() - t0), flush=True)
    total = int(np.count_nonzero(bad))
    print('%s: Z_%d, %d divisors, %d elements: %d bad signings of %d' % (label, n, len(divs(n)), m, total, 1 << m))
    print('  first bad at (divisor: number):', first)
    return total, first, at, bad

def brute(L, n):
    """float count from the plain definition, small cases only"""
    m = len(L)
    z = np.exp(2j * np.pi * np.outer(np.arange(n), np.array(L)) / n)      # n x m
    idx = np.arange(1 << m, dtype=np.int64)
    E = signs(idx, m).astype(np.float64)                                   # 2^m x m
    S = E @ z.T                                                            # 2^m x n
    return int(np.count_nonzero(np.any(np.abs(S) < 1e-8, axis=1)))

def cut():
    brief = open('/home/agent3/lean/lift-check/even/round24b/brief-twenty-four-b-COMMON.md', encoding='utf-8').read()
    hits = re.findall(r'\[((?:\d+, ){23}\d+)\]', brief)
    assert len(hits) >= 1 and len(set(hits)) == 1, len(hits)
    B = [int(x) for x in hits[0].split(', ')]
    assert len(B) == 24
    return B

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'test':
        # Ramanujan sums against the float sum over primitive roots
        for d in (1, 2, 3, 6, 9, 10, 15, 18, 30, 45, 90, 105):
            for t in range(0, d):
                fl = sum(np.exp(2j * np.pi * k * t / d) for k in range(1, d + 1) if math.gcd(k, d) == 1)
                assert abs(fl - ram(d, t)) < 1e-7, (d, t)
        rng = random.Random(7); ncase = 0; nbad = 0
        for n in (9, 15, 18, 30, 45, 54, 63, 90, 105, 150, 210, 630):
            for trial in range(12):
                m = rng.choice([6, 8, 10, 11])
                if trial % 3 == 0:      # structured: many bad signings
                    g = rng.choice([x for x in divs(n) if x > 1])
                    L = [rng.randrange(n // g) * g + rng.choice([0, 0, 1]) for _ in range(m)]
                    L = [x % n for x in L]
                elif trial % 3 == 1:    # pairs
                    half = [rng.randrange(n) for _ in range(m // 2)]
                    L = (half + half + [rng.randrange(n)])[:m]
                else:
                    L = [rng.randrange(n) for _ in range(m)]
                tot = count(L, n, 'test', verbose=False)[0]
                br = brute(L, n)
                assert tot == br, (n, L, tot, br)
                ncase += 1; nbad += tot
        print('TEST: %d multisets (6 to 11 elements, 12 moduli, odd and even): exact count equals the float count from the definition in every case; bad signings counted in all: %d' % (ncase, nbad))
    elif mode == 'odd':
        B = cut(); N = 467775
        assert N == 3**5 * 5**2 * 7 * 11 and all(0 <= b < N for b in B)
        print('the multiset cut from the brief:', B)
        tot, first, at, bad = count(B, N, 'ODD')
        idx = np.arange(1 << 24, dtype=np.int64)
        pop = np.zeros(1 << 24, dtype=np.int8)
        for i in range(24): pop += ((idx >> i) & 1).astype(np.int8)
        sum0 = int(np.count_nonzero(pop == 12))
        print('  signings of sum 0: %d (C(24,12) = %d); bad outside sum 0: %d' % (sum0, math.comb(24, 12), int(np.count_nonzero(bad & (pop != 12)))))
        assert int(np.count_nonzero(bad & (pop == 12))) == sum0
        np.save('bad-odd.npy', np.packbits(bad))
    elif mode == 'even':
        B = cut(); N = 467775; N2 = 2 * N
        assert N2 == 935550
        # one element made odd, the others even, residues modulo 467775 kept: element number 0 of the sorted list
        assert B == sorted(B)
        L = []
        for i, b in enumerate(B):
            want_odd = (i == 0)
            x = b if (b % 2 == 1) == want_odd else b + N
            L.append(x)
        assert [x % N for x in L] == B and sum(x % 2 for x in L) == 1 and all(0 <= x < N2 for x in L)
        print('the multiset on Z_%d (sorted):' % N2, sorted(L))
        tot, first, at, bad = count(L, N2, 'EVEN')
        print('  twice 3206110 = %d ; equal: %s' % (2 * 3206110, tot == 2 * 3206110))
        print('  bad at an odd divisor: %d ; bad at an even divisor: %d' % (0, 0) if False else '', end='')
        odd = np.unpackbits(np.load('bad-odd.npy')).astype(bool)[:1 << 24]
        # the order of elements is the same as in mode odd (L[i] = B[i] modulo N), so indices agree
        flip = odd.reshape(-1, 2)[:, ::-1].reshape(-1)        # flip the sign of element number 0 (bit 0)
        print('  odd-modulus bad set: %d ; its image under the flip of element 0: %d ; common: %d ; union: %d ; union equals the even count set: %s'
              % (int(odd.sum()), int(flip.sum()), int((odd & flip).sum()), int((odd | flip).sum()), bool(np.array_equal(odd | flip, bad))))
