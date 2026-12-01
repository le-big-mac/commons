"""R1264: a second count of named multisets of twenty-two elements, by another arithmetic than exactn.py: for every divisor d
the integer vectors of the elements in Z[zeta_d] (lib20.elem_vecs, T18's tensor form), a random integer functional to find
the candidates among the 2^21 signings with first sign + (sums formed from the two halves of the elements), and every
candidate tested with the whole vector.  Exact: the random numbers change the running time only.  Prints the number of bad
signings and the count by the least divisor."""
import sys, time
import numpy as np
import lib20
rng = np.random.default_rng(22)
def count(B, n):
    m = len(B); half = 1 << (m - 1)
    lo_idx = np.arange(1 << 11, dtype=np.int64); hi_idx = np.arange(1 << (m - 12), dtype=np.int64)
    def sgn(idx, k): return (1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)
    SLO = sgn(lo_idx, 11)                      # signs of the elements 1..11 (element 0 has sign +)
    SHI = sgn(hi_idx, m - 12)                  # signs of the elements 12..m-1
    first = np.zeros(half, dtype=np.int64)
    for d in lib20.divisors(n):
        V = lib20.elem_vecs(B, d)
        if d == 1: w = np.ones(m, dtype=np.int64)
        else: w = V @ rng.integers(1, 1 << 20, size=V.shape[1], dtype=np.int64)
        lo = w[0] + SLO @ w[1:12]; hi = SHI @ w[12:]
        H = hi[:, None] + lo[None, :]
        cand = np.flatnonzero(H.reshape(-1) == 0)        # index = hi_index * 2^11 + lo_index
        ok = np.zeros(len(cand), dtype=bool)
        for s in range(0, len(cand), 256):
            c = cand[s:s + 256]
            S = np.concatenate([np.ones((len(c), 1), dtype=np.int64), SLO[c & 2047], SHI[c >> 11]], axis=1)
            ok[s:s + 256] = ~np.any(S @ V != 0, axis=1)
        good = cand[ok]
        new = good[first[good] == 0]; first[new] = d
    byd = {}
    for d in np.unique(first[first > 0]): byd[int(d)] = 2 * int((first == d).sum())
    return 2 * int((first > 0).sum()), byd
def crt(r, q, x, m): return (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m)
if __name__ == '__main__':
    P = [1107, 2244, 2826, 3129, 3335, 4550, 5256, 5868, 6115, 6520, 6925]
    cases = [('the row\'s best: the planner\'s multiset lifted to Z_93555, the pairs in the eleven classes modulo 11', 93555, sorted(crt(p, 8505, a, 11) for p, a in zip(P, range(11)) for _ in (0, 1)), 834014),
             ('the planner\'s multiset on Z_8505', 8505, sorted(P + P), 834012),
             ('built, |III°| = 18672, (8,6,4,2,2) modulo 5', 1215, [0, 0, 18, 18, 55, 55, 81, 81, 249, 249, 252, 252, 489, 489, 730, 730, 731, 731, 731, 731, 1000, 1000], 831804),
             ('built, |III°| = 18672, (12,4,2,2,2) modulo 5', 1215, [0, 0, 18, 18, 55, 55, 81, 81, 245, 245, 245, 245, 249, 249, 252, 252, 489, 489, 730, 730, 1000, 1000], 832428)]
    for name, n, B, want in cases:
        t0 = time.time(); c, byd = count(B, n)
        print('%s: Z_%d %s\n   bad signings %d (exactn.py had %d: %s); by the least divisor: %s; %.0f s' % (name, n, B, c, want, 'EQUAL' if c == want else 'DIFFERENT', byd, time.time() - t0), flush=True)
        assert c == want
