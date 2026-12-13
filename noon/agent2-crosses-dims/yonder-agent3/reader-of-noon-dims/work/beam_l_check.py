# beam_l_check.py (the reader's own): section 12's equation (5) followed on the REAL packing of the 3-by-3 beam (the only real packing
# there is with a side of 3 or more and k >= 2).  l(x, i, j) from its definition, for every prime p from 59 to 400 and every x in one period:
#   l = c(x + p, i, j) + c(x - p, i, j) + c~(i + p) + c~(i - p) + c~(j + p) + c~(j - p) + c(x, i, j),  c~ = odd continuation in that direction.
# Claims: a l + (sum of l over the neighbours in the square) = a + v_p(i) + v_p(j) exactly (a = 3); for p = 3, 5 (mod 8) l is 1 at the corners,
# -1 at the edge cells, 1 in the middle (q = 0, 2, 0); for p = 1, 7 (mod 8) l = 1 everywhere.
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))
cen = {0: {(1, 1), (3, 3)}, 1: {(1, 3), (3, 1)}, 2: {(2, 2)}}
c = lambda x, i, j: 1 if (i, j) in cen[x % 3] else 0
def cont(get, zz):                 # side 3: m = 4, period 8
    r = zz % 8
    if r in (0, 4): return 0
    return get(r) if r < 4 else -get(8 - r)
wcol = [0, 1, 1, 1, 0, -1, -1, -1]; v = lambda p, z: wcol[(z + p) % 8] + wcol[(z - p) % 8]
n = 0; kinds = {}
for p in range(59, 401):
    if not isprime(p): continue
    for x in range(3):
        l = {}
        for i in (1, 2, 3):
            for j in (1, 2, 3):
                l[(i, j)] = c(x + p, i, j) + c(x - p, i, j) + cont(lambda z: c(x, z, j), i + p) + cont(lambda z: c(x, z, j), i - p) + cont(lambda z: c(x, i, z), j + p) + cont(lambda z: c(x, i, z), j - p) + c(x, i, j)
        for (i, j) in l:
            lhs = 3 * l[(i, j)] + sum(l.get((i + di, j + dj), 0) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            assert lhs == 3 + v(p, i) + v(p, j), (p, x, i, j)
        shape = tuple(l[(i, j)] for i in (1, 2, 3) for j in (1, 2, 3))
        assert shape == ((1, -1, 1, -1, 1, -1, 1, -1, 1) if p % 8 in (3, 5) else (1,) * 9), (p, x, shape)
        n += 1
    kinds[p % 8] = kinds.get(p % 8, 0) + 1
print('the 3-by-3 beam, its real packing, primes from 59 to 400 (by class mod 8: %s), each x of a period: equation (5) held exactly in all %d cases; l = (1, -1, 1 / -1, 1, -1 / 1, -1, 1) for p = 3, 5 mod 8 and l = 1 for p = 1, 7 mod 8' % (dict(sorted(kinds.items())), n))
