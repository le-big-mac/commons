"""cubic/beyond/star4-quotients.py : the SMALLER Cayley graphs under the graph of star4.py.  Its group (57,624 = 24 x 7^4 elements) has a
normal subgroup of 7^4 elements of order 7 or 1; every normal subgroup M of the whole group inside it gives the Cayley graph of
the quotient group with the same three generators.  Here: the group is built again (variant 000 of star4.py: the same
construction, see there); the elements x with x^7 = 1 are listed; for each of them the smallest normal subgroup that holds it is
found (closed under products and under conjugation by a, b, c); for every normal subgroup found the quotient graph is built
(points: the classes x M; lines: x M to x s M), checked (three different neighbours, no loop, the same from every member of a
class, connected, left multiplication by a generator a symmetry) and written as a json file that the covering search and the
other searches read.  Whether a quotient is FILLED is not decided here."""
import itertools, json, sys
H = '/home/agent2/cayley-census/cubic/'; O = H + 'beyond/'
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]
C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]; E = {(a, b) for a in range(28) for b in C[a]}
order = [0]; seen = {0}
for v in order:
    for u in C[v]:
        if u not in seen: seen.add(u); order.append(u)
autos = []
def rec(i, img, used):
    if i == 28:
        if all((img[a], img[b]) in E for a, b in E): autos.append(tuple(img))
        return
    v = order[i]; cands = set(range(28)) - used
    for u in C[v]:
        if img[u] >= 0: cands &= set(C[img[u]])
    for c in sorted(cands):
        img[v] = c; used.add(c); rec(i + 1, img, used); used.discard(c); img[v] = -1
for c0 in range(28):
    img = [-1] * 28; img[0] = c0; rec(1, img, {c0})
assert len(autos) == 336
mul = lambda p, q: tuple(p[q[i]] for i in range(len(p))); ident = tuple(range(28))
def power_order(p):
    k = 1; q = p
    while q != ident: q = mul(q, p); k += 1
    return k
r = next(g for g in autos if power_order(g) == 7); rinv = mul(r, mul(r, mul(r, mul(r, mul(r, r)))))
refl = [t for t in autos if t != ident and mul(t, t) == ident and mul(t, mul(r, t)) == rinv]; rot = [ident]
for k in range(6): rot.append(mul(rot[-1], r))
Dg = rot + refl; assert len(set(Dg)) == 14; di = {d: k for k, d in enumerate(Dg)}
orbits = sorted({tuple(sorted({d[v] for d in Dg})) for v in range(28)}); hub = [o for o in orbits if all(not any(u in o for u in C[v]) for v in o)]; assert len(hub) == 1
z0 = hub[0][0]; zs = [z0] + C[z0]; perm = {'a': (1, 0, 2, 3), 'b': (2, 1, 0, 3), 'c': (3, 1, 2, 0)}
h = {(i, s): ident for i in range(4) for s in 'abc'}
for i, mover in ((1, 'a'), (2, 'b'), (3, 'c')):
    others = [u for u in C[zs[i]] if u != z0]; keep = [s for s in 'abc' if s != mover]
    for s, wpt in zip(keep, others):
        t = [x for x in refl if x[zs[i]] == wpt]; assert len(t) == 1; h[(i, s)] = t[0]
gen = []
for s in 'abc':
    g = [0] * 56
    for i in range(4):
        for k, d in enumerate(Dg): g[i * 14 + k] = perm[s][i] * 14 + di[mul(d, h[(i, s)])]
    gen.append(tuple(g))
e = tuple(range(56)); index = {e: 0}; elems = [e]; nbr = []; word = [()]
for x in elems:
    row = []
    for k in range(3):
        y = tuple(gen[k][x[w]] for w in range(56))
        if y not in index: index[y] = len(elems); elems.append(y); word.append(word[index[x]] + (k,))
        row.append(index[y])
    nbr.append(row)
n = len(elems); assert n == 57624
def times(x, y):          # the element x.y: walk y's word from x
    for k in word[y]: x = nbr[x][k]
    return x
def left(k, x):           # the element s_k . x
    return index[tuple(elems[x][gen[k][w]] for w in range(56))]
seven = [y for y in range(n) if times(times(times(times(times(times(y, y), y), y), y), y), y) == 0]
print('the group of star4.py (variant 000): %d elements; with x^7 = 1: %d (= 7^4: %s)' % (n, len(seven), len(seven) == 7 ** 4), flush=True)
def normal_closure(u):
    gens = [u]; grp = {0}
    while True:
        frontier = list(grp)
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = times(x, g)
                    if y not in grp: grp.add(y); new.append(y)
            frontier = new
        more = [c for c in (left(k, times(g, nbr[0][k])) for g in list(grp) for k in range(3)) if c not in grp]          # s g s (s of order two)
        if not more: return grp
        gens.append(more[0])
found = {}
for u in seven[1:]:
    if any(u in M for M in found.values()) and len(found) >= 3: continue
    M = normal_closure(u); key = frozenset(M)
    if key not in found.values(): found[len(found)] = key
    if len(found) > 12: break
subs = sorted(set(found.values()), key=len); print('normal subgroups found inside it, by size: %s' % sorted(len(M) for M in subs), flush=True)
for M in subs:
    M = sorted(M); assert all(x in set(seven) for x in M)
    cls = [-1] * n; q = 0
    for x in range(n):
        if cls[x] < 0:
            for m_ in M: cls[times(x, m_)] = q
            q += 1
    assert q * len(M) == n and min(cls) == 0
    qn = [None] * q
    for x in range(n):
        row = sorted(cls[y] for y in nbr[x])
        if qn[cls[x]] is None: qn[cls[x]] = row
        assert qn[cls[x]] == row
    simple = all(len(set(row)) == 3 and v not in row for v, row in enumerate(qn)); sym = all(v in qn[u] for v, row in enumerate(qn) for u in row)
    seen_ = {0}; todo = [0]
    for v in todo:
        for u in qn[v]:
            if u not in seen_: seen_.add(u); todo.append(u)
    lm_ok = True
    for k in range(3):
        lm = [None] * q
        for x in range(n):
            y = cls[left(k, x)]
            if lm[cls[x]] is None: lm[cls[x]] = y
            lm_ok = lm_ok and lm[cls[x]] == y
        lm_ok = lm_ok and sorted(lm) == list(range(q)) and all(sorted(lm[u] for u in qn[v]) == sorted(qn[lm[v]]) for v in range(q))
    print('normal subgroup of %d elements: the quotient group has %d elements; its graph: three different neighbours and no loop at every point: %s; symmetric: %s; connected: %s; left multiplication by each generator is a symmetry: %s; a multiple of 14: %s; of 336: %s' % (len(M), q, simple, sym, len(seen_) == q, lm_ok, q % 14 == 0, q % 336 == 0), flush=True)
    if simple and sym and len(seen_) == q and lm_ok and q < n:
        json.dump({'file': 'star4-quotient-%d' % q, 'line': 0, 'points': q, 'neighbours': qn}, open(O + 'star4-quotient-%d.json' % q, 'w'))
