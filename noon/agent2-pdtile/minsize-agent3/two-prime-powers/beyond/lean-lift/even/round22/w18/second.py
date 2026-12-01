"""W18: a second count of |Z(C)|, by a program that shares no code with w18lib/lib18: the vectors of the powers x^b modulo the
cyclotomic polynomial of each divisor d are those of recount16.py (agent3's counter for sixteen elements: polynomial division, no
tensor products, no random functional); a signing is bad at d when its signed sum of these integer vectors is the zero vector;
Z(C) is then taken from the definition (bad at some 3^j e, j >= 1, and at no divisor of e).  All signings (both signs).
Also the number of bad signings, of those outside sum 0, and |Z(C) and N'(C)|."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import recount16
def zcount(C, n):
    m = len(C); N = 1 << m
    idx = np.arange(N, dtype=np.int64)
    S = (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)      # all 2^m signings
    divs = recount16.divisors(n); bad = {}
    for d in divs:
        R = recount16.reduced(d)[np.array(C) % d]          # m x phi(d)
        b = np.ones(N, dtype=bool)
        for s in range(0, N, 16384):
            b[s:s + 16384] = ~np.any(S[s:s + 16384] @ R != 0, axis=1)
        bad[d] = b
    Z = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); Bad = np.zeros(N, dtype=bool)
    for d in divs:
        Bad |= bad[d]
        if d % 3 and d > 1: Np |= bad[d]
        if d % 3 == 0:
            e = d
            while e % 3 == 0: e //= 3
            ok = bad[d].copy()
            for g in divs:
                if e % g == 0: ok &= ~bad[g]
            Z |= ok
    Np &= ~bad[1]
    return int(Z.sum()), int(Bad.sum()), int((Bad & ~bad[1]).sum()), int((Z & Np).sum()), int(Np.sum())
if __name__ == '__main__':
    import ast
    for line in open(sys.argv[1]):
        if not line.strip() or line.startswith('#'): continue
        name, n, C = line.split('|'); n = int(n); C = ast.literal_eval(C.strip())
        z, b, o, zn, npr = zcount(C, n)
        print(name.strip(), '| Z_%d' % n, C, "| |Z(C)| =", z, '; bad signings', b, '; outside sum 0', o, "; |N'(C)|", npr, "; |Z(C) and N'(C)|", zn, flush=True)
