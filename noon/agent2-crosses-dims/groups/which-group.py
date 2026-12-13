# which-group.py : the group of 2184 elements of check2184.py IS the group PGL(2, 13) of all maps x -> (a x + b)/(c x + d) of the line of 13
# points with a point "infinity" added.  How: an element u of order 13 is found; it fixes one vertex of Y (call it infinity) and moves the
# other 13 round; they are numbered 0, 1, ..., 12 along u, so that u is x -> x + 1.  Then each of the three involutions is compared with every
# map (a x + b)/(c x + d) modulo 13; if each is one of them, the group lies in PGL(2, 13), and both have 2184 elements.
import json, itertools
d = json.load(open('/home/agent2/crosses-dims/groups/cover.json')); gens = [tuple(g) for g in d['best3']['gens']]; names = d['names']; N = 14
mul = lambda g, s: tuple(s[g[i]] for i in range(N)); e = tuple(range(N))
elems = {e}; order = [e]; i = 0
while i < len(order):
    g = order[i]; i += 1
    for s in gens:
        x = mul(g, s)
        if x not in elems: elems.add(x); order.append(x)
def power(g, k):
    y = e
    for _ in range(k): y = mul(y, g)
    return y
u = next(g for g in order if g != e and power(g, 13) == e); fixed = [i for i in range(N) if u[i] == i]; assert len(fixed) == 1
INF = 13; lab = {fixed[0]: INF}; v = min(i for i in range(N) if i != fixed[0])
for k in range(13): lab[v] = k; v = u[v]
assert len(lab) == 14 and sorted(lab.values()) == list(range(14))
inv13 = lambda x: pow(x, 11, 13)
def mobius(a, b, c, dd):
    out = {}
    for x in list(range(13)) + [INF]:
        if x == INF: num, den = a, c
        else: num, den = (a * x + b) % 13, (c * x + dd) % 13
        out[x] = INF if den == 0 else (num * inv13(den)) % 13
    return out
maps = {}
for a, b, c, dd in itertools.product(range(13), repeat=4):
    if (a * dd - b * c) % 13: maps[tuple(sorted(mobius(a, b, c, dd).items()))] = (a, b, c, dd)
found = []
for g in gens:
    asmap = tuple(sorted((lab[i], lab[g[i]]) for i in range(N))); found.append(maps.get(asmap))
print('maps (a x + b)/(c x + d) modulo 13 with a d - b c not 0, as permutations of the 14 points: %d different ones' % len(maps))
print('the element of order 13 fixes the vertex %s; the other vertices numbered along it: %s' % (names[fixed[0]], ', '.join('%s = %d' % (names[i], lab[i]) for i in sorted(lab, key=lambda i: lab[i]) if lab[i] != INF)))
for g, f in zip(gens, found): print('   an involution of Y is the map x -> (%d x + %d)/(%d x + %d)' % f if f else '   an involution of Y is NOT such a map')
print('so the group of 2184 elements is PGL(2, 13): %s' % ('yes' if all(found) and len(order) == len(maps) == 2184 else 'NOT SHOWN'))
