# two-rings.py [PMAX] : a check by brute force of a statement that is proved by hand in the write-up (section 14, "two rings").
# STATEMENT.  Let p be an odd prime and X a graph on 2p points, every point with k neighbours, 2 <= k <= p - 1, that has a symmetry of order p.
# Then X cannot be packed in 3, 4, 5 or 6 layers.  (A graph with all points alike on 2p points has a symmetry of order p.)
# The argument: such a symmetry turns the points in two rings of p (if it turns one ring and fixes p points, a fixed point is joined to all
# of the ring or to none of it; all needs k >= p; none leaves the ring a circulant by itself, which the theorem forbids).  With two rings
# the graph is given by three sets L, R, M of numbers modulo p: (x, 0) ~ (x + l, 0), (x, 1) ~ (x + r, 1), (x, 0) ~ (x + m, 1); L = -L, R = -R,
# |L| + |M| = |R| + |M| = k.  Its eigenvalues are those of p matrices of 2 by 2, B_j = [[sum of w^(j l), conj sum of w^(j m)], [.., sum of
# w^(j r)]], w = exp(2 pi i/p).  B_0 has the whole numbers k and |L| - |M|.  The others have their entries in the field of the p-th roots
# of unity and go over into one another under its symmetries.  The numbers that a packing needs, -1 - 2 cos(j pi/(h + 1)), are not in that
# field (they want sqrt 2, sqrt 5, sqrt 3 or a cubic number; the two exceptions are below), so their polynomial over the rationals must
# BE the polynomial of every B_j:
#   h = 3: x^2 + 2x - 1 for every j, so sum of w^(j l) + sum of w^(j r) = -2 for every j not 0, which makes L and R ALL the numbers but 0;
#          then -1, which is needed too, must be an eigenvalue of B_0, so M is all numbers, and B_j has (x + 1)^2 after all;
#   h = 4: two different polynomials (x^2 + 3x + 1 and x^2 + x - 1) are needed and all B_j have the same;
#   h = 5: x^2 + 2x - 2 for every j, and then -2, -1 and 0 must all be eigenvalues of B_0, which has two;
#   h = 6: cubic numbers cannot be eigenvalues of 2 by 2 matrices over that field.
# The exceptions: sqrt 5 IS in the field for p = 5, and the cubic numbers are for p = 7.  There the count of the layers decides: the number
# of points, 10 or 14, would have to be a multiple of D(k, 4) or of D(k, 6), and it is not (printed below).
# (The referee of the paper made the statement as strong as this: no exception, and k up to p - 1; its thirteenth report.)
# HERE: for the primes up to PMAX (13 if none is given) and every k, EVERY graph of this kind (all L, R, M; for the larger ones M is
# shifted so that its least element is 0) and its 2p eigenvalues from the whole 2p by 2p matrix: how many graphs have ALL the numbers that
# h layers need among their eigenvalues?  The statement says: none for k <= p - 1, outside the two exceptions.
import sys, math, itertools
import numpy as np
def sym_sets(p, size):                      # the subsets L of the nonzero numbers modulo p with L = -L and |L| = size
    if size % 2: return []
    half = range(1, (p + 1) // 2); return [tuple(sorted(sum(([a, p - a] for a in c), []))) for c in itertools.combinations(half, size // 2)]
def need(h): return [-1 - 2 * math.cos(j * math.pi / (h + 1)) for j in range(1, h + 1)]
from fractions import Fraction
def divisor(k, h):                          # the shares of the layers: (k + 1) p_z + p_(z-1) + p_(z+1) = 1; D = their least common denominator
    M = [[Fraction(0)] * (h + 1) for _ in range(h)]
    for z in range(h):
        M[z][z] = Fraction(k + 1); M[z][h] = Fraction(1)
        if z: M[z][z - 1] = Fraction(1)
        if z + 1 < h: M[z][z + 1] = Fraction(1)
    for i in range(h):
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(h):
            if r != i and M[r][i] != 0: M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return math.lcm(*[M[z][h].denominator for z in range(h)])
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
for p_, h_ in ((5, 4), (7, 6)): print('the exception p = %d, h = %d: D(k, %d) for k = 2..%d is %s; none divides %d: %s' % (p_, h_, h_, p_ - 1, ', '.join(str(divisor(k_, h_)) for k_ in range(2, p_)), 2 * p_, all((2 * p_) % divisor(k_, h_) for k_ in range(2, p_))))
for p in [q for q in (3, 5, 7, 11, 13, 17, 19, 23) if q <= PMAX]:
    for k in range(2, p + 1):
        counts = {h: 0 for h in (3, 4, 5, 6)}; total = 0; some = {h: 0 for h in (3, 4, 5, 6)}
        for m in range(0, k + 1):
            if (k - m) % 2 or m > p or k - m > p - 1: continue
            Ls = sym_sets(p, k - m); Ms = list(itertools.combinations(range(p), m))
            if p >= 11 and len(Ls) ** 2 * len(Ms) > 400000: Ms = [M for M in Ms if not M or M[0] == 0]          # a shift of the second ring brings the least of M to 0
            for L in Ls:
                for R in Ls:
                    for M in Ms:
                        A = np.zeros((2 * p, 2 * p))
                        for x in range(p):
                            for l in L: A[x, (x + l) % p] = 1
                            for r in R: A[p + x, p + (x + r) % p] = 1
                            for mm in M: A[x, p + (x + mm) % p] = 1; A[p + (x + mm) % p, x] = 1
                        assert np.allclose(A, A.T) and (A.sum(axis=1) == k).all(); ev = np.linalg.eigvalsh(A); total += 1
                        for h in counts:
                            hit = [np.min(np.abs(ev - x)) < 1e-8 for x in need(h)]
                            if all(hit): counts[h] += 1
                            if any(hit[i] for i, x in enumerate(need(h)) if abs(x - round(x)) > 1e-9): some[h] += 1
        claim = {3: k <= p - 1, 4: k <= p - 1 and p != 5, 5: k <= p - 1, 6: k <= p - 1 and p != 7}
        bad = [h for h in counts if claim[h] and counts[h]]
        print('p = %2d, k = %2d: %6d graphs; with every needed number for 3, 4, 5, 6 layers: %s; with at least one of the irrational ones: %s; %s'
              % (p, k, total, ' '.join(str(counts[h]) for h in (3, 4, 5, 6)), ' '.join(str(some[h]) for h in (3, 4, 5, 6)), 'FAILS for h = %s' % bad if bad else 'the eigenvalues say so for h = %s' % (','.join(str(h) for h in counts if claim[h]) or 'none (k is too large)')), flush=True)
