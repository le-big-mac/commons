# srch_r.py -- the referee's search for a multiset with first split (10,4,4) and |S' u N'| above 634 (the proof's
# number) or 656 (what the row needs).  Moduli 3*m, m prime to 3 (there III is empty and the count of bad signings is
# 48620 + 6960 + |S' u N'|; a 3-tree with III = 1368 can be put on top of any of them).  Annealing on
# |S'| + |N'| (the quantity of Theorem R); every count exact (rfc.pieces).
# usage: srch_r.py SEED SECONDS
import sys, time, random, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
MODS = [(3, 5, 7), (3, 5, 7), (3, 25, 7), (3, 5, 49), (3, 5, 7, 11), (3, 5, 7, 13), (3, 25), (3, 5, 11), (3, 125)]
ROW = [0] * 10 + [1] * 4 + [2] * 4


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


KS = list(comps(4, 5))
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]


def start(mods):
    kind = rnd.choice(['heavy', 'heavy', 'heavy', 'pairs', 'rand', 'odd'])
    comp = [ROW[:]]
    q5 = mods[1]
    if kind == 'heavy':
        s = list(rnd.choice(HEAVY))
        while True:
            ky, kz = rnd.choice(KS), rnd.choice(KS)
            c = [z - x - y for x, y, z in zip(ky, kz, s)]
            if min(c) >= 0:
                break
        col = []
        for r, vec in ((0, c), (1, ky), (2, kz)):
            for t in range(5):
                col += [t] * vec[t]
    elif kind == 'pairs':
        col = []
        for i in range(9):
            x = rnd.randrange(5)
            col += [x, x]
    elif kind == 'odd':   # sizes like (7,5,2,2,2), (9,3,2,2,2): S' alone can be 80 there
        s = rnd.choice([(7, 5, 2, 2, 2), (7, 4, 3, 2, 2), (9, 3, 2, 2, 2), (5, 5, 4, 2, 2)])
        col = [t for t in range(5) for _ in range(s[t])]
        rnd.shuffle(col)
    else:
        col = [rnd.randrange(5) for _ in range(18)]
    if q5 > 5:
        dm = rnd.choice(['zero', 'bycol', 'rand'])
        dig = {}
        col = [(x + 5 * (0 if dm == 'zero' else (dig.setdefault(x, rnd.randrange(q5 // 5)) if dm == 'bycol' else rnd.randrange(q5 // 5)))) % q5 for x in col]
    comp.append(col)
    for q in mods[2:]:
        mode = rnd.choice(['pairs', 'few', 'rand', 'special'])
        if mode == 'pairs':
            col = []
            for i in range(9):
                x = rnd.randrange(q)
                col += [x, x]
        elif mode == 'few':
            pool = [rnd.randrange(q) for _ in range(rnd.choice([2, 3, 4]))]
            col = [rnd.choice(pool) for _ in range(18)]
        elif mode == 'special' and q % 7 == 0:
            u = rnd.sample(range(7), 7)
            cres = [u[2 + j // 2] for j in range(10)]
            rnd.shuffle(cres)
            col = cres + [u[0], u[0], u[1], u[1]] + [u[0], u[0], u[1], u[1]]
        else:
            col = [rnd.randrange(q) for _ in range(18)]
        comp.append(col)
    return comp


def value(comp, mods):
    n = 1
    for q in mods:
        n *= q
    B = [rfc.crt([c[i] for c in comp], list(mods)) for i in range(18)]
    r = rfc.pieces(B, n)
    assert r['split'] == (10, 4, 4) and r['E'] == 6960 and r['cover']
    return r['S1'] + r['N1'], r, B, n


t0 = time.time()
best = {}
overall = (0, None)
bestU = (0, None)
nev = 0
nstarts = 0
while time.time() - t0 < secs:
    mods = rnd.choice(MODS)
    comp = start(mods)
    f, r, B, n = value(comp, mods)
    nev += 1
    nstarts += 1
    T = 12.0
    steps = 0
    stall = 0
    while time.time() - t0 < secs and stall < 120 and steps < 500:
        steps += 1
        new = [c[:] for c in comp]
        ci = rnd.randrange(1, len(mods))
        q = mods[ci]
        mv = rnd.random()
        if mv < 0.45:
            i = rnd.randrange(18)
            new[ci][i] = rnd.randrange(q)
        elif mv < 0.75:
            i = rnd.randrange(18)
            tw = [j for j in range(18) if j != i and all(c[j] == c[i] for c in comp)]
            x = rnd.randrange(q)
            new[ci][i] = x
            if tw:
                new[ci][rnd.choice(tw)] = x
        else:
            i, j = rnd.sample(range(18), 2)
            new[ci][i], new[ci][j] = new[ci][j], new[ci][i]
        if new == comp:
            continue
        f2, r2, B2, n2 = value(new, mods)
        nev += 1
        if f2 >= f + T * math.log(max(rnd.random(), 1e-12)):
            if f2 > f:
                stall = 0
            comp, f, r, B = new, f2, r2, B2
        stall += 1
        T = max(1.0, T * 0.99)
        if f > best.get(n, (0,))[0]:
            best[n] = (f, r['S1'], r['N1'], r['S1uN1'], r['bad'], sorted(B), tuple(sorted((sum(1 for b in B if b % 5 == t) for t in range(5)), reverse=True)))
        if r['S1uN1'] > bestU[0]:
            bestU = (r['S1uN1'], (n, sorted(B), r['S1'], r['N1'], r['bad']))
        if f > 634 or r['S1uN1'] > 634:
            print('ABOVE 634:', n, sorted(B), {k: v for k, v in r.items() if not k.startswith('_')}, flush=True)
print('referee\'s search: seed %d, %d seconds, %d starts, %d exact counts; first split (10,4,4) held; moduli 3*m' % (seed, secs, nstarts, nev))
for n in sorted(best):
    f, s1, n1, u, bad, B, cl = best[n]
    print('  Z_%d: largest |S\'| + |N\'| met %d (|S\'| %d, |N\'| %d, union %d, bad signings %d), classes modulo 5 %s: %s' % (n, f, s1, n1, u, bad, cl, B))
print('  LARGEST |S\'| + |N\'| met: %d ; LARGEST |S\' u N\'| met: %d at %s' % (max(v[0] for v in best.values()), bestU[0], bestU[1]))
