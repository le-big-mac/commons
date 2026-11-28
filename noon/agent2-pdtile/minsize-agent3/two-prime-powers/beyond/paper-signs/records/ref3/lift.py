# Referee of section 5: the corollary on lifting from Z_N to Z_2N, tested from the text of its proof.
import itertools, sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

t0 = time.time()


def split2(n):
    K = 0
    while n % 2 == 0:
        n //= 2
        K += 1
    return K, n


def mask_div(elems, d):
    """Phi_d divides the mask sum X^b over Z."""
    e = np.asarray(elems, dtype=np.int64)
    return not tableZ(d)[e % d].sum(axis=0).any()


na = 0
nlifts = 0
bykind = {}
for N, mmax in [(1, 9), (2, 8), (3, 7), (4, 7), (5, 6), (6, 6), (7, 5), (8, 5), (9, 5), (10, 5), (12, 5), (14, 4), (15, 4),
                (16, 4), (18, 4), (20, 4), (24, 3), (30, 3), (36, 3), (40, 3), (45, 3), (48, 3)]:
    K, Nodd = split2(N)
    newd = [d for d in divisors(2 * N) if N % d != 0]
    assert all(d % 2 ** (K + 1) == 0 and Nodd % (d // 2 ** (K + 1)) == 0 for d in newd)
    for m in range(1, mmax + 1):
        for B in multisets(N, m):
            na += 1
            bykind[N] = bykind.get(N, 0) + 1
            classes = sorted(set(x % 2 ** K for x in B))
            for r0 in classes:
                A = [k for k in range(m) if B[k] % 2 ** K == r0]
                bA = [B[k] for k in A]
                badA = bad_on(bA, Nodd)
                if badA.all():
                    print("FAIL: no good signing of the class on the odd modulus", B, N, r0)
                    sys.exit(1)
                SA = signs(len(A))
                for row in np.nonzero(~badA)[0]:
                    eps = SA[row]
                    y = []
                    for k in range(m):
                        cands = [B[k], B[k] + N]
                        low = [c for c in cands if c % 2 ** (K + 1) < 2 ** K]
                        high = [c for c in cands if c % 2 ** (K + 1) >= 2 ** K]
                        assert len(low) == 1 and len(high) == 1
                        assert abs(low[0] % 2 ** (K + 1) - high[0] % 2 ** (K + 1)) == 2 ** K
                        if k in A and eps[A.index(k)] == -1:
                            y.append(high[0])
                        else:
                            y.append(low[0])
                    assert sorted(v % N for v in y) == sorted(B)
                    assert all(0 <= v < 2 * N for v in y)
                    nlifts += 1
                    for d in newd:
                        if mask_div(y, d):
                            print("FAIL (a): Phi_%d divides the mask of the lift" % d, B, N, r0, list(eps), y)
                            sys.exit(1)
                    # and the old divisors are kept
                    for d in divisors(N):
                        assert mask_div(y, d) == mask_div(B, d)
    if time.time() - t0 > 300:
        print("time guard (a) at N =", N)
        break
print("(a): nonempty multisets on Z_N:", na, "; lifts built as in the proof (every class r0, every good signing):", nlifts,
      "; no lift has a divisor Phi_d with d | 2N, d not dividing N")
print("   multisets by N:", bykind)

# is a NAIVE lift enough?  (how often does the trivial lift y = b fail; shows that (a) has content)
nfail = 0
ntot = 0
for N in [1, 2, 3, 4, 5, 6, 8]:
    for m in range(1, 5):
        for B in multisets(N, m):
            ntot += 1
            if any(mask_div(B, d) for d in divisors(2 * N) if N % d):
                nfail += 1
print("   the trivial lift y = b has a new cyclotomic divisor for", nfail, "of", ntot, "multisets (N in 1,2,3,4,5,6,8; m <= 4)")

# (b): equal sets of sizes, for every set P of divisors of N, sizes up to smax
nb = 0
for N, smax in [(1, 10), (2, 9), (3, 8), (4, 7), (5, 6), (6, 6), (7, 5), (8, 5), (9, 5), (10, 5), (12, 4), (15, 4), (16, 4)]:
    if time.time() - t0 > 520:
        print("time guard (b) at N =", N)
        break
    dN = [d for d in divisors(N) if d != 1]
    d2N = [d for d in divisors(2 * N) if d != 1]
    for s in range(1, smax + 1):
        patsN = set()
        for B in multisets(N, s):
            patsN.add(frozenset(d for d in dN if mask_div(B, d)))
        pats2N = set()
        for B in multisets(2 * N, s):
            pats2N.add(frozenset(d for d in d2N if mask_div(B, d)))
        inN = set(P for P in pats2N if all(N % d == 0 for d in P))
        if inN != patsN:
            print("FAIL (b)", N, s, inN ^ patsN)
            sys.exit(1)
        nb += 1
print("(b): for", nb, "pairs (N, size) the patterns P (sets of divisors of N) realised with that size on Z_2N and on Z_N are the same")
print("seconds:", round(time.time() - t0))
