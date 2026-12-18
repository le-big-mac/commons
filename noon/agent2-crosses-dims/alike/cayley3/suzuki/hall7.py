"""hall7.py -- a finite check behind a general statement (17 December 2026; the lemma is graphs.py's "WHY THESE").

Let G be a SOLVABLE group whose number of elements is divisible by 7 and not by 49, and K a subgroup of G that has all the other prime
powers of that number (a Hall subgroup: it exists in a solvable group).  K has 7 cosets, 7 does not divide |K|, so by the lemma a filled
Cayley graph of G has -1 + root 2 and -1 - root 2 among the eigenvalues of the graph on those 7 cosets.  G moves the 7 cosets as a
solvable group that can take any coset to any other, and such a group of prime degree 7 lies, in suitable numbering of the cosets by
0..6, in the group of the 42 maps y -> a y + b modulo 7 (a not 0) [Galois; to be cited in the write-up, taken from memory here].
So the three steps of the connection set act on the 7 cosets as such maps:
  kind I   three involutions: each acts as the identity or as one of the 7 maps y -> -y + b;
  kind II  an involution (as before) and an element x with its inverse: x acts as any of the 42 maps, x^-1 as its inverse.
For every such choice this program takes the 7 by 7 matrix M of the coset graph (M[y][s(y)] += 1 for each step s) and works out
det(M^2 + 2M - I) in whole numbers (exactly, by fractions).  If it is not 0 the roots are missing.  It prints how many choices
there are of each kind and how many have det = 0."""
from fractions import Fraction
from itertools import product
def det(m):
    m = [[Fraction(x) for x in r] for r in m]; n = len(m); d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None: return Fraction(0)
        if p != c: m[c], m[p] = m[p], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            if f:
                for k in range(c, n): m[r][k] -= f * m[c][k]
    return d
def mat(maps):
    M = [[0] * 7 for _ in range(7)]
    for (a, b) in maps:
        for y in range(7): M[y][(a * y + b) % 7] += 1
    assert all(M[i][j] == M[j][i] for i in range(7) for j in range(7)); return M
def test(M):
    M2 = [[sum(M[i][k] * M[k][j] for k in range(7)) + 2 * M[i][j] - (1 if i == j else 0) for j in range(7)] for i in range(7)]; return det(M2)
inv_maps = [(1, 0)] + [(6, b) for b in range(7)]          # the identity and the 7 maps y -> -y + b: the maps whose square is the identity
allmaps = [(a, b) for a in range(1, 7) for b in range(7)]; assert all(((a * a) % 7 == 1 and (a * b + b) % 7 == 0) == ((a, b) in inv_maps) for a, b in allmaps)
def inverse(a, b):
    ai = pow(a, 5, 7); return (ai, (-ai * b) % 7)
assert all(((a * inverse(a, b)[0]) % 7, (a * inverse(a, b)[1] + b) % 7) == (1, 0) for a, b in allmaps)
zero1 = [t for t in product(inv_maps, repeat=3) if test(mat(t)) == 0]; n1 = len(inv_maps) ** 3
zero2 = [(s, x) for s in inv_maps for x in allmaps if test(mat([s, x, inverse(*x)])) == 0]; n2 = len(inv_maps) * len(allmaps)
print('kind I: %d choices of three maps (the identity or y -> -y + b); with det(M^2 + 2M - I) = 0: %d %s' % (n1, len(zero1), zero1[:3] if zero1 else ''))
print('kind II: %d choices (the involution: the identity or y -> -y + b; x: any of the 42 maps): with det = 0: %d %s' % (n2, len(zero2), zero2[:3] if zero2 else ''))
# a control that the test can say "0": the matrix of a graph that has the roots (a path-like 7-point matrix would not do; so: M = diag block with eigenvalue -1 + root 2)
C = [[-1, 1, 0, 0, 0, 0, 0], [1, -1, 1, 0, 0, 0, 0], [0, 1, -1, 0, 0, 0, 0]] + [[0] * 7 for _ in range(4)]          # the block [[-1,1,0],[1,-1,1],[0,1,-1]] has the eigenvalues -1 and -1 +- root 2
print('control: a made-up matrix that has -1 + root 2 and -1 - root 2: det = %s (0 is wanted); the identity matrix: det = %s (2^7 = 128 is wanted)' % (test(C), test([[1 if i == j else 0 for j in range(7)] for i in range(7)])))
