# box_search.py (the reader's own): section 12, two bounded directions, by a search that knows nothing of the argument.
# Base graph B = Cay(G, S) x path(h1) for every abelian group G of order 1..NMAX, every step set S (also none: k = 0), h1 = 1..H1MAX.
# All h2 for which B x path(h2) has a perfect packing: the forced-layer run of break_search.py on the base graph (every first layer, no
# shift assumed), followed until it dies or closes, so with NO cap on h2.
import sys, itertools
sys.setrecursionlimit(100000)
NMAX, H1MAX = int(sys.argv[1]), int(sys.argv[2])
def types(N):
    if N == 1: return [()]
    out = []
    def rec(rem, last, cur):
        if rem == 1: out.append(tuple(cur)); return
        for d in range(2, rem + 1):
            if rem % d == 0 and d % last == 0: rec(rem // d, d, cur + [d])
    rec(N, 1, []); return out
def all_h2(nb, n):
    full = (1 << n) - 1; firsts = []
    def cov_of(c):
        cov = 0
        while c:
            low = c & -c; v = low.bit_length() - 1
            if cov & nb[v]: return None
            cov |= nb[v]; c ^= low
        return cov
    def rec(c1, cov1, c2, cov2):
        rem = full & ~(cov1 | c2)
        if rem == 0: firsts.append((c1, c2, cov2)); return
        low = rem & -rem; v = low.bit_length() - 1
        if not (nb[v] & cov2) and not (nb[v] & c1): rec(c1, cov1, c2 | low, cov2 | nb[v])
        m = nb[v]; assigned = cov1 | c2
        while m:
            lu = m & -m; u = lu.bit_length() - 1; m ^= lu
            if not (nb[u] & assigned): rec(c1 | lu, cov1 | nb[u], c2, cov2)
    rec(0, 0, 0, 0)
    found = set(); period = None; longest = 0
    for c1, c2, cov2 in firsts:
        prev, cur, covc = c1, c2, cov2; z = 2
        if c2 == 0: found.add(1)
        while True:
            if prev & covc: break
            nxt = full & ~(prev | covc)
            if nxt == 0: found.add(z)
            covn = cov_of(nxt)
            if covn is None: break
            prev, cur, covc = cur, nxt, covn; z += 1
            if prev == 0 and cur == c1: period = z - 1 if period is None else max(period, z - 1); break
            assert z < 10 ** 6
        longest = max(longest, z)
    return found, period, longest, len(firsts)
res = {}; runs = 0; deep = 0
for N in range(1, NMAX + 1):
    for t in types(N):
        el = list(itertools.product(*[range(d) for d in t])); neg = lambda e: tuple((-x) % d for x, d in zip(e, t))
        atoms = sorted(set(tuple(sorted((e, neg(e)))) for e in el[1:]))
        for r in range(0, len(atoms) + 1):
            for sub in itertools.combinations(atoms, r):
                S = sorted(set(s for at in sub for s in at)); k = len(S)
                gen = {el[0]}; grow = True          # only step sets that generate the group (others: disjoint copies of a smaller case)
                while grow:
                    new = {tuple((x + y) % d for x, y, d in zip(e, st, t)) for e in gen for st in S} - gen; grow = bool(new); gen |= new
                if len(gen) < N: continue
                for h1 in range(1, H1MAX + 1):
                    if N * h1 > 60: continue
                    cells = [(e, i) for e in el for i in range(h1)]; ix = {c: n for n, c in enumerate(cells)}; nb = []
                    for (e, i) in cells:
                        m = 1 << ix[(e, i)]
                        for s in S: m |= 1 << ix[(tuple((x + y) % d for x, y, d in zip(e, s, t)), i)]
                        if i > 0: m |= 1 << ix[(e, i - 1)]
                        if i < h1 - 1: m |= 1 << ix[(e, i + 1)]
                        nb.append(m)
                    found, period, longest, nf = all_h2(nb, len(cells)); runs += 1
                    if k >= 2: deep = max(deep, longest)
                    if k >= 2: assert period is None          # with degree >= 2 no run may close (that would be a packing of the half-space)
                    if k < 2 and len(sys.argv) > 3: continue    # third argument: print degree >= 2 only
                    for h2 in found:
                        key = (min(k, 3), tuple(sorted((h1, h2))) if period is None else (h1, '%s mod %d' % (sorted(found), period)))
                        res.setdefault(key, set()).add('Z_' + 'xZ_'.join(map(str, t)) + ' steps ' + ','.join(''.join(map(str, s)) for s in S) if N > 1 else 'one point')
print('abelian groups of order 1 to %d, every step set (none too), h1 from 1 to %d (at most 60 cells a layer): %d base graphs; h2 without cap' % (NMAX, H1MAX, runs))
for key in sorted(res, key=str):
    k, what = key; names = sorted(res[key])
    print('  degree %s, (h1, h2) = %s: %d base graphs with a perfect packing, e.g. %s' % (k if k < 3 else '>= 3', what, len(names), '; '.join(names[:3])))
print('longest forced run with degree >= 2: %d layers' % deep)
