# Referee: Statement N14+ on multisets of fourteen elements BUILT so that the second and the third form of divisor occur
# (7^l 5^(i_1) and 11^a 5^(i_1)), with their neighbours by exchanges.   usage: st14b.py SEED SECONDS
import sys, time, random
import rlib
import importlib.util
spec = importlib.util.spec_from_file_location('st', 'st1014.py')
src = open('st1014.py').read().split("if sys.argv[1] == 'exh10':")[0]
ns = {}
exec(src, ns)
check14 = ns['check14']
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
def spread(cnt):
    perm = [1, 2, 3, 4]; rng.shuffle(perm)
    out = [0] * cnt[0]
    for c, x in zip(perm, cnt[1:]): out += [c] * x
    return out
T3 = [[1, 2, 0, 0, 0], [3, 0, 0, 0, 0]]
SEVEN = [((8,), [[4, 1, 1, 1, 1], [2, 3, 1, 1, 1], [0, 3, 3, 1, 1], [0, 5, 1, 1, 1]]),
         ((5, 4), None), ((6, 3), None), ((4, 3, 3), None)]
OPT = {5: [[1, 2, 2, 0, 0], [3, 2, 0, 0, 0], [5, 0, 0, 0, 0], [1, 4, 0, 0, 0]], 4: [[0, 1, 1, 1, 1]], 6: [[0, 3, 1, 1, 1], [2, 1, 1, 1, 1]], 3: T3,
       8: [[4, 1, 1, 1, 1], [2, 3, 1, 1, 1], [0, 3, 3, 1, 1], [0, 5, 1, 1, 1]]}
seen = set(); count = fails = 0; kinds = {}; hist = {}
starts = 0
while time.time() - t0 < secs:
    starts += 1
    if rng.random() < 0.5:
        r11 = list(range(1, 11)) + [0] * 4
        r5 = [0] * 10 + [1, 2, 3, 4]
        mods, comps = [5, 11], [r5, r11]
        u = rng.random()
        if u < 0.3:
            mods[0] = 25; comps[0] = [5 * x + rng.choice([0, 1]) * 0 for x in r5]
        if rng.random() < 0.5:
            mods.append(7); comps.append(rng.choice([[0] * 14, [rng.randrange(2) for _ in range(14)], [0] * 8 + [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6] + [0] * 8]))
    else:
        rs, _ = rng.choice(SEVEN)
        nsing = 7 - len(rs)
        r7, r5 = [], []
        for t, r in enumerate(rs):
            r7 += [t] * r; r5 += spread(rng.choice(OPT[r]))
        r7 += list(range(len(rs), 7)); r5 += [0] * nsing
        mods, comps = [5, 7], [r5, r7]
        if rng.random() < 0.3:
            mods.append(11); comps.append(rng.choice([[0] * 14, list(range(1, 11)) + [0] * 4, [0] * 4 + list(range(1, 11))]))
    n = 1
    for q in mods: n *= q
    for step in range(40):
        new = [list(c) for c in comps]
        if step:
            k = rng.randrange(len(mods)); i, j = rng.sample(range(14), 2)
            if new[k][i] == new[k][j]: continue
            if rng.random() < 0.8: new[k][i], new[k][j] = new[k][j], new[k][i]
            else: new[k][i] = new[k][j]
        B = [rlib.crt([c[i] for c in new], mods) for i in range(14)]
        key = (n, tuple(sorted(B)))
        if key in seen: continue
        seen.add(key)
        c, kk, f = check14(B, n)
        count += 1
        kinds[tuple(sorted(kk))] = kinds.get(tuple(sorted(kk)), 0) + 1
        hist[c] = hist.get(c, 0) + 1
        if f:
            fails += 1
            if fails <= 5: print('FAILURE', f, 'Z_%d' % n, sorted(B), flush=True)
        if kk and rng.random() < 0.6: comps = new
print('fourteen elements, built for the forms 7^l 5^(i_1) and 11^a 5^(i_1), seed %d: %d starts, %d different multisets, %.0f seconds, failures %d' % (seed, starts, count, time.time() - t0, fails))
print('number of multisets by |N\'|:', dict(sorted(hist.items())))
print('multisets by the forms at which some signing of N\' without fourteen equal signs is bad:', kinds)
print('false positives of the modular filter:', rlib.FALSEPOS[0])
