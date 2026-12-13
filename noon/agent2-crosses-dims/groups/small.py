# small.py DEGREE TRIES CAP [SEED] : a look for SMALLER groups than PGL(2,13) whose Cayley graph of degree 3, times P_3, has a perfect code.
# Random generating sets of degree 3 (three involutions, or an involution with an element and its inverse) are drawn among the permutations of
# DEGREE points that include an element of order 7 (the number of vertices must be a multiple of 14); the group they generate is built element
# by element (given up above CAP elements); if its order is a multiple of 14 and the group is not abelian, the Cayley graph is tested:
# first by its eigenvalues (-1, -1 + sqrt 2 and -1 - sqrt 2 must be among them), then by a search for the four classes A, B, H, O.
# What it shows: every hit is checked at every vertex.  A miss shows nothing beyond the sets drawn.
import itertools, math, random, sys
import numpy as np
sys.setrecursionlimit(100000)
DEG = int(sys.argv[1]); TRIES = int(sys.argv[2]); CAP = int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
e = tuple(range(DEG)); mul = lambda g, s: tuple(s[i] for i in g)                 # first g, then s
def inv(g):
    r = [0] * DEG
    for i, x in enumerate(g): r[x] = i
    return tuple(r)
def close(gens):
    ix = {e: 0}; order = [e]; i = 0
    while i < len(order):
        g = order[i]; i += 1
        for s in gens:
            x = mul(g, s)
            if x not in ix:
                if len(order) >= CAP: return None, None
                ix[x] = len(order); order.append(x)
    return order, ix
NEED = {'A': {'B': 1, 'O': 2}, 'B': {'A': 1, 'O': 2}, 'H': {'O': 3}, 'O': {'A': 1, 'B': 1, 'H': 1}}
def classes(nbr):
    """a colouring with the rule, the identity in H, or None; a search with the most constrained vertex first"""
    n = len(nbr); col = [None] * n; budget = [400000]
    def ok(v):
        c = col[v]
        if c is None: return True
        cnt = {}
        for u in nbr[v]:
            if col[u] is not None:
                cnt[col[u]] = cnt.get(col[u], 0) + 1
                if cnt[col[u]] > NEED[c].get(col[u], 0): return False
        return True
    def options(v):
        c = col[v]; free = [u for u in nbr[v] if col[u] is None]; have = {}
        for u in nbr[v]:
            if col[u] is not None: have[col[u]] = have.get(col[u], 0) + 1
        rest = []
        for t, k in NEED[c].items(): rest += [t] * (k - have.get(t, 0))
        return free, sorted(set(itertools.permutations(rest)))
    def rec():
        budget[0] -= 1
        if budget[0] < 0: raise TimeoutError
        best = None
        for v in range(n):
            if col[v] is None: continue
            free, opts = options(v)
            if not free: continue
            if best is None or len(opts) < len(best[2]): best = (v, free, opts)
            if len(opts) <= 1: break
        if best is None: return all(c is not None for c in col)
        v, free, opts = best
        for o in opts:
            for u, t in zip(free, o): col[u] = t
            if all(ok(u) and all(ok(x) for x in nbr[u]) for u in free) and rec(): return True
            for u in free: col[u] = None
        return False
    col[0] = 'H'
    try: return col if rec() else None
    except TimeoutError: return 'GAVE UP'
def check(nbr, col):
    code = {(i, {'A': 1, 'H': 2, 'B': 3}[c]) for i, c in enumerate(col) if c != 'O'}
    return all(sum(1 for x in [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3] if x in code) == 1 for i in range(len(nbr)) for z in (1, 2, 3))
def rand_perm():
    p = list(range(DEG)); random.shuffle(p); return tuple(p)
def rand_invol():
    p = list(range(DEG)); pts = list(range(DEG)); random.shuffle(pts); k = random.randint(1, DEG // 2)
    for i in range(k): a, b = pts[2 * i], pts[2 * i + 1]; p[a], p[b] = b, a
    return tuple(p)
seen = {}; hits = []; tested = 0; passed_spec = 0; gave_up = 0; r2 = math.sqrt(2)
for trial in range(TRIES):
    if random.random() < 0.5: S = [rand_invol(), rand_invol(), rand_invol()]
    else:
        g = rand_perm(); S = [rand_invol(), g, inv(g)]
    if len(set(S)) != 3 or e in S: continue
    order, ix = close(S)
    if order is None or len(order) % 14 or len(order) < 14: continue
    if all(mul(s, t) == mul(t, s) for s in S for t in S): continue
    n = len(order); nbr = [[ix[mul(g, s)] for s in S] for g in order]
    A = np.zeros((n, n))
    for i, r in enumerate(nbr):
        for j in r: A[i, j] = 1
    ev = np.linalg.eigvalsh(A); spec = all(np.min(np.abs(ev - lam)) < 1e-7 for lam in (-1, -1 + r2, -1 - r2))
    key = (n, tuple(np.round(ev, 5)))
    if key in seen: continue
    seen[key] = spec; tested += 1
    if not spec: continue
    passed_spec += 1; col = classes(nbr)
    if col == 'GAVE UP': gave_up += 1; continue
    if col is not None:
        assert check(nbr, col); hits.append((n, S)); print('HIT: a group of %d elements; the steps: %s' % (n, S), flush=True)
orders = {}
for (n, _), spec in seen.items(): orders.setdefault(n, [0, 0]); orders[n][0] += 1; orders[n][1] += spec
print('degree %d, %d draws, groups up to %d elements: %d different Cayley graphs (by order and eigenvalues) of non-abelian groups with order a multiple of 14; %d of them have the three eigenvalues; searches given up: %d; with a perfect code times P_3: %d' % (DEG, TRIES, CAP, tested, passed_spec, gave_up, len(hits)))
print('by order (graphs, with the eigenvalues): %s' % {n: tuple(v) for n, v in sorted(orders.items())})
if hits: print('the smallest hit: %d elements' % min(h[0] for h in hits))
