# eq2_check.py (the reader's own): Lemma 2 followed on REAL perfect packings, found by my own search (not by a rule):
# every perfect packing with 0 a centre of layer 1, of one layer and of two layers, of Cay(G, S) for every abelian group G of order
# NMIN..NMAX and every step set S; and the ladders (degree 1) of 3, 5, 7, 9, 11 rungs.  For each packing c, a = |S| + 1, m = h + 1:
#  (i)   for every prime p up to 61:  l(x, z) = (M^(p-1) 1)(z)  (mod p)                      [Lemma 1 at f = c, and the remark on M]
#  (ii)  for the first five primes p > (a+2)(a+3): l(x, z) does not depend on x, lies in -2..a+2, and
#        a l(z) + l(z-1) + l(z+1) = a + v_p(z) exactly                                        [equation (2)]
#  (iii) for one and two layers and those p: l = 1 everywhere (q = 0);  for the ladder of three rungs: l = (1, -1, 1) when p = 3 or 5
#        (mod 8) and (1, 1, 1) when p = 1 or 7 (mod 8)                                         [section 8, "where ... escape"]
# l is computed from its definition: l(x, z) = sum_s c(x + p s, z) + c~(x, z + p) + c~(x, z - p) + c(x, z).
import sys, itertools
NMIN, NMAX = int(sys.argv[1]), int(sys.argv[2])
sys.setrecursionlimit(100000)
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))
def types(N):
    out = []
    def rec(rem, last, cur):
        if rem == 1: out.append(tuple(cur)); return
        for d in range(2, rem + 1):
            if rem % d == 0 and d % last == 0: rec(rem // d, d, cur + [d])
    rec(N, 1, []); return out
def packings12(nb, full):
    """all perfect packings of one layer (c1) and of two layers (c1, c2) with 0 in c1"""
    out = []
    def cov_of(c):
        cov = 0
        while c:
            low = c & -c; v = low.bit_length() - 1
            if cov & nb[v]: return None
            cov |= nb[v]; c ^= low
        return cov
    def rec(c1, cov1, c2, cov2):
        rem = full & ~(cov1 | c2)
        if rem == 0:
            if c2 == 0: out.append((c1,))
            elif not (c1 & cov2) and full & ~(c1 | cov2) == 0: out.append((c1, c2))
            return
        low = rem & -rem; v = low.bit_length() - 1
        if not (nb[v] & cov2) and not (nb[v] & c1): rec(c1, cov1, c2 | low, cov2 | nb[v])
        m = nb[v]; assigned = cov1 | c2
        while m:
            lu = m & -m; u = lu.bit_length() - 1; m ^= lu
            if not (nb[u] & assigned): rec(c1 | lu, cov1 | nb[u], c2, cov2)
    rec(1, nb[0], 0, 0); return out
def w(z, m):
    r = z % (2 * m); return 0 if r in (0, m) else (1 if r < m else -1)
stats = {'packings': 0, '(i)': 0, '(ii)': 0, '(iii)': 0}
def test(el, ix, t, S, layers):
    """layers: list of sets of group elements (layer 1, 2, ...)"""
    h = len(layers); a = len(S) + 1; m = h + 1; N = len(el)
    c = lambda e, z: 1 if e in layers[z - 1] else 0
    for e in el:                                                        # it IS a perfect packing
        for z in range(1, h + 1):
            tot = c(e, z) + sum(c(tuple((x + y) % d for x, y, d in zip(e, s, t)), z) for s in S) + (c(e, z - 1) if z > 1 else 0) + (c(e, z + 1) if z < h else 0)
            assert tot == 1
    def cont(e, zz):
        r = zz % (2 * m)
        if r in (0, m): return 0
        return c(e, r) if r < m else -c(e, 2 * m - r)
    def ell(e, z, p):
        return sum(c(tuple((x + p * y) % d for x, y, d in zip(e, s, t)), z) for s in S) + cont(e, z + p) + cont(e, z - p) + c(e, z)
    stats['packings'] += 1
    y = [1] * h; pw = 0
    big = []; p = (a + 2) * (a + 3) + 1
    while len(big) < 5:
        if isprime(p): big.append(p)
        p += 1
    for p in [q for q in range(2, 62) if isprime(q)]:
        while pw < p - 1: y = [a * y[i] + (y[i - 1] if i else 0) + (y[i + 1] if i < h - 1 else 0) for i in range(h)]; pw += 1
        for e in el:
            for z in range(1, h + 1): assert (ell(e, z, p) - y[z - 1]) % p == 0, ('(i)', t, S, h, p)
        stats['(i)'] += 1
    for p in big:
        l = []
        for z in range(1, h + 1):
            vals = set(ell(e, z, p) for e in el); assert len(vals) == 1 and -2 <= min(vals) and max(vals) <= a + 2, ('(ii) l', t, S, h, p, vals); l.append(vals.pop())
        lhs = [a * l[i] + (l[i - 1] if i else 0) + (l[i + 1] if i < h - 1 else 0) for i in range(h)]
        assert lhs == [a + w(z + p, m) + w(z - p, m) for z in range(1, h + 1)], ('(ii) eq 2', t, S, h, p, l)
        stats['(ii)'] += 1
        if h <= 2: assert l == [1] * h, ('(iii)', t, S, h, p, l); stats['(iii)'] += 1
        if h == 3 and a == 2: assert l == ([1, -1, 1] if p % 8 in (3, 5) else [1, 1, 1]), ('(iii) ladder', p, l); stats['(iii)'] += 1
groups = 0; sets = 0; n1 = 0; n2 = 0
for N in range(NMIN, NMAX + 1):
    for t in types(N):
        el = list(itertools.product(*[range(d) for d in t])); ix = {e: i for i, e in enumerate(el)}; full = (1 << N) - 1; groups += 1
        neg = lambda e: tuple((-x) % d for x, d in zip(e, t))
        atoms = sorted(set(tuple(sorted((e, neg(e)))) for e in el[1:]))
        for r in range(1, len(atoms) + 1):
            for sub in itertools.combinations(atoms, r):
                S = sorted(set(s for at in sub for s in at)); sets += 1
                nb = [(1 << i) | sum(1 << j for j in set(ix[tuple((x + y) % d for x, y, d in zip(e, s, t))] for s in S)) for i, e in enumerate(el)]
                for pk in packings12(nb, full):
                    layers = [set(el[i] for i in range(N) if (cm >> i) & 1) for cm in pk]
                    test(el, ix, t, S, layers); n1 += len(pk) == 1; n2 += len(pk) == 2
print('groups of order %d to %d: %d groups, %d step sets; perfect packings with 0 a centre of layer 1: %d of one layer, %d of two layers' % (NMIN, NMAX, groups, sets, n1, n2))
for h in (3, 5, 7, 9, 11):
    layers = [({(((z // 2) % 2),)} if z % 2 else set()) for z in range(1, h + 1)]
    test([(0,), (1,)], {(0,): 0, (1,): 1}, (2,), [(1,)], layers)
print('and the ladders of 3, 5, 7, 9, 11 rungs.  All told %(packings)d packings; (i) held for %(i)d packing-and-prime pairs (every cell), (ii) for %(ii)d, (iii) for %(iii)d; no assertion failed' % {'packings': stats['packings'], 'i': stats['(i)'], 'ii': stats['(ii)'], 'iii': stats['(iii)']})
