"""Referee n24a, 1 December 2026.  A count from the definition, written without the author's code.

A signing eps of a multiset B in Z_n is bad at d (d | n) if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
Q(zeta_d) is the tensor product of the Q(zeta_{p^a}), p^a || d, and with zeta = prod zeta_{p^a} one has
zeta^b = tensor_p zeta_{p^a}^(b mod p^a).  In the basis 1, X, ..., X^(phi-1) of Z[X]/Phi_{p^a} the power X^j (j < p^a) is a
unit vector for j < phi and  - sum_{s<p-1} X^(s p^(a-1) + t)  for j = phi + t.  So each element b has an integer vector
of length phi(d) (entries 0, 1, -1), and eps is bad at d exactly if the signed sum of the 24 vectors is the zero vector.

All 2^24 signings: two halves of twelve elements; candidates are the pairs whose sums of a random 64-bit linear form cancel
(a necessary condition); every candidate outside "sum 0" is then tested with the whole integer vector (exact).
A signing is coded as an integer: bit j set means eps_j = +1 (j = position in B)."""
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def unit_vec(j, p, a):
    q = p ** a; phi = (p - 1) * p ** (a - 1); j %= q
    v = np.zeros(phi, dtype=np.int8)
    if j < phi: v[j] = 1
    else:
        t = j - phi
        for s in range(p - 1): v[s * p ** (a - 1) + t] = -1
    return v

def vectors(B, d):
    f = factor(d); rows = []
    for b in B:
        v = np.ones(1, dtype=np.int8)
        for p, a in f.items(): v = np.kron(v, unit_vec(b, p, a))
        rows.append(v)
    return np.array(rows, dtype=np.int8)

def half_sums(h):
    s = np.zeros(1, dtype=np.int64)
    for x in h: s = np.concatenate([s - x, s + x])
    return s

_RNG = np.random.default_rng(20261201)

