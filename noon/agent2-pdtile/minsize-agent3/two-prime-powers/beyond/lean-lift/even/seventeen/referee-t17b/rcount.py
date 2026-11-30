# Referee's counter, from the definition: a signing eps of the multiset B on Z_n is "bad at d" (d | n) when
# sum_b eps_b zeta^b = 0 for a primitive d-th root of unity zeta.  Exact arithmetic:
# Z[zeta_d] is the tensor product over p^a || d of Z[X]/(Phi_{p^a}); zeta^b = tensor of X^(b mod p^a).
# Coordinates of X^r in the basis 1, X, ..., X^(phi-1) of Z[X]/(Phi_{p^a}), Phi_{p^a}(X) = 1 + Y + ... + Y^(p-1), Y = X^(p^(a-1)).
# The squared Euclidean length of sum_b eps_b (tensor of coordinate vectors) is eps^T G_d eps with
# G_d = entrywise product over p^a || d of the Gram matrices G_{p^a}; it is 0 exactly when the sum is 0.
# A random linear form modulo a prime is used only as a sieve (it never loses a zero); every candidate is confirmed by the exact form.
import numpy as np, random

PMOD = 2147483647

def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def coords(r, p, a):
    q = p ** a; q1 = p ** (a - 1); phi = q - q1
    v = [0] * phi
    r %= q
    if r < phi:
        v[r] = 1
    else:
        s = r - phi
        for t in range(p - 1):
            v[s + t * q1] = -1
    return v

_E = {}
def signs(m):
    # half of the signings: first sign +; row index built by doubling
    if m not in _E:
        E = np.ones((1, 1), dtype=np.int64)
        for b in range(1, m):
            k = E.shape[0]
            E = np.vstack([np.hstack([E, np.ones((k, 1), dtype=np.int64)]), np.hstack([E, -np.ones((k, 1), dtype=np.int64)])])
        _E[m] = E
    return _E[m]

def bad_sets(B, n, rng=None, only=None):
    """dict d -> boolean array over the half of the signings (first sign +): bad at d.  All divisors d of n (or those in only)."""
    m = len(B)
    E = signs(m)
    rng = rng or random.Random(12345)
    f = factor(n)
    gram = {}; hsh = {}
    for p, amax in f.items():
        for a in range(1, amax + 1):
            V = np.array([coords(b, p, a) for b in B], dtype=np.int64)
            gram[(p, a)] = V @ V.T
            r = [rng.randrange(1, PMOD) for _ in range(V.shape[1])]
            hsh[(p, a)] = [sum(int(x) * y for x, y in zip(row, r)) % PMOD for row in V]
    out = {}
    for d in divisors(n):
        if only is not None and d not in only:
            continue
        fd = factor(d)
        G = np.ones((m, m), dtype=np.int64)
        h = [1] * m
        for p, a in fd.items():
            G = G * gram[(p, a)]
            h = [(x * y) % PMOD for x, y in zip(h, hsh[(p, a)])]
        s = np.array([h[0]], dtype=np.int64)
        for b in range(1, m):
            s = np.concatenate([s + h[b], s - h[b]])
        cand = np.nonzero(s % PMOD == 0)[0]
        res = np.zeros(E.shape[0], dtype=bool)
        if len(cand):
            Ec = E[cand]
            qf = np.einsum('ij,jk,ik->i', Ec, G, Ec)
            res[cand[qf == 0]] = True
        out[d] = res
    return out

def count_bad(B, n):
    bs = bad_sets(B, n)
    tot = np.zeros(signs(len(B)).shape[0], dtype=bool)
    for d in bs:
        tot |= bs[d]
    return 2 * int(tot.sum())

# ---- slow, separate check of the counter: polynomial remainder modulo Phi_d, every signing, no sieve, no Gram matrix ----
def cyclo(d):
    # Phi_d by exact division of X^d - 1 by the Phi_e, e | d, e < d
    num = [0] * (d + 1); num[0] = -1; num[d] = 1
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                c = num[i + len(den) - 1] // den[-1]
                q[i] = c
                for j, dj in enumerate(den):
                    num[i + j] -= c * dj
            num = q
    return num

def count_bad_slow(B, n):
    import itertools
    m = len(B)
    phis = {d: cyclo(d) for d in divisors(n)}
    cnt = 0
    for tail in itertools.product((1, -1), repeat=m - 1):
        eps = (1,) + tail
        bad = False
        for d, ph in phis.items():
            pol = [0] * d
            for e, b in zip(eps, B):
                pol[b % d] += e
            deg = len(ph) - 1
            for i in range(d - 1, deg - 1, -1):
                c = pol[i]
                if c:
                    for j, pj in enumerate(ph):
                        pol[i - deg + j] -= c * pj
            if not any(pol[:deg]):
                bad = True
                break
        cnt += bad
    return 2 * cnt
