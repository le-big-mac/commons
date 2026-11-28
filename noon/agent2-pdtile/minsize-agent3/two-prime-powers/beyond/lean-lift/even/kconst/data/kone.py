"""K_same and K_other of given decorations, with what each divisor adds.  usage: kone.py N b1,b2,... [N b1,...]..."""
import sys, itertools
from fractions import Fraction
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shares')
from minshare import red_matrix
def analyse(n, D):
    r = len(D); R, blocks = red_matrix(n)
    E = np.array(list(itertools.product((1, -1), repeat=r)), dtype=np.int64).T; n2 = E.shape[1]
    V = R[:, D] @ E
    M = np.full((len(blocks), n2), 10**6, dtype=np.int64); ds = []
    for i, (start, k, d) in enumerate(blocks):
        blk = V[start:start + k]; ds.append(d)
        isint = ~np.any(blk[1:] != 0, axis=0) if k > 1 else np.ones(n2, dtype=bool)
        M[i, isint] = blk[0][isint]
    order = np.argsort(ds); ds = [ds[i] for i in order]; M = M[order]          # divisors increasing
    out = []
    seen = np.zeros((0, n2), dtype=np.int64)
    tot_s = Fraction(0); tot_o = Fraction(0)
    for i, d in enumerate(ds):
        v = M[i]; ok = v != 10**6
        new = ok.copy()
        for j in range(i): new &= (M[j] != v)
        par = (v - r) % 2 == 0
        s = Fraction(int((new & par).sum()), n2); o = Fraction(int((new & ~par).sum()), n2)
        tot_s += s; tot_o += o
        if s or o: out.append(f"d={d}: same {s}, other {o}")
    return tot_s, tot_o, out
if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        n = int(a[i]); D = [int(x) for x in a[i + 1].split(',')]
        s, o, out = analyse(n, D)
        print(f"Z_{n} D={D} (r={len(D)}): K_same = {s} = {float(s):.6f}, K_other = {o} = {float(o):.6f};  new values first met at " + "; ".join(out))