def signs_of(codes, m):
    return (((codes[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.int32)

def bad_set(B, d, outside_f0=True):
    """sorted codes of the signings bad at d (outside sum 0 if outside_f0)"""
    m = len(B); k1 = m // 2
    M = vectors(B, d)
    with np.errstate(over='ignore'):
        r = _RNG.integers(-2 ** 62, 2 ** 62, size=M.shape[1], dtype=np.int64) | 1
        h = (M.astype(np.int64) * r[None, :]).sum(axis=1)
        s1 = half_sums(h[:k1]); s2 = half_sums(h[k1:])
        t = -s2
    g1 = half_sums(np.ones(k1, dtype=np.int64)); g2 = half_sums(np.ones(m - k1, dtype=np.int64))
    order = np.argsort(s1, kind='stable'); ls = s1[order]
    le = np.searchsorted(ls, t, 'left'); ri = np.searchsorted(ls, t, 'right'); cnt = ri - le; tot = int(cnt.sum())
    if not tot: return np.zeros(0, dtype=np.int64)
    ys = np.repeat(np.arange(len(s2), dtype=np.int64), cnt)
    st = np.repeat(le - (np.cumsum(cnt) - cnt), cnt); xs = order[np.arange(tot) + st]
    if outside_f0:
        keep = (g1[xs] + g2[ys]) != 0; xs = xs[keep]; ys = ys[keep]
    codes = xs.astype(np.int64) + (ys << k1)
    if not len(codes): return codes
    # the exact test of every candidate
    M32 = M.astype(np.int32); ok = np.zeros(len(codes), dtype=bool)
    step = max(1, 4_000_000 // M.shape[1])
    for i in range(0, len(codes), step):
        E = signs_of(codes[i:i + step], m)
        ok[i:i + step] = ~((E @ M32).any(axis=1))
    return np.sort(codes[ok])

def code_sum(codes, m):
    return signs_of(codes, m).sum(axis=1)

def classes(B, q):
    c = {}
    for j, b in enumerate(B): c.setdefault(b % q, []).append(j)
    return c

def level(B, p, i):
    """groups at level i of p: list of (sorted sizes of the occupied subclasses, full?)"""
    out = []
    for g, idx in classes(B, p ** (i - 1)).items():
        sub = {}
        for j in idx: sub[B[j] % p ** i] = sub.get(B[j] % p ** i, 0) + 1
        out.append((tuple(sorted(sub.values(), reverse=True)), len(sub) == p))
    return out

def live_levels(B, n):
    return {p: [i for i in range(1, a + 1) if any(full for _, full in level(B, p, i))] for p, a in factor(n).items()}

def structure(B, p, i):
    lv = level(B, p, i)
    fulls = sorted([s for s, full in lv if full], reverse=True)
    R = sum(sum(s) for s, full in lv if not full)
    return tuple(fulls), R

def all_live(d, live):
    return all(a in live[p] for p, a in factor(d).items())

def analyse(B, n, with5=True, check_f2=True):
    """bad sets (outside sum 0) at every divisor > 1 of n prime to 3 (prime to 15 if not with5)"""
    m = len(B); live = live_levels(B, n); res = {}
    for d in divisors(n):
        if d == 1 or d % 3 == 0: continue
        if not with5 and d % 5 == 0: continue
        res[d] = bad_set(B, d)
    if check_f2:
        # (F2): a signing bad at d is bad at d with the prime powers of levels that are not live taken out
        for d, s in res.items():
            e = 1
            for p, a in factor(d).items():
                if a in live[p]: e *= p ** a
            if e == d: continue
            if e == 1: assert len(s) == 0, ('F2 fails', B, n, d)
            else: assert np.isin(s, res[e]).all(), ('F2 fails', B, n, d, e)
    return res, live

def union(sets):
    sets = [s for s in sets if len(s)]
    if not sets: return np.zeros(0, dtype=np.int64)
    return np.unique(np.concatenate(sets))

def kinds(res, live, prime_to_5=True):
    """for each prime q: the signings outside sum 0 bad at some e' with all levels live and largest prime q
    (e' prime to 15 if prime_to_5: A_q; else e' prime to 3: N_q \\ F_0)"""
    out = {}
    for d, s in res.items():
        if prime_to_5 and d % 5 == 0: continue
        if not all_live(d, live): continue
        q = max(factor(d)); out.setdefault(q, []).append(s)
    return {q: union(v) for q, v in out.items()}

def crt(res_list, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res_list, mods):
        N = n // q; x += r * N * pow(N, -1, q)
    return x % n

def brute(B, d):
    """the definition with floating point, for the self-test only: all signings, small m"""
    m = len(B); f = factor(d)
    # a primitive d-th root: exp(2 pi i / d)
    z = np.exp(2j * np.pi * (np.array(B) % d) / d)
    codes = np.arange(2 ** m, dtype=np.int64); E = signs_of(codes, m)
    val = np.abs(E @ z)
    return codes[val < 1e-7]

if __name__ == '__main__':
    import random, time
    rnd = random.Random(5)
    nt = 0
    for trial in range(60):
        n = rnd.choice([35, 49, 77, 55, 175, 245, 385, 121, 91])
        m = rnd.choice([10, 12, 13, 14])
        k = rnd.choice([3, 4, 6]); pool = [rnd.randrange(n) for _ in range(k)]
        B = [rnd.choice(pool) if rnd.random() < 0.5 else (rnd.choice(pool) + rnd.choice([0, n // rnd.choice(list(factor(n)))])) % n for _ in range(m)]
        for d in divisors(n):
            if d == 1: continue
            a = bad_set(B, d, outside_f0=False); b = brute(B, d)
            assert len(a) == len(b) and (a == np.sort(b)).all(), (B, n, d, len(a), len(b))
            nt += 1
    print('self-test: bad_set agrees with the floating-point definition on', nt, 'pairs (multiset, divisor); asserted')
    # the author's multiset E385-0 (its part 3 (2)): |N'| = 30928 = 28872 + 2048 + 8 by its counter
    B = [8, 9, 16, 21, 34, 47, 50, 60, 61, 63, 69, 79, 90, 165, 220, 241, 257, 261, 272, 273, 287, 290, 348, 381]
    t0 = time.time(); res, live = analyse(B, 385); t1 = time.time()
    Np = union(list(res.values())); A = union([s for d, s in res.items() if d % 5]); P5 = union([s for d, s in res.items() if d in (5,)])
    print('E385-0: N\' =', len(Np), ' A =', len(A), ' bad at 5 =', len(P5), ' by divisor:', {d: len(s) for d, s in res.items()}, ' seconds %.2f' % (t1 - t0))
    assert len(Np) == 30928 and len(A) == 2056 and len(P5) == 28872
    print('asserted: 30928, 2056, 28872')
