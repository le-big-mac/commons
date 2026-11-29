"""T14.  Recount from the definition, independent of eng.py: for every signing (all 2^m) the values of sum eps_b zeta^b at all
n-th roots of unity zeta (complex floating point); a signing is counted bad if some value has modulus below 1e-7.  Prints the
count, the largest modulus counted as 0 and the smallest modulus not counted (the gap shows that the threshold is safe)."""
import sys, numpy as np
n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2:]]; m = len(B)
k = np.arange(n); Z = np.exp(2j * np.pi * np.outer(np.array(B), k) / n)        # m x n
bad = 0; big0 = 0.0; small = 1e9
for start in range(0, 1 << m, 2048):
    idx = np.arange(start, min(start + 2048, 1 << m)); E = 1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)
    V = np.abs(E @ Z); mn = V.min(axis=1); isbad = mn < 1e-7; bad += int(isbad.sum())
    if isbad.any(): big0 = max(big0, float(mn[isbad].max()))
    if (~isbad).any(): small = min(small, float(V[V >= 1e-7].min()))
print('%s on Z_%d: bad signings %d of %d (from the definition, floating point; largest modulus taken as 0: %.2e; smallest other modulus: %.2e)' % (sorted(B), n, bad, 1 << m, big0, small))
