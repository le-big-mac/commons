"""A search from below for eighteen elements with |Z(C)| above the numbers of Theorem 8's four first rows, from the definition.
usage: t_g.py SEED SECONDS
Z_(81*25*7): the 3-trees of the named multisets (residues modulo 81), the residues modulo 25 from lists of sizes at level 1
(with a second level inside the classes), the residues modulo 7 from pools or by the 3-residue.
Asserted: Lemma 1; |Z(C)| <= 8468, 8458, 8468, 8430 for (6,6,6), (10,4,4), (8,6,4), (14,2,2); for (6,6,6) |S'| <= 36.
"""
import sys, time, random
import rf
SEED, SECS = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(SEED)
n = 81 * 25 * 7; mods = [81, 25, 7]
named81 = {
    (6, 6, 6): [[558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381],
                [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315]],
    (14, 2, 2): [[244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]],
    (10, 4, 4): [[66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]],
    (8, 6, 4): [[1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595]],
}
ROW = {(6, 6, 6): 8468, (10, 4, 4): 8458, (8, 6, 4): 8468, (14, 2, 2): 8430}
LISTS = [(6, 3, 3, 3, 3), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (5, 4, 3, 3, 3), (4, 4, 4, 3, 3), (6, 4, 3, 3, 2)]
stats = {}
t0 = time.time(); count = 0
while time.time() - t0 < SECS:
    split = rnd.choice(list(ROW))
    src = rnd.choice(named81[split])
    q = 27 if split == (8, 6, 4) else 81
    r3 = [c % q + (q * rnd.randrange(3) if q == 27 else 0) for c in src]
    sizes = list(rnd.choice(LISTS)); rnd.shuffle(sizes)
    lab = []
    for t, s in enumerate(sizes):
        pl = [rnd.randrange(5) for _ in range(rnd.choice([1, 1, 1, 2, 5]))]
        lab += [t + 5 * rnd.choice(pl) for _ in range(s)]
    j1, classes = rf.split3([rf.crt([a, 0, 0], mods) for a in r3], n)
    u = rnd.random()
    order = list(range(18))
    if u < .35:
        rnd.shuffle(lab)
    elif u < .7:      # equal 3-residues get neighbouring labels
        order.sort(key=lambda k: (r3[k], rnd.random()))
        blocks = [lab[i:i + 2] for i in range(0, 18, 2)]; rnd.shuffle(blocks)
        lab = [x for b in blocks for x in b]
    else:             # each class modulo 3 gets about the same share of every label (the vectors (2,1,1,1,1) and the like)
        byc = [list(c) for c in classes]
        for c in byc:
            rnd.shuffle(c)
        order = [c[i] for i in range(max(len(c) for c in byc)) for c in byc if i < len(c)]
    pl = [rnd.randrange(7) for _ in range(rnd.choice([1, 1, 2, 3, 7]))]
    l7 = [rnd.choice(pl) for _ in range(18)]
    C = [0] * 18
    for pos, k in enumerate(order):
        C[k] = rf.crt([r3[k], lab[pos], l7[k]], mods)
    r = rf.analyse(C, n)
    sp = r['split']
    if sp not in ROW:
        continue
    count += 1
    assert r['L1a'] and r['L1b'] and r['L1c'], ('Lemma 1', C, n)
    assert r['Z'] <= ROW[sp], ('Theorem 8 row', C, n, sp, r)
    if sp == (6, 6, 6):
        assert r['Sp'] <= 36 and r['ZIII'] <= 1248 and r['E'] == 7184, ('Proposition 7', C, n, r)
    key = 'split %s: multisets' % (sp,)
    stats[key] = stats.get(key, 0) + 1
    key = 'split %s: largest |Z(C)| met (asserted at most %d)' % (sp, ROW[sp])
    if r['Z'] > stats.get(key, (0,))[0]:
        stats[key] = (r['Z'], 's_C', r['s'], C)
print('modulus', n, 'seed', SEED, 'seconds', int(time.time() - t0), '; multisets', count, '; no assertion failed')
for key in sorted(stats):
    print('  ', key, ':', stats[key])
