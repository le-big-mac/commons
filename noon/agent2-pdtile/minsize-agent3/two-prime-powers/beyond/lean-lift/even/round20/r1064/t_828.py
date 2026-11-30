r"""R1064, after the second looks: the first referee's pair with FOUR sign patterns on Z_6891885 = 81*5*7*11*13*17, counted by a
program of my own at the level of the two classes (the modulus is too large for a count over twenty elements).
How it counts.  If all elements of a class are congruent modulo q, where q | d and gcd(q, d/q) = 1, then the sum of a signing
at a primitive d-th root is a root of unity times its sum at a primitive (d/q)-th root (the Chinese remainder theorem), so
the signing is bad at d exactly if it is bad at d/q.  ASSERTED here: X is congruent modulo 7*11*13*17 and Y modulo 5.  So
"eta bad at d" is "eta bad at gcd(d, 405)" and "kappa bad at d" is "kappa bad at d without its factor 5".  Badness itself is
exact (lib20.elem_vecs: integer vectors; a signing is bad iff its signed sum of vectors is 0).  The two sets are those of
t_pairs.py: P = pairs bad at one common d with 3 | d, NOT both bad at the part e of d prime to 3, sum of the pair not 0
(the set that the proof of Lemma A counts); P+ = pairs bad at one common d with 3 | d and at no common divisor prime to 3."""
import numpy as np
import lib20, t_iii, t_pairs
n = 81 * 5 * 7 * 11 * 13 * 17; Q = 7 * 11 * 13 * 17
X = [0, 0, 1837836, 1837836, 3675672, 3675672, 4747743, 4747743, 1225224, 1225224]
Y = [4959955, 1540540, 5432350, 2854930, 3024385, 157795]
assert n == 6891885 and len(set(x % Q for x in X)) == 1 and len(set(y % 5 for y in Y)) == 1
SX, SY = t_pairs.SX, t_pairs.SY
def bad(C, d, S):
    if d == 1: return S.sum(axis=1) == 0
    return ~np.any(S @ lib20.elem_vecs(C, d) != 0, axis=1)
BX = {d: bad(X, d, SX) for d in lib20.divisors(405)}
ny = 81 * Q; BY = {d: bad(Y, d, SY) for d in lib20.divisors(ny)}
def bx(d): return BX[int(np.gcd(d, 405))]
def by(d):
    while d % 5 == 0: d //= 5
    return BY[d]
# a check of the reduction on divisors small enough to test directly: bad at d from the definition equals the reduced test
chk = 0
for d in lib20.divisors(n):
    if d <= 20000:
        assert (bad(X, d, SX) == bx(d)).all() and (bad(Y, d, SY) == by(d)).all(); chk += 1
fx = t_iii.class_facts([x % 405 for x in X], 405); fy = t_iii.class_facts([y % ny for y in Y], ny)
sX = SX.sum(axis=1); sY = SY.sum(axis=1)
P = np.zeros((1024, 64), dtype=bool); G = P.copy(); Qd = P.copy()
for d in lib20.divisors(n):
    both = np.outer(bx(d), by(d))
    if d % 3: G |= both; continue
    e = d
    while e % 3 == 0: e //= 3
    P |= both & ~np.outer(bx(e), by(e)); Qd |= both
nz = (sX[:, None] + sY[None, :]) != 0
P &= nz; Pp = Qd & ~G & nz
num = 2 * (252 + fx['Np']) + fy['Zge'] * (fx['Ostar'] + fx['Np']); nump = 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']
print('Z_%d: X = %s, Y = %s' % (n, X, Y))
print('X: 3-split %s at level %d, |O*(X)| = %d, |N\'(X)| = %d; Y: 3-split %s at level %d, |O(Y)| = %d at v_3 = %s, |Z>=(Y)| = %d: case (C2a)' % (fx['sp'], fx['j'], fx['Ostar'], fx['Np'], fy['sp'], fy['j'], fy['O'], sorted(fy['vO']), fy['Zge']))
print('the reduction checked against the direct test on the %d divisors of the modulus that are at most 20000 (asserted)' % chk)
print('the set that the proof of Lemma A counts: %d pairs (the number of case (C2a) with these values: %d); the set P+ of Lemma A+: %d pairs (its number: %d)' % (int(P.sum()), num, int(Pp.sum()), nump))
for i in np.nonzero(bx(5) & (sX != 0))[0]:
    print('  the signing of N\'(X) with sum %d: partners of sum 0 in the first set: %d, in P+: %d' % (sX[i], int((P[i] & (sY == 0)).sum()), int((Pp[i] & (sY == 0)).sum())))
assert fy['O'] == 2 and len(fy['vO']) == 1 and min(fy['vO']) <= fx['j'] and int(P.sum()) <= num <= 828 and int(Pp.sum()) <= nump <= 824
