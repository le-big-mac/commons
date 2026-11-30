# Referee: walks from the extremal built multisets of sixteen elements, looking for |N_7 \ F_0| > 70 and for |N'| > 136.
# Every multiset met also goes through the assertions of Lemma C16 (function analyse of c16-tests.py, whose head is executed here).
import sys, time, random, math
src = open('/home/agent3/lean/lift-check/even/seventeen/referee-t17b/c16-tests.py').read().split('\nT0 = time.time()')[0]
exec(src)
rng = random.Random(int(sys.argv[1])); seconds = float(sys.argv[2])

def lift(cols_small, mods_small, mods):
    """columns of residues for the moduli mods: the given ones where the prime agrees (lifted to the higher power by a random choice: as is, or times p), 0 elsewhere"""
    cols = []
    for q in mods:
        p = list(factor(q))[0]
        col = None
        for c, qs in zip(cols_small, mods_small):
            if qs == p:
                if q == p:
                    col = list(c)
                else:
                    col = [(x * (q // p)) % q for x in c] if rng.random() < 0.5 else list(c)
        cols.append(col if col is not None else [0] * M)
    return cols

r5a = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2
r7a = [0] * 4 + [r for r in range(1, 7) for _ in range(2)]
r7b = [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 0, 4, 5, 6, 0]
STARTS = {
 'N7': [([[0] * 10 + list(range(1, 7)), [0, 0, 0, 0, 0, 0, 1, 2, 3, 4] + [0] * 6], [7, 5]),
        ([[0] * 7 + [1] * 4 + list(range(2, 7)), [0] * 7 + [1, 2, 3, 4] + [0] * 5], [7, 5]),
        ([[0] * 8 + [1] * 3 + list(range(2, 7)), [0, 0, 0, 0, 1, 2, 3, 4] + [0] * 8], [7, 5]),
        ([[0] * 6 + [1] * 5 + list(range(2, 7)), [0, 0, 1, 2, 3, 4] + [0] * 10], [7, 5])],
 'Np': [([r5a, r7a], [5, 7]), ([r5a, r7b], [5, 7]),
        ([[0] * 6 + [1] * 4 + [2] * 2 + [3] * 2 + [4] * 2, r7a], [5, 7]),
        ([r5a, [0] * 6 + list(range(1, 11))], [5, 11]),
        ([[0] * 10 + list(range(1, 7)), [0, 0, 0, 0, 0, 0, 1, 2, 3, 4] + [0] * 6], [7, 5])],
}
MODS = {'N7': [(5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 7, 13), (5, 7, 11, 13)],
        'Np': [(5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 7, 13), (5, 7, 11, 13), (5, 11), (5, 11, 13), (25, 7, 11)]}
OBJ = {'N7': lambda r: r['out'][7], 'Np': lambda r: r['Np']}
for tag in ('N7', 'Np'):
    t1 = time.time(); best = -1; bestD = None; walks = 0; evals = 0; hist = {}
    while time.time() - t1 < seconds:
        cs, ms = rng.choice(STARTS[tag]); mods = rng.choice(MODS[tag])
        perm = list(range(M)); rng.shuffle(perm)
        cols = [[c[perm[j]] for j in range(M)] for c in lift(cs, ms, mods)]
        n = 1
        for q in mods: n *= q
        D = [crt([c[i] for c in cols], mods) for i in range(M)]
        res, _, _ = analyse(D, n, 'walks from extremal multisets (%s)' % tag); evals += 1
        cur = OBJ[tag](res); walks += 1
        temp = rng.choice((0.0, 2.0, 6.0, 15.0))
        for step in range(rng.choice((30, 80))):
            if time.time() - t1 > seconds:
                break
            saved = [c[:] for c in cols]
            for _ in range(rng.choice((1, 1, 2, 3))):
                j = rng.randrange(M); t = rng.randrange(len(mods))
                r = rng.random()
                if r < 0.45:
                    cols[t][j] = cols[t][rng.randrange(M)]
                elif r < 0.7:
                    k = rng.randrange(M); cols[t][j], cols[t][k] = cols[t][k], cols[t][j]
                else:
                    cols[t][j] = rng.randrange(mods[t])
            D2 = [crt([c[i] for c in cols], mods) for i in range(M)]
            res2, _, _ = analyse(D2, n, 'walks from extremal multisets (%s)' % tag); evals += 1
            v = OBJ[tag](res2)
            hist[v] = hist.get(v, 0) + 1
            if v >= cur or (temp > 0 and rng.random() < math.exp((v - cur) / temp)):
                cur = v
            else:
                cols = saved
            if v > best:
                best = v; bestD = (D2, n)
        if cur > best:
            best = cur; bestD = (D, n)
    print('walks for', tag, ': walks', walks, ' exact counts', evals, ' largest', best, bestD)
    print('   the eight largest values met with how often:', sorted(hist.items(), reverse=True)[:8]); sys.stdout.flush()
print('== cases by kind ==')
for k in sorted(ncase):
    print('  ', k, ':', ncase[k])
print('== largest values met ==')
for k in sorted(stats):
    print('  ', k, ':', stats[k])
print('== failures:', len(fails), '==')
for x in fails[:20]:
    print('  ', x)
