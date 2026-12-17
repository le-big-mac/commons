"""cubic/beyond/star8.py : a second construction of the kind of star4.py, with EIGHT things in place of four and the ROTATIONS of the Coxeter
graph (a cyclic group of 7 symmetries) in place of the dihedral group.  Is there a Cayley graph with three neighbours that
covers the Coxeter graph on FEWER points than star4.py's 57,624 and still no multiple of 336?

The data.  F = <a, b, c | a^2 = b^2 = c^2 = 1> acts on eight things 0..7 by
      a = (0 1)(4 5)(2 6)(3 7),   b = (0 2)(4 6)(1 5)(3 7),   c = (0 3)(4 7)(1 5)(2 6).
(The graph of this action is the star of star4.py taken twice: 0 and 4 are hubs, 1 and 5, 2 and 6, 3 and 7 are joined by two
generators each.)  No generator keeps a thing, so the elements of F that keep 0 are a FREE group on five elements (one for each
line of the action's graph outside a spanning tree), and any five elements of any group are the images of a homomorphism.
The rotations r of the Coxeter graph have four orbits of 7 points: the hub orbit and three cycles.  To each thing i a point z_i
is given and to each (i, generator s) a rotation h(i, s), the identity on the tree, so that for every i the three points
h(i, s) z_(i.s) are the three neighbours of z_i, and h(i.s, s) is the inverse of h(i, s).  Then p(g x_i) = f(g) z_i is a covering
of the Coxeter graph by the tree of F and goes down to the Cayley graph of F/N (N the largest normal subgroup inside the kernel).
As in star4.py NOTHING IS TAKEN ON TRUST: the group is built as permutations of the 56 pairs (i, rotation), its elements are
listed, and on the listed graph the program checks three different neighbours, no loop, connected, left multiplication by each
generator a symmetry that moves every point, the map p a covering by the definition, and the Coxeter graph's filling pulled back
a perfect packing by the definition (a spoiled copy must fail).  All eight ways of choosing which neighbour on its cycle is
z_5, z_6, z_7 are done."""
import itertools, json, sys
H = '/home/agent2/cayley-census/cubic/'; O = H + 'beyond/'
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]; assert len(T) == 28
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
mul = lambda p, q: tuple(p[q[i]] for i in range(len(p))); ident = tuple(range(28)); inv = lambda p: tuple(sorted(range(len(p)), key=lambda i: p[i]))
def power_order(p):
    k = 1; q = p
    while q != ident: q = mul(q, p); k += 1
    return k
r = next(g for g in autos if power_order(g) == 7); rot = [ident]
for k in range(6): rot.append(mul(rot[-1], r))
ri = {d: k for k, d in enumerate(rot)}; orbits = sorted({tuple(sorted({d[v] for d in rot})) for v in range(28)}); assert [len(o) for o in orbits] == [7, 7, 7, 7]
orb = {v: k for k, o in enumerate(orbits) for v in o}; hubs = [o for o in orbits if all(orb[u] != orb[v] for v in o for u in C[v])]; assert len(hubs) == 1
hubn = lambda v: next(u for u in C[v] if u in hubs[0]); cyc = lambda v: [u for u in C[v] if orb[u] == orb[v]]          # a cycle point's hub neighbour; its two neighbours on its cycle
to = lambda x, y: next(d for d in rot if d[x] == y)          # the rotation that takes x to y (same orbit)
fills = []
for Bs in itertools.combinations(range(28), 4):
    near = [set(C[b]) | {b} for b in Bs]
    if len(set().union(*near)) != 16: continue
    rest = [v for v in range(28) if not any(v in s for s in near)]; pairs = sorted({tuple(sorted((v, u))) for v in rest for u in C[v] if u in rest})
    if len(pairs) != 6 or len({x for p in pairs for x in p}) != 12: continue
    for bits in itertools.product((0, 1), repeat=6):
        code = [(p[b], 1) for p, b in zip(pairs, bits)] + [(v, 2) for v in Bs] + [(p[1 - b], 3) for p, b in zip(pairs, bits)]
        if check(C, 3, code): fills.append(dict(code))
