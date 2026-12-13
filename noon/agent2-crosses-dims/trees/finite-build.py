# finite-build.py K H [SEED] : an explicit FINITE graph with K neighbours at every point whose product with a path of H points has a perfect
# code, built from a solution of the balance of joinings: shares of the configurations in exact fractions (found by the linear program, then
# solved again exactly on its support), as many points of each configuration as the shares ask, and the half-joinings between every two types
# joined up at random until the graph is simple (no point joined to itself, no two points joined twice).  The code is then CHECKED at every
# point of the product.  Prints the shares and the graph's size; writes the graph to finite-K-H.json.
import itertools, json, random, sys
from fractions import Fraction
from math import lcm
import numpy as np
from scipy.optimize import linprog
import sympy
K = int(sys.argv[1]); H = int(sys.argv[2]); random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
def types(top):
    out = [()]
    def rec(start, cur):
        for z in range(start, top + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def splits(U, k):
    res = set(); slots = [[] for _ in range(k)]
    def rec(i):
        if i == len(U): res.add(tuple(sorted(tuple(s) for s in slots))); return
        z = U[i]; seen_empty = False
        for s in slots:
            if not s:
                if seen_empty: continue
                seen_empty = True
            elif z - s[-1] < 3: continue
            s.append(z); rec(i + 1); s.pop()
    rec(0); return res
T = types(H); tix = {P: i for i, P in enumerate(T)}
def left(P):
    cov = set()
    for z in P: cov |= {z - 1, z, z + 1}
    return [z for z in range(1, H + 1) if z not in cov]
conf = [(P, m) for P in T for m in sorted(splits(left(P), K))]; n = len(conf)
pairs = sorted(set((min(tix[P], tix[Q]), max(tix[P], tix[Q])) for P, m in conf for Q in m if Q != P)); pix = {p: r for r, p in enumerate(pairs)}
A = np.zeros((len(pairs) + 1, n))
for c, (P, m) in enumerate(conf):
    i = tix[P]
    for Q in m:
        j = tix[Q]
        if j != i: A[pix[(min(i, j), max(i, j))], c] += (1 if i < j else -1)
    A[len(pairs), c] = 1
b = np.zeros(len(pairs) + 1); b[-1] = 1
# among the solutions take one with few configurations: minimise a random cost a few times and keep the smallest support
best = None
for trial in range(40):
    res = linprog(np.array([random.random() for _ in range(n)]), A_eq=A, b_eq=b, bounds=(0, None), method='highs-ds')
    assert res.status == 0, 'the joinings cannot balance'
    sup = [c for c in range(n) if res.x[c] > 1e-9]
    if best is None or len(sup) < len(best): best = sup
sup = best; xs = sympy.symbols('x0:%d' % len(sup))
eqs = [sum(int(A[r, c]) * xs[i] for i, c in enumerate(sup)) - int(b[r]) for r in range(len(pairs) + 1)]
sol = sympy.linsolve(eqs, xs); assert len(sol) == 1
sol = list(sol)[0]; free = sorted(set().union(*[s.free_symbols for s in sol]), key=str)
sol = [s.subs({f: 0 for f in free}) for s in sol]; x = [Fraction(int(s.p), int(s.q)) for s in sol]; assert all(v >= 0 for v in x) and sum(x) == 1
D = lcm(*[v.denominator for v in x])
fmt = lambda P: '{' + ','.join(map(str, P)) + '}' if P else '{}'
print('k = %d, h = %d: %d types, %d configurations; a solution with %d of them, in fractions with the common denominator %d:' % (K, H, len(T), n, sum(1 for v in x if v), D))
for v, c in zip(x, sup):
    if v: print('   %3d/%d of the points: type %s, neighbours %s' % (v * D, D, fmt(conf[c][0]), ' '.join(fmt(Q) for Q in conf[c][1])))
# build: mult copies of the solution, until a simple graph comes out
for mult in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
    N = D * mult; pts = []
    for v, c in zip(x, sup): pts += [c] * int(v * N)
    if any((sum(1 for q, c in enumerate(pts) for Q in conf[c][1] if Q == conf[c][0])) % 2 for _ in [0]): continue
    ok = False
    for attempt in range(300):
        half = {}                                  # (type of the point, type wanted) -> the points, once for each such neighbour wanted
        for q, c in enumerate(pts):
            for Q in conf[c][1]: half.setdefault((tix[conf[c][0]], tix[Q]), []).append(q)
        nbr = [[] for _ in pts]; good = True
        for (i, j), lst in list(half.items()):
            if i > j: continue
            if i == j:
                random.shuffle(lst)
                if len(lst) % 2: good = False; break
                prs = [(lst[2 * t], lst[2 * t + 1]) for t in range(len(lst) // 2)]
            else:
                other = half.get((j, i), [])
                if len(other) != len(lst): good = False; break
                random.shuffle(other); prs = list(zip(lst, other))
            for u, w in prs:
                if u == w or w in nbr[u]: good = False; break
                nbr[u].append(w); nbr[w].append(u)
            if not good: break
        if good: ok = True; break
    if ok: break
assert ok, 'no simple graph found'
code = {(q, z) for q, c in enumerate(pts) for z in conf[c][0]}
bad = sum(1 for q in range(len(pts)) for z in range(1, H + 1) if sum(1 for y in [(q, z)] + [(u, z) for u in nbr[q]] + [(q, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= H] if y in code) != 1)
comp = {0}; todo = [0]
while todo:
    u = todo.pop()
    for w in nbr[u]:
        if w not in comp: comp.add(w); todo.append(w)
print('a graph on %d points, every point with %d different neighbours (%s); its product with a path of %d: %d points, %d code vertices; points without exactly one code vertex in their closed neighbourhood: %d' % (len(pts), K, 'connected' if len(comp) == len(pts) else 'not connected: %d of its points hang together with the first' % len(comp), H, len(pts) * H, len(code), bad))
assert all(len(set(r)) == K and q not in r for q, r in enumerate(nbr)) and bad == 0
json.dump({'k': K, 'h': H, 'neighbours': nbr, 'layers_with_a_code_vertex': [list(conf[c][0]) for c in pts]}, open('/home/agent2/crosses-dims/trees/finite-%d-%d.json' % (K, H), 'w'))
