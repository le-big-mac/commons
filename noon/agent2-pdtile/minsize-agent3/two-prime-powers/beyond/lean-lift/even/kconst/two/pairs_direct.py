"""Direct exact K_same of a decoration made of PAIRS (two equal elements at each listed residue), without the product
statement: the sum of a pair is -2, 0, 2 with weights 1, 2, 1 (of 4); all configurations of the sums are listed, the
integer values at every divisor found by reduction modulo Phi_d, and the distinct values counted.
usage: pairs_direct.py L c1,c2,...   (expected value given as a third argument p/q is compared)"""
import sys, itertools
from fractions import Fraction
import numpy as np
from kval import redmat, divisors

def run(L, C, chunk=40000):
    n = len(C); ds = divisors(L); Rs = [redmat(L, d)[:, C] for d in ds]
    total = 0                                     # sum over configurations of weight * #distinct values, weight in units of 4^-n
    it = itertools.product((-2, 0, 2), repeat=n)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk: break
        S = np.array(blk, dtype=np.int64).T       # n x N
        w = 2 ** (S == 0).sum(axis=0)             # weight 2 for each zero sum
        oks = []; vals = []
        for R in Rs:
            W = R @ S
            ok = ~np.any(W[1:] != 0, axis=0) if W.shape[0] > 1 else np.ones(S.shape[1], dtype=bool)
            new = ok.copy()
            for o2, v2 in zip(oks, vals): new &= ~(o2 & (v2 == -W[0]))
            oks.append(ok); vals.append(-W[0])
            total += int((w * new).sum())
    return Fraction(total, 4 ** n)

if __name__ == '__main__':
    L = int(sys.argv[1]); C = [int(x) for x in sys.argv[2].split(',')]
    k = run(L, C)
    msg = ""
    if len(sys.argv) > 3:
        msg = "  expected " + sys.argv[3] + (": EQUAL" if k == Fraction(sys.argv[3]) else ": DIFFERENT")
    print(f"Z_{L}, pairs at {C} ({2 * len(C)} elements): K_same = {k} = {float(k):.9f}{msg}")
