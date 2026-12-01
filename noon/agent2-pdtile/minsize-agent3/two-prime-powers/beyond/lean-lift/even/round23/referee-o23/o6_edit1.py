# one-off edit of o6_test.py: more adversarial joint designs (single elements of 11 / 13 inside one class of 7 with the
# other classes as transversals of the small classes of 7 or at random; a full group of 11 at level 2 with elements
# outside it; a focused mode f).
p = 'o6_test.py'
s = open(p).read()
old_order = s[s.index("def order_from(clsref, how):"):s.index("def gen_prime(q, v, clsref, tag):")]
new_order = '''def order_from(clsref, how):
    """an order of the 22 elements: by the classes of a reference column (largest class first), reversed, at random;
    'trans': one class K first, then the other elements as transversals of the other classes; 'krand': K first, the others
    at random."""
    if how == 'rand' or clsref is None:
        o = list(range(M)); rnd.shuffle(o); return o
    size = Ctr(clsref)
    if how in ('trans', 'krand'):
        cl = sorted(size, key=lambda c: (-size[c], rnd.random()))
        K = cl[0] if rnd.random() < 0.7 else rnd.choice(cl)
        first = [j for j in range(M) if clsref[j] == K]; rnd.shuffle(first)
        rest = [j for j in range(M) if clsref[j] != K]; rnd.shuffle(rest)
        if how == 'trans':
            rank = {}; seen = Ctr()
            for j in rest:
                rank[j] = seen[clsref[j]]; seen[clsref[j]] += 1
            rest.sort(key=lambda j: (rank[j], clsref[j]))
        return first + rest
    o = sorted(range(M), key=lambda j: (-size[clsref[j]], clsref[j], rnd.random()))
    if how == 'rev':
        o.reverse()
    if how == 'swap':
        for _ in range(rnd.choice([1, 1, 2, 3])):
            a, b = rnd.sample(range(M), 2)
            o[a], o[b] = o[b], o[a]
    return o


'''
assert s.count(old_order) == 1
s = s.replace(old_order, new_order)

old = "    how = rnd.choice(['by', 'by', 'rev', 'rand', 'swap'])\n    order = order_from(clsref, how)\n    r = rnd.random()\n"
new = ("    how = rnd.choice(['by', 'by', 'rev', 'rand', 'swap', 'trans', 'trans', 'krand', 'krand'])\n    order = order_from(clsref, how)\n    r = rnd.random()\n"
       "    if q == 11 and v == 2 and rnd.random() < 0.25:\n"
       "        # level 1 of 11 not live; one class modulo 11 is a full group at level 2 with single elements, the others lie outside it\n"
       "        g = rnd.randrange(11, M)\n"
       "        rest = M - g\n"
       "        sizes1 = [g] + ([rest] if rnd.random() < 0.6 or rest < 2 else [rest // 2, rest - rest // 2])\n"
       "        cls = assign(sizes1, order)\n"
       "        G = [j for j in order if cls[j] == 0]\n"
       "        pp = list(rnd.choice(parts_exact(g, 11)))\n"
       "        if rnd.random() < 0.7:\n"
       "            pp.sort()\n"
       "        d = [rnd.randrange(3) for _ in range(M)]\n"
       "        digs = rnd.sample(range(11), 11); pos = 0\n"
       "        for ci, sz in enumerate(pp):\n"
       "            for _ in range(sz):\n"
       "                d[G[pos]] = digs[ci]; pos += 1\n"
       "        return column(q, v, cls, 1, d), cls, '11:a full group at level 2 with elements outside it,' + how\n")
assert s.count(old) == 1
s = s.replace(old, new)

old = ("        parts = rnd.choice(PARTS[q])\n        if rnd.random() < 0.5:\n            parts = max(PARTS[q], key=lambda t: (sum(1 for s in t if s == 1) + rnd.random() * 3))\n")
new = ("        parts = rnd.choice(PARTS[q])\n        if rnd.random() < 0.5:\n"
       "            need = {11: 7, 13: 10}.get(q, 0)\n"
       "            parts = rnd.choice([t for t in PARTS[q] if sum(1 for s in t if s == 1) >= need])\n")
assert s.count(old) == 1
s = s.replace(old, new)

old = "    order = order_from(clsref, rnd.choice(['rand', 'by', 'rev', 'swap']))\n    parts = list(L)\n"
new = "    order = order_from(clsref, rnd.choice(['rand', 'by', 'rev', 'swap', 'trans', 'krand']))\n    parts = list(L)\n"
assert s.count(old) == 1
s = s.replace(old, new)

old = "    if rnd.random() < pfive:\n        L = rnd.choice(FIVEL)\n"
new = ("    if rnd.random() < pfive:\n        L = rnd.choice(FIVEL)\n"
       "        if MODE == 'f' and rnd.random() < 0.5:\n            L = rnd.choice([(8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2)])\n")
assert s.count(old) == 1
s = s.replace(old, new)

old = "    n = rnd.choice(MODS_A if mode == 'a' else MODS_B)\n"
new = "    n = rnd.choice(MODS_F if mode == 'f' else (MODS_A if mode == 'a' else MODS_B))\n"
assert s.count(old) == 1
s = s.replace(old, new)

old = "MODS_B = ["
new = "MODS_F = [77] * 5 + [847] * 4 + [1001] * 3 + [91] * 2 + [539, 7007, 11011]\nMODS_B = ["
assert s.count(old) == 1
s = s.replace(old, new)

old = "    col7, cls7 = gen_seven(f[7], ref, 0.88 if mode == 'a' else 0.8)\n"
new = "    col7, cls7 = gen_seven(f[7], ref, 1.0 if mode == 'f' else (0.88 if mode == 'a' else 0.8))\n"
assert s.count(old) == 1
s = s.replace(old, new)

old = "        order = order_from(ref7, rnd.choice(['by', 'rev', 'rand', 'swap']))\n        cls11 = assign([12] + [1] * 10, order)\n"
new = "        order = order_from(ref7, rnd.choice(['by', 'rev', 'rand', 'swap', 'trans', 'krand']))\n        cls11 = assign([12] + [1] * 10, order)\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('edited')
