"""groups.py NAME -- a finite group as permutations, with its table of products, for the search of its Cayley graphs with three neighbours.

NAME is one of
  PGL2_7, PGL2_13, PSL2_7, PSL2_13, PSL2_11   fractional linear maps of the line over the field of p elements with a point at infinity;
  PSL2_8                                      the same over the field of 8 elements (all of them: over a field of 2^k elements PSL = PGL);
  Sz8                                         the Suzuki group of the field of 8 elements, from Suzuki's 4 by 4 matrices (his S(a,b), M(k) and T,
                                              as in Huppert and Blackburn, Finite Groups III, chapter XI, section 3), acting on the 65 points of
                                              his ovoid.  The formulas are typed from memory: what makes the group the right one is checked
                                              below, not trusted (its order, that it moves any two points to any two, its elements by order).
build(NAME) returns a dictionary:
  P     the elements, one row each, a permutation of the points (row i takes point x to P[i][x]); element 0 is the identity
  M     the table of products: M[i][j] is the element "first i, then j"
  inv   the inverse of each element;  order  the order of each element
Run as a program it prints what it checked."""
import sys, itertools
import numpy as np

# ---------- the field of 8 elements: numbers 0..7 are polynomials over GF(2) modulo x^3 + x + 1; addition is XOR
def _gf8():
    exp = [1]
    for _ in range(6):
        v = exp[-1] << 1
        if v & 8: v ^= 0b1011
        exp.append(v)
    assert sorted(exp) == list(range(1, 8))
    log = {v: i for i, v in enumerate(exp)}
    mul = [[0] * 8 for _ in range(8)]
    for a in range(1, 8):
        for b in range(1, 8): mul[a][b] = exp[(log[a] + log[b]) % 7]
    inv = [0] + [exp[(-log[a]) % 7] for a in range(1, 8)]
    return mul, inv, exp
MUL8, INV8, EXP8 = _gf8()
def pw8(a, k):
    r = 1
    for _ in range(k): r = MUL8[r][a]
    return r

def closure(gens, cap=200000):
    """every product of the generators (permutations as tuples); element 0 is the identity"""
    d = len(gens[0]); e = tuple(range(d)); seen = {e: 0}; order = [e]; todo = [e]
    while todo:
        nxt = []
        for g in todo:
            for s in gens:
                h = tuple(s[x] for x in g)          # first g, then s
                if h not in seen:
                    seen[h] = len(order); order.append(h); nxt.append(h)
                    assert len(order) <= cap, 'more than %d elements: these are not the generators meant' % cap
        todo = nxt
    return order

def line_group(p, kind):
    """PGL(2,p) or PSL(2,p) for a prime p on the points 0..p-1 and p (infinity)"""
    INF = p
    def mob(a, b, c, d):          # x -> (a x + b) / (c x + d)
        out = []
        for x in range(p + 1):
            if x == INF: num, den = a, c
            else: num, den = (a * x + b) % p, (c * x + d) % p
            out.append(INF if den == 0 else num * pow(den, p - 2, p) % p)
        assert sorted(out) == list(range(p + 1)); return tuple(out)
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in range(2, p) if (p - 1) % q == 0))          # a primitive root
    gens = [mob(1, 1, 0, 1), mob(0, p - 1, 1, 0), mob(g if kind == 'PGL' else g * g % p, 0, 0, 1)]
    return closure(gens)

def line_group_8():
    """PGL(2,8) = PSL(2,8) on the points 0..7 and 8 (infinity)"""
    INF = 8
    def mob(a, b, c, d):
        out = []
        for x in range(9):
            if x == INF: num, den = a, c
            else: num, den = MUL8[a][x] ^ b, MUL8[c][x] ^ d
            out.append(INF if den == 0 else MUL8[num][INV8[den]])
        assert sorted(out) == list(range(9)); return tuple(out)
    return closure([mob(1, 1, 0, 1), mob(1, 2, 0, 1), mob(1, 4, 0, 1), mob(2, 0, 0, 1), mob(0, 1, 1, 0)])

def suzuki8():
    """Sz(8) on the 65 points of the ovoid; returns the elements and the 65 points (as vectors of 4 field elements)"""
    th = lambda a: pw8(a, 4)          # theta: x -> x^4; twice theta is x -> x^16 = x^2, the Frobenius map
    def S(a, b):
        return [[1, 0, 0, 0], [a, 1, 0, 0], [b, th(a), 1, 0], [MUL8[MUL8[a][a]][th(a)] ^ MUL8[a][b] ^ th(b), MUL8[a][th(a)] ^ b, a, 1]]
    def Mk(k):
        return [[pw8(k, 3), 0, 0, 0], [0, pw8(k, 2), 0, 0], [0, 0, INV8[pw8(k, 2)], 0], [0, 0, 0, INV8[pw8(k, 3)]]]
    T = [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0]]
    def act(v, m):          # a row vector times a matrix, then made a point: its first non-zero coordinate is 1
        w = [0, 0, 0, 0]
        for i in range(4):
            if v[i]:
                for j in range(4): w[j] ^= MUL8[v[i]][m[i][j]]
        f = next(x for x in w if x); fi = INV8[f]; return tuple(MUL8[x][fi] for x in w)
    mats = [S(1, 0), S(2, 0), S(4, 0), S(0, 1), S(0, 2), S(0, 4), Mk(2), T]
    pts = [(0, 0, 0, 1)]; idx = {pts[0]: 0}; k = 0
    while k < len(pts):
        for m in mats:
            w = act(pts[k], m)
            if w not in idx:
                idx[w] = len(pts); pts.append(w); assert len(pts) <= 65, 'the orbit of the first point has more than 65 points: the matrices are not Suzuki\'s'
        k += 1
    assert len(pts) == 65, len(pts)
    gens = [tuple(idx[act(v, m)] for v in pts) for m in mats]
    return closure(gens, cap=30000), pts

