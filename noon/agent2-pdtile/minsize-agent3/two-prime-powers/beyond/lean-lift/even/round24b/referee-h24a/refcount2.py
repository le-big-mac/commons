# Second look: the same exact counter as refcount.py for larger moduli: only the needed rows x^r mod Phi_d are kept,
# and the integer vectors are stored as int16 (asserted to fit) before the exact matching of rows.
import numpy as np
import refcount as rc

def rows_needed(d, residues):
    phi = rc.cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    needset = set(residues)
    out = {}
    v = np.zeros(deg, dtype=np.int64)
    v[0] = 1
    for r in range(max(residues) + 1):
        if r in needset:
            out[r] = v.copy()
        top = v[-1]
        w = np.empty_like(v)
        w[1:] = v[:-1]
        w[0] = 0
        if top:
            w -= top * low
        v = w
    return np.array([out[r] for r in residues], dtype=np.int64)

def bad_at2(B, d, want_total=False):
    HALF = rc.HALF
    rows = rows_needed(d, [b % d for b in B])
    keep = np.any(rows != 0, axis=0)
    rows = rows[:, keep]
    if rows.shape[1] > 1:
        rows = np.unique(rows, axis=1)
    V1 = rc._S @ rows[:HALF]
    V2 = -(rc._S @ rows[HALF:])
    assert max(np.abs(V1).max(), np.abs(V2).max()) < 30000
    allv = np.vstack([V1, V2]).astype(np.int16)
    del V1, V2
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
