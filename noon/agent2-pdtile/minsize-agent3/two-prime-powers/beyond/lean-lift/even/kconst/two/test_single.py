"""Theorem C's two bounds for one prime, in the form used in result.md section 7, on decorations D on Z_(p^a):
with B = D and a heavy 0, a level i is live if some class modulo p^(i-1) of B has all its p classes modulo p^i
occupied; its rank j is its position among the live levels.  Tested for every live level d = p^i with rank j:
   same type:  P(v_d exists and v_d != v_1) <= e(p, j) = 2^-((j+1)(p-1)-2)   (17/128 for p = 3, j = 1)
   other type: P(v_d exists) <= f(p, j) = 2^-(j(p-1)-1)
and the descent: every value is v_1 or the value at a live level.   usage: test_single.py seed"""
import sys, itertools, random
from fractions import Fraction
import numpy as np
from kval import values

def e(p, j):
    if p == 3 and j == 1: return Fraction(17, 128)
    return Fraction(1, 2 ** ((j + 1) * (p - 1) - 2))
def f(p, j): return Fraction(1, 2 ** (j * (p - 1) - 1))

cnt = dict(dec=0, live=0, same=0, other=0, novalue=0, eq_same=0, eq_other=0, descent=0)
worst = {}
def one(p, a, D):
    L = p ** a; D = [x % L for x in D]; r = len(D)
    ds, ok, val = values(L, D); n2 = ok[0].shape[0]; v1 = val[0]
    occ = set(D) | {0}; cnt['dec'] += 1
    live = []
    for i in range(1, a + 1):
        q1 = p ** (i - 1); q = p ** i; res = {x % q for x in occ}
        if any(all((c + t * q1) in res for t in range(p)) for c in range(q1)): live.append(i)
    covered = np.zeros(n2, dtype=bool)                      # descent
    for i in range(1, a + 1):
        k = ds.index(p ** i)
        notold = ok[k] & (val[k] != v1)
        for i2 in live:
            k2 = ds.index(p ** i2); notold &= ~(ok[k2] & (val[k2] == val[k]))
        assert not notold.any(), ("descent fails", p, a, D, i)
        cnt['descent'] += 1
    for j, i in enumerate(live, start=1):
        k = ds.index(p ** i); cnt['live'] += 1
        if not ok[k].any(): cnt['novalue'] += 1; continue
        par = int((val[k][ok[k]][0] - r) % 2)
        if par == 0:
            sh = Fraction(int((ok[k] & (val[k] != v1)).sum()), n2); cnt['same'] += 1
            assert sh <= e(p, j), ("same-type bound fails", p, a, D, i, j, sh)
            cnt['eq_same'] += sh == e(p, j)
            worst[('s', p, j)] = max(worst.get(('s', p, j), Fraction(0)), sh)
        else:
            sh = Fraction(int(ok[k].sum()), n2); cnt['other'] += 1
            assert sh <= f(p, j), ("other-type bound fails", p, a, D, i, j, sh)
            cnt['eq_other'] += sh == f(p, j)
            worst[('o', p, j)] = max(worst.get(('o', p, j), Fraction(0)), sh)

if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1]))
    for p, a, rmax in ((3, 1, 12), (3, 2, 8), (3, 3, 4), (5, 1, 9), (5, 2, 4), (7, 1, 7)):
        for r in range(0, rmax + 1):
            for D in itertools.combinations_with_replacement(range(1, p ** a), r): one(p, a, list(D))
    print("exhaustive done", cnt, flush=True)
    shaped = [(3, 3, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18]), (3, 3, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 9, 9, 18, 18, 18, 18]), (3, 2, [1, 2, 3, 6]),
              (3, 3, [1, 1, 2, 2, 3, 6, 9, 18]), (3, 2, [1, 4, 7, 2, 5, 8, 3, 6]), (3, 2, [1, 4, 7, 2, 5, 8, 3, 3, 6, 6]), (3, 3, [1, 10, 19, 2, 11, 20, 3, 6, 9, 18]),
              (5, 2, [1, 1, 2, 2, 3, 3, 4, 4, 5, 10, 15, 20]), (5, 2, [1, 2, 3, 4, 5, 5, 10, 10, 15, 15, 20, 20]), (3, 4, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18, 27, 54]),
              (3, 2, [1, 1, 4, 4, 7, 7, 2, 2, 5, 5, 8, 8, 3, 6]), (3, 3, [3, 3, 6, 6, 9, 9, 18, 18, 1, 1, 2, 2, 1, 2])]
    for p, a, D in shaped: one(p, a, D)
    for p, a in ((3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)):
        L = p ** a
        for _ in range(250):
            r = rnd.randint(5, 12); s = rnd.random()
            if s < 0.3: D = [rnd.randrange(L) for _ in range(r)]
            elif s < 0.6:
                pool = [rnd.randrange(1, L) for _ in range(rnd.randint(2, 5))]; D = [rnd.choice(pool) for _ in range(r)]
            else:        # tree-like: residues t*p^(j-1), with multiplicities 1, 2 or 4
                D = []
                while len(D) < r:
                    j = rnd.randint(1, a); mult = rnd.choice((1, 2, 2, 4))
                    for t in range(1, p): D += [t * p ** (j - 1)] * mult
                D = D[:14]
            one(p, a, D)
    print("all done", cnt)
    for k in sorted(worst): print(f"   type {k[0]}, p = {k[1]}, rank {k[2]}: largest share {worst[k]}, bound {e(k[1], k[2]) if k[0] == 's' else f(k[1], k[2])}")
    print("NO FAILURE")