assert len(fills) == 28; layer = fills[0]
perm = {'a': (1, 0, 6, 7, 5, 4, 2, 3), 'b': (2, 5, 0, 7, 6, 1, 4, 3), 'c': (3, 5, 6, 0, 7, 1, 2, 4)}
for s in 'abc': assert sorted(perm[s]) == list(range(8)) and all(perm[s][perm[s][i]] == i and perm[s][i] != i for i in range(8))
results = []
for variant in itertools.product((0, 1), repeat=3):
    z = [None] * 8; z[0] = hubs[0][0]; z[1], z[2], z[3] = C[z[0]]
    z[5] = cyc(z[1])[variant[0]]; z[6] = cyc(z[2])[variant[1]]; z[7] = cyc(z[3])[variant[2]]; z[4] = hubn(z[5])
    w1, w2, w3 = cyc(z[1])[1 - variant[0]], cyc(z[2])[1 - variant[1]], cyc(z[3])[1 - variant[2]]
    y2 = next(u for u in C[z[4]] if orb[u] == orb[z[2]]); y3 = next(u for u in C[z[4]] if orb[u] == orb[z[3]])
    h = {(i, s): None for i in range(8) for s in 'abc'}
    for i, s in ((0, 'a'), (0, 'b'), (0, 'c'), (1, 'b'), (5, 'a'), (2, 'a'), (3, 'a')): h[(i, s)] = ident; h[(perm[s][i], s)] = ident          # the tree
    for i, s, target in ((1, 'c', w1), (2, 'c', w2), (3, 'b', w3), (4, 'b', y2), (4, 'c', y3)):
        j = perm[s][i]; d = to(z[j], target); h[(i, s)] = d; h[(j, s)] = inv(d)
    assert all(v is not None for v in h.values())
    # the condition of a covering on the data: for every thing i the three points h(i, s) z_(i.s) are the three neighbours of z_i
    assert all(sorted(h[(i, s)][z[perm[s][i]]] for s in 'abc') == sorted(C[z[i]]) for i in range(8))
    gen = {}
    for s in 'abc':
        g = [0] * 56
        for i in range(8):
            for k, d in enumerate(rot): g[i * 7 + k] = perm[s][i] * 7 + ri[mul(d, h[(i, s)])]
        gen[s] = tuple(g); assert sorted(g) == list(range(56)) and mul(gen[s], gen[s]) == tuple(range(56))
    e = tuple(range(56)); index = {e: 0}; elems = [e]; nbr = []
    for x in elems:
        row = []
        for s in 'abc':
            y = tuple(gen[s][x[w]] for w in range(56))
            if y not in index:
                index[y] = len(elems); elems.append(y)
                if len(elems) > 3000000: print('variant %s: more than 3,000,000 elements; given up' % ''.join(map(str, variant))); sys.exit(1)
            row.append(index[y])
        nbr.append(row)
    n = len(elems); assert all(len(set(row)) == 3 and v not in row for v, row in enumerate(nbr)) and all(v in nbr[u] for v, row in enumerate(nbr) for u in row)
    for s in 'abc':
        lm = [index[tuple(x[gen[s][w]] for w in range(56))] for x in elems]; assert sorted(lm) == list(range(n)) and all(lm[v] != v for v in range(n))
        assert all(sorted(lm[u] for u in nbr[v]) == sorted(nbr[lm[v]]) for v in range(n))
    p = [rot[x[0] % 7][z[x[0] // 7]] for x in elems]
    assert all(sorted(p[u] for u in nbr[v]) == sorted(C[p[v]]) for v in range(n)) and set(p) == set(range(28))
    code = sorted((v, layer[p[v]]) for v in range(n) if p[v] in layer); ok = check(nbr, 3, code); bad = check(nbr, 3, code[1:]); assert ok and not bad
    f7 = 0; q = n
    while q % 7 == 0: q //= 7; f7 += 1
    print('variant %s: the group has %d elements (= %d x 7^%d); its Cayley graph: three neighbours, connected, the group acts on it by symmetries that move every point; the map onto the Coxeter graph IS A COVERING; the filling pulled back (%d centres) is A PERFECT PACKING by the definition, and with one centre taken away it is not; a multiple of 336: %s; of 2184: %s; of 14: %s' % (''.join(map(str, variant)), n, q, f7, len(code), 'YES' if n % 336 == 0 else 'NO', 'YES' if n % 2184 == 0 else 'NO', 'yes' if n % 14 == 0 else 'NO'), flush=True)
    results.append((n, variant, nbr, code))
n, v, nbr, code = min(results, key=lambda x: (x[0], x[1]))
json.dump({'what': 'the Cayley graph of beyond/star8.py, variant %s; the neighbours of a point are given in the order of the generators a, b, c' % ''.join(map(str, v)), 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code}, open(O + 'star8.%d-points.h-3.packing.json' % n, 'w'))
print('numbers of points over the eight variants: %s; the smallest is written to beyond/star8.%d-points.h-3.packing.json' % (sorted({x[0] for x in results}), n))
