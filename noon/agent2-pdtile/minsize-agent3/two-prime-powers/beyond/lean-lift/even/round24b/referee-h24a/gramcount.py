# Second look: a second exact counter of mine, by another criterion (no cyclotomic polynomial, no floating point).
# The sum of eps_b zeta^b over the primitive d-th roots vanishes  iff  e.u = 0 in the group algebra Q[Z_d], where
# u = sum eps_b [b mod d] and e is the idempotent of the component Q(zeta_d): e = product over p^a || d of
# (1 - (1/p) * sum of the elements of the subgroup of order p of Z_(p^a)).  e is a symmetric idempotent, so
# e.u = 0  iff  G eps = 0 with the Gram matrix G[b, b'] = product over p^a || d of ([b = b' mod p^a] - (1/p) [b = b' mod p^(a-1)]).
# With M = (product of the p) * G, an integer 24 x 24 matrix:  eps is bad at d  iff  M eps = 0.  Two halves are met exactly.
import numpy as np
import refcount as rc

def factor(d):
    out = []
    p = 2
    while d > 1:
        if d % p == 0:
            q = 1
            while d % p == 0:
                d //= p; q *= p
            out.append((p, q))
        p += 1
    return out

def gram(B, d):
    m = len(B)
    M = np.ones((m, m), dtype=np.int64)
    for p, q in factor(d):
        r = np.array([b % q for b in B]); r0 = np.array([b % (q // p) for b in B])
        M *= p * (r[:, None] == r[None, :]).astype(np.int64) - (r0[:, None] == r0[None, :]).astype(np.int64)
    return M

def bad_at_gram(B, d, want_total=False):
    HALF = rc.HALF
    M = gram(B, d)
    V1 = rc._S @ M[:, :HALF].T
    V2 = -(rc._S @ M[:, HALF:].T)
    allv = np.vstack([V1, V2])
    _, inv = np.unique(allv, axis=0, return_inverse=True)
    inv = np.asarray(inv).reshape(-1)
    id1, id2 = inv[: 1 << HALF], inv[1 << HALF:]
    order = np.lexsort((rc._SUM, id2))
    id2s = id2[order]
    key2 = id2s * 64 + (rc._SUM[order] + 32)
    lo = np.searchsorted(id2s, id1, 'left')
    hi = np.searchsorted(id2s, id1, 'right')
    zkey = id1 * 64 + (-rc._SUM + 32)
    zlo = np.searchsorted(key2, zkey, 'left')
    zhi = np.searchsorted(key2, zkey, 'right')
    total = int((hi - lo).sum())
    out = []
    for start, cnt in ((lo, zlo - lo), (zhi, hi - zhi)):
        tot = int(cnt.sum())
        if tot == 0:
            continue
        a = np.repeat(np.arange(1 << HALF), cnt)
        offs = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        pos = np.repeat(start, cnt) + offs
        out.append(a + (order[pos].astype(np.int64) << HALF))
    res = np.sort(np.concatenate(out)) if out else np.zeros(0, dtype=np.int64)
    if want_total:
        return res, total
    return res
