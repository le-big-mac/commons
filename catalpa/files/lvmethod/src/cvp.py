# cvp.py: all the points of a lattice within a radius of a target, by enumeration in an LLL-reduced basis (numpy only).
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lll import lll, gso
def enumerate_close(Bred, t, R2, limit=200000, maxsol=50):
    Bs, mu, nrm = gso(Bred); n = Bred.shape[0]; tau = np.array([(t @ Bs[i]) / nrm[i] for i in range(n)]); proj = sum(tau[i] * Bs[i] for i in range(n)); perp = float((t - proj) @ (t - proj))
    sols = []; c = np.zeros(n); count = [0]
    def rec(i, left):
        if count[0] > limit or len(sols) >= maxsol: return
        if i < 0: sols.append((perp + (R2 - perp - left), c.copy())); return
        y = tau[i] - sum(c[j] * mu[j, i] for j in range(i + 1, n)); w = np.sqrt(max(left, 0.0) / nrm[i]); lo = int(np.ceil(y - w)); hi = int(np.floor(y + w))
        cands = sorted(range(lo, hi + 1), key=lambda z: abs(z - y))
        for z in cands:
            count[0] += 1; c[i] = z; rec(i - 1, left - (y - z) ** 2 * nrm[i])
        c[i] = 0
    rec(n - 1, R2 - perp); sols.sort(key=lambda s: s[0]); return sols, count[0], perp
