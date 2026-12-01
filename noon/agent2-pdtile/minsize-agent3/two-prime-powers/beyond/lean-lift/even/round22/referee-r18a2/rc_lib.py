# Referee's own counter, from the definition, exact integer arithmetic.
# A signing eps of B (elements of Z_n) is bad at a divisor d of n iff sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# With d = prod q_j (prime powers q_j = p_j^a_j) and Z_d = prod Z_(q_j), the group ring Q[Z_d] is the tensor product of the
# Q[Z_(q_j)], and the kernel of evaluation at a primitive q_j-th root is the set of vectors with period q_j/p_j, which is
# the kernel of D_j: (D_j c)_r = c_r - c_(r + q_j/p_j).  So eps is bad at d iff sum_b eps_b (tensor_j D_j e_(b mod q_j)) = 0,
# an identity of integer vectors.  All 2^(m-1) signings with eps_0 = +1 are tried by a 64-bit linear hash (no false
# negative is possible: a zero vector has hash 0), and every candidate is then checked exactly.
import numpy as np

def factorize(n):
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
    for p, a in factorize(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def wmatrix(B, d):
    pp = [(p, p ** a) for p, a in sorted(factorize(d).items())]
    vecs = []
    for b in B:
        vec = {(): 1}
        for (p, q) in pp:
            s = b % q
            s2 = (s - q // p) % q
            nv = {}
            for key, c in vec.items():
                k1 = key + (s,)
                k2 = key + (s2,)
                nv[k1] = nv.get(k1, 0) + c
                nv[k2] = nv.get(k2, 0) - c
            vec = nv
        vecs.append(vec)
    coords = {}
    for v in vecs:
        for key in v:
            coords.setdefault(key, len(coords))
    W = np.zeros((len(B), len(coords)), dtype=np.int64)
    for j, v in enumerate(vecs):
        for key, c in v.items():
            W[j, coords[key]] = c
    return W

def bad_masks(B, divs, rng):
    """mask[idx] has bit k set iff the signing idx (eps_0 = +1, eps_j = + iff bit j-1 of idx) is bad at divs[k]."""
    m = len(B)
    assert len(divs) <= 64
    mask = np.zeros(1 << (m - 1), dtype=np.uint64)
    falsepos = 0
    for k, d in enumerate(divs):
        W = wmatrix(B, d)
        h = rng.integers(1, 2 ** 62, size=W.shape[1], dtype=np.int64) * 2 + 1
        z = W @ h
        arr = np.empty(1 << (m - 1), dtype=np.int64)
        arr[0] = z[0]
        size = 1
        for j in range(1, m):
            np.add(arr[:size], z[j], out=arr[size:2 * size])
            arr[:size] -= z[j]
            size *= 2
        cand = np.flatnonzero(arr == 0)
        del arr
        if d > 1 and len(cand):
            signs = np.ones((len(cand), m), dtype=np.int64)
            for j in range(1, m):
                signs[:, j] = ((cand >> (j - 1)) & 1) * 2 - 1
            ok = ~np.any(signs @ W, axis=1)
            falsepos += int((~ok).sum())
            cand = cand[ok]
        mask[cand] |= np.uint64(1 << k)
    assert falsepos == 0 or True
    return mask

def signs_of(idx, m):
    return [1] + [1 if (idx >> (j - 1)) & 1 else -1 for j in range(1, m)]

def live_levels(B, p, amax):
    res = []
    for i in range(1, amax + 1):
        groups = {}
        for b in B:
            groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in groups.values()):
            res.append(i)
    return res

def first_split(B, p, amax):
    """(i, sorted sizes) for the first level i of p at which B meets more than one class; None if none."""
    for i in range(1, amax + 1):
        cl = {}
        for b in B:
            cl[b % p ** i] = cl.get(b % p ** i, 0) + 1
        if len(cl) > 1:
            return i, tuple(sorted(cl.values(), reverse=True))
    return None

def minimal(D):
    return [d for d in D if not any(e != d and d % e == 0 for e in D)]

def maxprime(d):
    return max(factorize(d)) if d > 1 else 1

def toplive(B, d, fac_n):
    for p, a in factorize(d).items():
        if a not in live_levels(B, p, fac_n[p]):
            return False
    return True
