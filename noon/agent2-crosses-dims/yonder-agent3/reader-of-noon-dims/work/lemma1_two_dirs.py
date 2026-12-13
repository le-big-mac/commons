# lemma1_two_dirs.py (the reader's own): section 12's "Lemma 1 carries over" for two bounded directions, on random whole-numbered f:
#   ((A + I)^p f)(x, z1, z2) = sum_s f(x + p s, z1, z2) + f~1(x, z1 + p, z2) + f~1(x, z1 - p, z2) + f~2(x, z1, z2 + p) + f~2(x, z1, z2 - p) + f(x, z1, z2)  (mod p)
# with f~i the odd continuation in the i-th bounded direction alone.  Group: Z_L with a random symmetric step set, or one point (k = 0).
import random, itertools, sys
random.seed(11)
def cont(get, h, zz):                       # get(z) for 1 <= z <= h
    m = h + 1; r = zz % (2 * m)
    if r in (0, m): return 0
    return get(r) if r < m else -get(2 * m - r)
tests = bad = 0
for L in (1, 2, 3, 4, 5, 6, 7):
    for trial in range(4):
        half = list(range(1, L // 2 + 1)); S = set()
        if L > 1:
            for s in random.sample(half, random.randint(1, len(half))): S.add(s % L); S.add((-s) % L)
        S = sorted(S)
        for h1, h2 in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (2, 6)):
            for p in (2, 3, 5, 7, 11, 13):
                f = {(x, i, j): random.randint(-4, 4) for x in range(L) for i in range(1, h1 + 1) for j in range(1, h2 + 1)}
                g = dict(f)
                for _ in range(p):
                    g = {(x, i, j): g[(x, i, j)] + sum(g[((x + s) % L, i, j)] for s in S) + sum(g.get((x, i + di, j + dj), 0) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))) for (x, i, j) in g}
                ok = True
                for (x, i, j) in f:
                    rhs = sum(f[((x + p * s) % L, i, j)] for s in S) + f[(x, i, j)]
                    rhs += cont(lambda z: f[(x, z, j)], h1, i + p) + cont(lambda z: f[(x, z, j)], h1, i - p)
                    rhs += cont(lambda z: f[(x, i, z)], h2, j + p) + cont(lambda z: f[(x, i, z)], h2, j - p)
                    if (g[(x, i, j)] - rhs) % p: ok = False
                tests += 1; bad += not ok
print('Lemma 1 with two bounded directions: %d trials (cycles of 1 to 7 points with random step sets, eight rectangles, primes 2 to 13, random f): %d differ' % (tests, bad))
