"""T20: exact sets of bad signings of a multiset of M elements on Z_n by divisor, fast.
For every divisor d the integer vector of each element (lib20.elem_vecs, T18's tensor form) is dotted with a random
integer functional; the 2^(M-1) signed sums of these values are formed in float64 by one matrix product (all values
are integers below 2^40 in absolute value, so the products are exact); a signing whose value is 0 is then tested with
the whole integer vector.  So the sets are exact; the random numbers change the running time only."""
import numpy as np
import lib20
_A = {}; _rng = np.random.default_rng(2026113020)
def signsf(m):
    if m not in _A:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.float64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _A[m] = A
    return _A[m]
def bad_sets(B, n, divs=None):
    """dict d -> boolean vector over the signings with first sign + (bad at d), for the divisors d of n (d = 1: sum 0)"""
    m = len(B); A = signsf(m); divs = lib20.divisors(n) if divs is None else divs
    Vs = {d: lib20.elem_vecs(B, d) for d in divs if d > 1}
    cols = []; ds = []
    for d, V in Vs.items():
        v = _rng.integers(1, 1 << 21, size=V.shape[1], dtype=np.int64); w = V @ v
        assert np.abs(w).max() * m < 2 ** 50
        cols.append(w.astype(np.float64)); ds.append(d)
    out = {}
    if 1 in divs: out[1] = (A.sum(axis=1) == 0)
    if ds:
        H = A @ np.array(cols).T
        for k, d in enumerate(ds):
            cand = np.nonzero(H[:, k] == 0)[0]; ok = np.zeros(len(A), dtype=bool)
            if len(cand):
                Ai = A[cand].astype(np.int64)
                ok[cand] = ~np.any(Ai @ Vs[d] != 0, axis=1)
            out[d] = ok
    return out
def count(B, n):
    bs = bad_sets(B, n); tot = np.zeros(1 << (len(B) - 1), dtype=bool)
    for d in bs: tot |= bs[d]
    return 2 * int(tot.sum())
if __name__ == '__main__':
    import time
    tests = [([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835, 219190),
             ([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, 57604),
             ([1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135, 15210)]
    for B, n, want in tests:
        t = time.time(); c = count(B, n); c2 = lib20.count(B, n)
        print(n, len(B), c, c2, want, 'EQUAL' if c == want == c2 else 'DIFFERENT', '%.1f s' % (time.time() - t)); assert c == want == c2
    rr = np.random.default_rng(7)
    for n in (35, 175, 245, 385, 105, 315, 135, 77, 85):
        for m in (10, 12, 13):
            for _ in range(4):
                B = [int(x) for x in rr.integers(0, n, size=m)]
                if rr.random() < 0.5: B = [B[i // 2 * 2] for i in range(m)]
                a = count(B, n); b = lib20.count(B, n); assert a == b, (B, n, a, b)
    print('fast20.count agrees with lib20.count on the random multisets tried (asserted)')
