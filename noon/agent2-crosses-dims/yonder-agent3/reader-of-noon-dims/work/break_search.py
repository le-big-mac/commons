# break_search.py (the reader's own): try to BREAK the theorem.
# For a finite abelian group G (every type of every order asked), every set S of non-zero steps closed under negation (|S| = k >= 1),
# find every h for which Cay(G, S) x path(h) has a perfect packing.  Method (no solver, nothing of the note's argument):
#   layer z + 1 is FORCED by layers z - 1 and z: a cell of layer z not covered from its own layer or from below must have the cell
#   above it as a centre, and no other cell above may be one.  So a packing is fixed by its first layer.  First layers: every pair
#   (c1, c2) with c1 a set of centres whose crosses in the layer are disjoint, 0 in c1 (a shift; c1 cannot be empty), c2 = the cells c1
#   leaves uncovered, c2 again with disjoint crosses.  Then follow the forced layers until the continuation dies (a cell covered twice)
#   or comes back to its beginning.  An empty layer z + 1 means: layers 1..z are a perfect packing.  The map (layer z-1, layer z) ->
#   (layer z, layer z+1) is one-to-one on a finite set, so the run always ends: no cap on h, and "never dies" = a packing of the half-space.
# usage: break_search.py NMIN NMAX MAXATOMS_FULL KCAP   (groups of order NMIN..NMAX; all step sets if the group has at most
#        MAXATOMS_FULL classes {s, -s}; otherwise only the step sets with at most KCAP such classes)
import sys, time, itertools
NMIN, NMAX, FULLA, KCAP = (int(x) for x in sys.argv[1:5])
GENONLY = len(sys.argv) > 5 and sys.argv[5] == 'gen'      # 'gen': only step sets that generate the group (a set that does not gives disjoint copies
#        of the Cayley graph of a smaller group, which is searched at that group's own order)
sys.setrecursionlimit(100000)
def types(N):
    out = []
    def rec(rem, last, cur):
        if rem == 1: out.append(tuple(cur)); return
        for d in range(2, rem + 1):
            if rem % d == 0 and d % last == 0: rec(rem // d, d, cur + [d])
    rec(N, 1, []); return out
def build(t):
    el = list(itertools.product(*[range(d) for d in t])); ix = {e: i for i, e in enumerate(el)}
    add = [[ix[tuple((a + b) % d for a, b, d in zip(e, f, t))] for f in el] for e in el]
    neg = [ix[tuple((-a) % d for a, d in zip(e, t))] for e in el]
    return el, add, neg
def first_layers(nb, full):
    out = []
    def rec(c1, cov1, c2, cov2):
        rem = full & ~(cov1 | c2)
        if rem == 0: out.append((c1, c2, cov2)); return
        low = rem & -rem; v = low.bit_length() - 1
        if not (nb[v] & cov2) and not (nb[v] & c1): rec(c1, cov1, c2 | low, cov2 | nb[v])
        m = nb[v]; assigned = cov1 | c2
        while m:
            lu = m & -m; u = lu.bit_length() - 1; m ^= lu
            if not (nb[u] & assigned): rec(c1 | lu, cov1 | nb[u], c2, cov2)
    rec(1, nb[0], 0, 0); return out
def cov_of(c, nb):
    cov = 0
    while c:
        low = c & -c; v = low.bit_length() - 1
        if cov & nb[v]: return None
        cov |= nb[v]; c ^= low
    return cov
def follow(c1, c2, cov2, nb, full):
    """the h's (within one turn) for which the layers 1..h are a perfect packing; how it ended; how many layers it lived"""
    hs = []; prev, cur, covc = c1, c2, cov2; z = 2
    if c2 == 0: hs.append(1)
    while True:
        if prev & covc: return hs, 'dead', z
        nxt = full & ~(prev | covc)
        if nxt == 0: hs.append(z)
        covn = cov_of(nxt, nb)
        if covn is None: return hs, 'dead', z
        prev, cur, covc = cur, nxt, covn; z += 1
        if prev == 0 and cur == c1: return hs, 'closed', z - 1
        assert z < 10 ** 7
t0 = time.time()
tot_pairs = 0; tot_first = 0; forbidden = []; halfspace = []; deepest = 0
for N in range(NMIN, NMAX + 1):
    for t in types(N):
        el, add, neg = build(t); full = (1 << N) - 1
        atoms = sorted(set(tuple(sorted((s, neg[s]))) for s in range(1, N)))
        amask = [[0] * N for _ in atoms]
        for ai, at in enumerate(atoms):
            for v in range(N):
                m = 0
                for s in set(at): m |= 1 << add[v][s]
                amask[ai][v] = m
        A = len(atoms)
        if A <= FULLA: subsets = (c for r in range(1, A + 1) for c in itertools.combinations(range(A), r)); how = 'every step set'
        else: subsets = (c for r in range(1, KCAP + 1) for c in itertools.combinations(range(A), r)); how = 'step sets of at most %d classes {s,-s} only' % KCAP
        npairs = 0; nfirst = 0; h1 = 0; h2 = 0; k1 = {}; deep = 0; skipped = 0
        for sub in subsets:
            k = sum(len(set(atoms[ai])) for ai in sub)
            nb = [(1 << v) for v in range(N)]
            for ai in sub:
                am = amask[ai]
                for v in range(N): nb[v] |= am[v]
            assert bin(nb[0]).count('1') == k + 1
            if GENONLY:
                reach = 1; new = nb[0]
                while new != reach:
                    reach = new; m_ = reach
                    while m_:
                        lw = m_ & -m_; new |= nb[lw.bit_length() - 1]; m_ ^= lw
                if reach != full: skipped += 1; continue
            npairs += 1; found = set(); closed = False
            for c1, c2, cov2 in first_layers(nb, full):
                nfirst += 1
                hs, end, z = follow(c1, c2, cov2, nb, full)
                found |= set(hs)
                if end == 'closed': closed = True
                if k >= 2: deep = max(deep, z)
            if k >= 2:
                if 1 in found: h1 += 1
                if 2 in found: h2 += 1
                bad = sorted(h for h in found if h >= 3)
                if bad: forbidden.append((t, [el[s] for ai in sub for s in set(atoms[ai])], bad))
                if closed: halfspace.append((t, [el[s] for ai in sub for s in set(atoms[ai])]))
            else:
                k1[tuple(sorted(found))] = k1.get(tuple(sorted(found)), 0) + 1
        tot_pairs += npairs; tot_first += nfirst; deepest = max(deepest, deep)
        print('order %d, group Z_%s: %d classes {s,-s}, %s: %d step sets, %d first layers followed; degree >= 2: packable with one layer %d, with two %d, with three or more %d; longest forced run %d layers; degree 1 (h within one turn): %s; step sets passed over as not generating: %d; %.0f s' % (
            N, ' x Z_'.join(map(str, t)), A, how, npairs, nfirst, h1, h2, len([f for f in forbidden if f[0] == t]), deep, dict(k1) or '-', skipped, time.time() - t0), flush=True)
print('TOTAL orders %d to %d: %d (group, step set) pairs, %d first layers followed, longest forced run with degree >= 2: %d layers' % (NMIN, NMAX, tot_pairs, tot_first, deepest))
print('packings with degree >= 2 and three or more layers (the theorem says none): %s' % (forbidden or 'none'))
print('degree >= 2 and a run that never dies (a packing of the half-space; the theorem says none): %s' % (halfspace or 'none'))
