# remarks.py : the small facts of the paper's remarks on its hypotheses, each from a short computation.
import itertools, math, numpy as np
# (1) K_2 x P_h (the ladder with h rungs): for which h is there a perfect code?  By trying every set of vertices, h up to 9.
def ladder_has(h):
    V = [(i, z) for i in (0, 1) for z in range(h)]; ix = {v: n for n, v in enumerate(V)}
    closed = [sum(1 << ix[u] for u in [(i, z), (1 - i, z)] + [(i, z2) for z2 in (z - 1, z + 1) if 0 <= z2 < h]) for i, z in V]
    return any(all(bin(c & mask).count('1') == 1 for c in closed) for mask in range(1 << len(V)))
print('K_2 x P_h has a perfect code for h = %s and none for h = %s (every set of vertices tried, h up to 9)' % ([h for h in range(1, 10) if ladder_has(h)], [h for h in range(1, 10) if not ladder_has(h)]))
# and for every odd h: the code {(0, z): z = 1 mod 4} + {(1, z): z = 3 mod 4}, checked to h = 199
def odd_code_ok(h):
    code = {(0, z) for z in range(1, h + 1) if z % 4 == 1} | {(1, z) for z in range(1, h + 1) if z % 4 == 3}
    return all(sum(1 for u in [(i, z), (1 - i, z), (i, z - 1), (i, z + 1)] if u in code) == 1 for i in (0, 1) for z in range(1, h + 1))
print('the set {(0, z): z = 1 mod 4} + {(1, z): z = 3 mod 4} is a perfect code of K_2 x P_h for every odd h up to 199: %s; for an even h up to 200: %s' % ('yes' if all(odd_code_ok(h) for h in range(1, 200, 2)) else 'NO', 'never' if not any(odd_code_ok(h) for h in range(2, 201, 2)) else 'sometimes'))
# (2) the four classes: the matrix of neighbour counts and its eigenvalues, K = 3..8
for K in range(3, 9):
    Q = np.array([[0, 1, 0, K - 1], [1, 0, 0, K - 1], [0, 0, 0, K], [1, 1, 1, K - 3]], dtype=float); ev = sorted(np.linalg.eigvals(Q).real)
    want = sorted([K, -1, -1 + math.sqrt(2), -1 - math.sqrt(2)]); assert max(abs(x - y) for x, y in zip(ev, want)) < 1e-9
print('the matrix of neighbour counts of the classes A, B, H, O has the eigenvalues k, -1, -1 + sqrt 2, -1 - sqrt 2 for k = 3..8: yes')
# (3) the graph Y on 14 vertices: its eigenvalues hold these
names = ['a1', 'a2', 'a3', 'b1', 'b2', 'b3', 'h1', 'h2', 'o1', 'o2', 'o3', 'o4', 'o5', 'o6']; ix = {n: i for i, n in enumerate(names)}
E = [('a%d' % i, 'b%d' % i) for i in (1, 2, 3)] + [('a%d' % i, 'o%d' % (2 * i - 1)) for i in (1, 2, 3)] + [('a%d' % i, 'o%d' % (2 * i)) for i in (1, 2, 3)]
E += [('h1', 'o1'), ('h1', 'o3'), ('h1', 'o5'), ('h2', 'o2'), ('h2', 'o4'), ('h2', 'o6'), ('b1', 'o3'), ('b1', 'o6'), ('b2', 'o5'), ('b2', 'o2'), ('b3', 'o1'), ('b3', 'o4')]
Y = np.zeros((14, 14))
for u, v in E: Y[ix[u], ix[v]] = Y[ix[v], ix[u]] = 1
ev = np.linalg.eigvalsh(Y); has = lambda lam, ev=ev: bool(np.min(np.abs(ev - lam)) < 1e-9)
print('Y: 14 vertices, each of degree %s; among its eigenvalues: -1: %s, -1 + sqrt 2: %s, -1 - sqrt 2: %s' % (sorted(set(int(x) for x in Y.sum(axis=0))), has(-1), has(-1 + math.sqrt(2)), has(-1 - math.sqrt(2))))
# (4) an abelian Cayley graph that passes both tests (and has no perfect code times P_3, by the theorem): the cyclic group of 552 = 8 * 3 * 23
n = 552; s1 = next(s for s in range(n) if s % 8 == 1 and s % 3 == 0 and s % 23 == 1); s2 = next(s for s in range(n) if s % 8 == 0 and s % 3 == 1 and s % 23 == 1)
S = {s1, n - s1, s2, n - s2}; assert len(S) == 4 and math.gcd(math.gcd(s1, s2), n) == 1
ev = np.array([sum(2 * math.cos(2 * math.pi * j * s / n) for s in (s1, s2)) for j in range(n)]); a = 5
print('the cyclic group of %d elements with the steps +-%d, +-%d (degree 4, connected): a^2 - 2 = %d divides %d: %s; among its eigenvalues: -1: %s, -1 + sqrt 2: %s, -1 - sqrt 2: %s' % (n, s1, s2, a * a - 2, n, n % (a * a - 2) == 0, has(-1, ev), has(-1 + math.sqrt(2), ev), has(-1 - math.sqrt(2), ev)))
