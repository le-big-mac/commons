# coxeter-pairs.py : the Coxeter graph as the 28 pairs of points of the projective line over 7 elements (0..6 and infinity), two pairs joined
# when they are HARMONIC (cross-ratio -1).  The program (1) checks that this graph is the Coxeter graph: it finds a one-to-one map onto the graph
# of the Fano plane's 28 non-line triples (joined when disjoint) and onto the census's CVT[28,6]; (2) lists its splittings A, B, H, O;
# (3) looks for an involution s and an element u of PGL(2,7) that take the pair {0, infinity} to its three neighbours (by s, u and u^-1) and
# generate the group: then the Cayley graph with the steps s, u, u^-1 (g joined to g s, g u, g u^-1: first the step, then g) covers the Coxeter
# graph by g -> g({0, infinity}), and the splitting lifts.
import itertools, json, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(10000)
INF = 7; PTS = list(range(7)) + [INF]; inv7 = lambda x: pow(x, 5, 7)
def mob(a, b, c, d):
    out = []
    for x in PTS:
        num, den = (a, c) if x == INF else ((a * x + b) % 7, (c * x + d) % 7)
        out.append(INF if den == 0 else num * inv7(den) % 7)
    return tuple(out)
G = {}
for a, b, c, d in itertools.product(range(7), repeat=4):
    if (a * d - b * c) % 7:
        g = mob(a, b, c, d)
        # keep the form with c = 1, or c = 0 and d = 1
        if (c == 1) or (c == 0 and d == 1): G[g] = (a, b, c, d)
assert len(G) == 336
PAIRS = [frozenset(p) for p in itertools.combinations(PTS, 2)]; pix = {p: i for i, p in enumerate(PAIRS)}
act = lambda g, P: frozenset(g[x] for x in P)
base = frozenset((0, INF)); N0 = [frozenset((c, (-c) % 7)) for c in (1, 2, 3)]            # the pairs harmonic to {0, infinity}: {c, -c}
nbr = [None] * 28
for g in G:
    P = act(g, base); nb = sorted(pix[act(g, Q)] for Q in N0)
    assert nbr[pix[P]] in (None, nb); nbr[pix[P]] = nb
assert all(r is not None and len(set(r)) == 3 for r in nbr) and all(i in nbr[j] for i in range(28) for j in nbr[i])
def iso(n1, n2):
    """a one-to-one map of graph n1 onto graph n2 that keeps edges, or None (a plain search, vertex 0 to each vertex)"""
    n = len(n1)
    def rec(m, used, order, k):
        if k == n: return dict(m)
        v = order[k]; cands = None
        for u in n1[v]:
            if u in m: cands = set(n2[m[u]]) if cands is None else cands & set(n2[m[u]])
        cands = [c for c in (cands if cands is not None else range(n)) if c not in used]
        for c in cands:
            if all((m[u] in n2[c]) for u in n1[v] if u in m) and sum(1 for u in n1[v] if u in m) == sum(1 for x in n2[c] if x in used):
                m[v] = c; used.add(c); r = rec(m, used, order, k + 1)
                if r: return r
                del m[v]; used.discard(c)
        return None
    order = [0]; seen = {0}
    for v in order:
        for u in n1[v]:
            if u not in seen: seen.add(u); order.append(u)
    return rec({}, set(), order, 0) if len(order) == n else None
LINES = [frozenset(((i + 1) % 7, (i + 2) % 7, (i + 4) % 7)) for i in range(7)]
FV = [frozenset(t) for t in itertools.combinations(range(7), 3) if frozenset(t) not in LINES]; fix = {v: i for i, v in enumerate(FV)}
fano = [sorted(fix[u] for u in FV if not (u & v)) for v in FV]
cen = next(nb for n, idx, cay, girth, nb in cr.rows('/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt') if (n, idx) == (28, 6))
m1 = iso(nbr, fano); m2 = iso(nbr, cen)
print('the graph of harmonic pairs: 28 vertices of degree 3; the same graph as the Fano plane\'s non-line triples joined when disjoint: %s; the same as the census\'s CVT[28,6] ("Coxeter graph"): %s' % ('yes' if m1 else 'NO', 'yes' if m2 else 'NO'))
# (2) the splittings
NEED = {'A': ('B', 'O', 'O'), 'B': ('A', 'O', 'O'), 'H': ('O', 'O', 'O'), 'O': ('A', 'B', 'H')}; sols = []
def fits(col, v):
    need = list(NEED[col[v]])
    for u in nbr[v]:
        if col[u] is not None:
            if col[u] in need: need.remove(col[u])
            else: return False
    return True