def build(name):
    pts = None
    if name == 'Sz8': els, pts = suzuki8()
    elif name == 'PSL2_8': els = line_group_8()
    else:
        kind, p = name.split('2_'); els = line_group(int(p), kind)
    P = np.array(els, dtype=np.int16); N, d = P.shape
    # a base: points whose images tell every element apart
    base = []; keys = np.zeros(N, dtype=np.int64)
    for x in range(d):
        if len(np.unique(keys)) == N: break
        k2 = keys * d + P[:, x]
        if len(np.unique(k2)) > len(np.unique(keys)): base.append(x); keys = k2
    assert len(np.unique(keys)) == N, 'no base found'
    lut = np.full(d ** len(base), -1, dtype=np.int32); lut[keys] = np.arange(N)
    M = np.empty((N, N), dtype=np.uint16 if N < 65536 else np.int32)
    for i in range(N):          # first i, then j: the point x goes to P[j][P[i][x]]
        k = np.zeros(N, dtype=np.int64)
        for b in base: k = k * d + P[:, P[i, b]]
        M[i] = lut[k]
    assert (M[0] == np.arange(N)).all() and (M[:, 0] == np.arange(N)).all()
    inv = np.argmax(M == 0, axis=1) if N <= 4000 else np.array([int(np.nonzero(M[i] == 0)[0][0]) for i in range(N)])
    assert (M[np.arange(N), inv] == 0).all()
    order = np.ones(N, dtype=np.int32); cur = np.arange(N); live = cur != 0
    while live.any():
        cur = M[cur, np.arange(N)]; order[live] += 1; live = live & (cur != 0)          # cur = g^k
    G = {'name': name, 'P': P, 'M': M, 'inv': inv, 'order': order, 'points': pts, 'base': base, 'lut': lut}
    # the symmetries of the group that are not conjugations by its own elements: the field's map x -> x^2 (fields of 8 elements only)
    G['auts'] = []
    if name in ('Sz8', 'PSL2_8'):
        if name == 'Sz8':
            sq = lambda v: tuple(MUL8[x][x] for x in v); idx = {v: i for i, v in enumerate(pts)}; pi = np.array([idx[sq(v)] for v in pts])
        else: pi = np.array([MUL8[x][x] for x in range(8)] + [8])
        assert sorted(pi.tolist()) == list(range(d)); G['auts'].append(point_map(G, pi))
    return G

def point_map(G, pi):
    """the map of the group onto itself that a permutation pi of the points gives: g -> (first pi backwards, then g, then pi); it stops unless every image is an element and products go to products"""
    P, lut, base, M = G['P'], G['lut'], G['base'], G['M']; N, d = P.shape; pinv = np.argsort(pi)
    k = np.zeros(N, dtype=np.int64)
    for b in base: k = k * d + pi[P[:, pinv[b]]]
    a = lut[k]; assert (a >= 0).all() and len(np.unique(a)) == N, 'the permutation of the points does not keep the group'
    assert (pi[P[:, pinv]] == P[a]).all(), 'an image is not the element found by its base'
    rng = np.random.default_rng(2)
    for _ in range(2000):
        i, j = (int(x) for x in rng.integers(0, N, 2)); assert a[M[i, j]] == M[a[i], a[j]]
    return a

def describe(G):
    N, d = G['P'].shape; o = G['order']; by = {int(k): int((o == k).sum()) for k in np.unique(o)}
    two = all(len({(int(g[0]), int(g[1])) for g in G['P']}) == d * (d - 1) for _ in (0,))
    return N, d, by, two

if __name__ == '__main__':
    name = sys.argv[1]; G = build(name); N, d, by, two = describe(G)
    print('%s: %d elements on %d points; a base: %s; elements by order: %s; it moves the first two points to every two: %s' % (name, N, d, G['base'], by, two))
    if name == 'Sz8':
        want = {1: 1, 2: 455, 4: 3640, 5: 5824, 7: 12480, 13: 6720}
        assert N == 29120 and d == 65 and two and by == want, (N, d, two, by)
        print('Sz8: the order is 29,120 = 2^6 x 5 x 7 x 13 (no 3); it is 2-transitive on 65 points; its elements by order are those of Sz(8) (455 of order 2, 3640 of order 4, 5824 of order 5, 12480 of order 7, 6720 of order 13)')
    # the table of products is a group's: associativity on a sample, by the permutations themselves
    rng = np.random.default_rng(1); P, M = G['P'], G['M']
    for _ in range(2000):
        i, j = (int(x) for x in rng.integers(0, N, 2)); assert (P[j][P[i]] == P[M[i, j]]).all()
    print('the table of products agrees with the permutations on 2000 pairs taken at random')
    for a in G['auts']: print('a symmetry of the group from the field\'s map x -> x^2: it moves %d of the %d elements, and its third power moves %d' % (int((a != np.arange(N)).sum()), N, int((a[a[a]] != np.arange(N)).sum())))
