"""T22: exact sets of bad signings of a multiset of M elements on Z_n by divisor (T20's fast20.py, with the divisors
taken eight at a time so that twenty-two elements stay below 1 GB).  For every divisor d the integer vector of each
element (lib22.elem_vecs, T18's tensor form) is dotted with a random integer functional; the 2^(M-1) signed sums of
these values are formed in float64 by one matrix product (all values are integers below 2^50 in absolute value, so
the products are exact); a signing whose value is 0 is then tested with the whole integer vector.  So the sets are
exact; the random numbers change the running time only."""
import numpy as np
import lib22
_A = {}; _rng = np.random.default_rng(2026120122)
def signsf(m):
    if m not in _A:
        _A.clear()
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.float64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _A[m] = A
    return _A[m]
def bad_sets(B, n, divs=None, chunk=8):
    """dict d -> boolean vector over the signings with first sign + (bad at d), for the divisors d of n (d = 1: sum 0)"""
    m = len(B); A = signsf(m); divs = lib22.divisors(n) if divs is None else divs
    out = {}
    if 1 in divs: out[1] = (A.sum(axis=1) == 0)
    dl = [d for d in divs if d > 1]
    for s in range(0, len(dl), chunk):
        Vs = {d: lib22.elem_vecs(B, d) for d in dl[s:s + chunk]}; cols = []
        for d, V in Vs.items():
            v = _rng.integers(1, 1 << 21, size=V.shape[1], dtype=np.int64); w = V @ v
            assert np.abs(w).max() * m < 2 ** 50
            cols.append(w.astype(np.float64))
        H = A @ np.array(cols).T
        for k, d in enumerate(Vs):
            cand = np.nonzero(H[:, k] == 0)[0]; ok = np.zeros(len(A), dtype=bool)
            step = max(16, (1 << 25) // Vs[d].shape[1])            # rows at a time, so that the exact product stays below 256 MB
            for c0 in range(0, len(cand), step):
                c = cand[c0:c0 + step]
                ok[c] = ~np.any(A[c].astype(np.int64) @ Vs[d] != 0, axis=1)
            out[d] = ok
        del H
    return out
def count(B, n, detail=False):
    bs = bad_sets(B, n); tot = np.zeros(1 << (len(B) - 1), dtype=bool); det = {}
    for d in sorted(bs):
        det[d] = 2 * int((bs[d] & ~tot).sum()); tot |= bs[d]
    return (2 * int(tot.sum()), {d: c for d, c in det.items() if c}) if detail else 2 * int(tot.sum())
if __name__ == '__main__':
    import time
    tests = [([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835, 219190),
             ([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, 57604),
             ([1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135, 15210)]
    for B, n, want in tests:
        t = time.time(); c = count(B, n); c2 = lib22.count(B, n)
        print(n, len(B), c, c2, want, 'EQUAL' if c == want == c2 else 'DIFFERENT', '%.1f s' % (time.time() - t)); assert c == want == c2
    rr = np.random.default_rng(7)
    for n in (35, 175, 245, 385, 105, 315, 135, 77, 85):
        for m in (10, 12, 13):
            for _ in range(4):
                B = [int(x) for x in rr.integers(0, n, size=m)]
                if rr.random() < 0.5: B = [B[i // 2 * 2] for i in range(m)]
                a = count(B, n); b = lib22.count(B, n); assert a == b, (B, n, a, b)
    print('fast22.count agrees with lib22.count on the random multisets tried (asserted)')
    REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    B = sorted(x for x in REC for _ in (0, 1)); t = time.time(); c, det = count(B, 93555, detail=True)
    print('the record on Z_93555: %d bad signings (fast22, every signing, every divisor; %.0f s); by least divisor: %s' % (c, time.time() - t, det)); assert c == 836930