def rec(col, seq, ptr):
    while ptr < len(seq) and all(col[u] is not None for u in nbr[seq[ptr]]): ptr += 1
    if ptr == len(seq):
        if all(c is not None for c in col): sols.append(tuple(col))
        return
    v = seq[ptr]; free = [u for u in nbr[v] if col[u] is None]; need = list(NEED[col[v]])
    for u in nbr[v]:
        if col[u] is not None: need.remove(col[u])
    for o in sorted(set(itertools.permutations(need))):
        for u, t in zip(free, o): col[u] = t
        if all(fits(col, u) and all(col[x] is None or fits(col, x) for x in nbr[u]) for u in free):
            seq.extend(free); rec(col, seq, ptr); del seq[len(seq) - len(free):]
        for u in free: col[u] = None
for c0 in 'ABHO':
    col = [None] * 28; col[pix[base]] = c0; rec(col, [pix[base]], 0)
sols = sorted(set(sols)); print('splittings of the 28 pairs: %d' % len(sols))
name = lambda P: '{%s}' % ','.join('oo' if x == INF else str(x) for x in sorted(P))
def show(col): return {c: ' '.join(name(PAIRS[i]) for i in range(28) if col[i] == c) for c in 'HAB'}
# how the group moves the splittings: one orbit?  the stabiliser of one
def moved(col, g):
    out = [None] * 28
    for i in range(28): out[pix[act(g, PAIRS[i])]] = col[i]
    return tuple(out)
orbit = set(moved(sols[0], g) for g in G); stab = [g for g in G if moved(sols[0], g) == sols[0]]
print('the group PGL(2,7) carries one splitting to %d of the %d; the maps that keep it: %d' % (len(orbit), len(sols), len(stab)))
withH = [c for c in sols if c[pix[base]] == 'H']; print('splittings with {0,oo} in H: %d' % len(withH))
for c in withH: print('   H: %(H)s | A: %(A)s | B: %(B)s' % show(c))
# (3) steps s (an involution) and u with s(base), u(base), u^-1(base) the three neighbours of the base pair, generating the group
e = tuple(range(8)); comp = lambda g, s: tuple(g[s[x]] for x in range(8))                 # first s, then g
def inverse(g):
    r = [0] * 8
    for i, x in enumerate(g): r[x] = i
    return tuple(r)
def gen(S):
    seen = {e}; todo = [e]
    while todo:
        g = todo.pop()
        for s in S:
            x = comp(g, s)
            if x not in seen: seen.add(x); todo.append(x)
    return len(seen)
found = []
for s in G:
    if s == e or comp(s, s) != e or act(s, base) not in N0: continue
    for u in G:
        ui = inverse(u)
        if u == ui or u == e: continue
        if sorted(map(sorted, (act(s, base), act(u, base), act(ui, base)))) != sorted(map(sorted, N0)): continue
        if gen([s, u, ui]) == 336: found.append((G[s], G[u], s, u))
def order_of(g):
    k = 1; y = g
    while y != e: y = comp(y, g); k += 1
    return k
print('pairs (s, u) with these properties: %d; the orders of u among them: %s' % (len(found), sorted(set(order_of(f[3]) for f in found))))
nice = sorted(found, key=lambda f: (sum(min(x, 7 - x) for x in f[0] + f[1]), f[0], f[1]))[:6]
for fs, fu, s, u in nice: print('   s: x -> (%d x + %d)/(%d x + %d);  u: x -> (%d x + %d)/(%d x + %d), of order %d' % (fs + fu + (order_of(u),)))
json.dump({'sols_withH': [''.join(c) for c in withH], 'pairs': [sorted(P) for P in PAIRS], 'nice': [(f[0], f[1]) for f in nice]}, open('coxeter-pairs.json', 'w'))
