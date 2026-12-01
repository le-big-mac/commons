# run8.py -- climbs from below on Z_(3m) (classes modulo 3; S' and s_C depend on the residues modulo m and the classes only):
#   split 8: first split (8,6,4), score |S'|  (the text proves 164, my report 126; largest known 120)
#   split 10: first split (10,4,4), score s_C (the text proves 130; largest known 130)
# usage: run8.py SECONDS SEED SPLIT
import sys, time, numpy as np
from zc import analyse, factorize
from chk import crt

t0 = time.time(); budget = float(sys.argv[1]); seed = int(sys.argv[2]); which = int(sys.argv[3])
rng = np.random.default_rng(seed)
sizes = (8, 6, 4) if which == 8 else (10, 4, 4)
key = 'Sp' if which == 8 else 'sC'
cls3 = [0] * sizes[0] + [1] * sizes[1] + [2] * sizes[2]
MODS = [(5, 7), (5, 7), (25,), (25, 7), (5, 11), (5, 7, 11), (5, 49)]
if which == 8:
    STARTS5 = [[1, 1, 2, 2, 3, 3, 4, 4] + [0] * 6 + [0] * 4, [0, 0, 1, 1, 2, 2, 3, 3] + [4, 4, 0, 0, 0, 0] + [0, 0, 4, 4],
               [0, 0, 1, 1, 2, 2, 3, 3] + [0, 0, 1, 1, 4, 4] + [2, 3, 4, 4]]
else:
    STARTS5 = [[0, 0, 0, 0, 1, 1, 2, 2, 3, 4] + [0, 0, 3, 4] + [0, 0, 3, 4], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 8,
               [0, 0, 0, 0, 1, 1, 2, 2, 3, 3] + [1, 1, 4, 4] + [0, 0, 4, 4]]

def score(res, mods):
    n = 3
    for q in mods: n *= q
    C = [crt([(cls3[i], 3)] + [(res[j][i], q) for j, q in enumerate(mods)]) for i in range(18)]
    r = analyse(C, n)
    return r[key], r['Sp'], r['sC'], n, C

best = (-1,); evals = 0; climbs = 0; hist = {}
while time.time() - t0 < budget:
    mods = MODS[int(rng.integers(len(MODS)))]
    res = []
    for q in mods:
        p = min(factorize(q))
        if p == 5:
            v = list(STARTS5[int(rng.integers(len(STARTS5)))]) if rng.random() < 0.7 else [int(x) for x in rng.integers(0, 5, size=18)]
        else:
            m0 = int(rng.integers(0, 3))
            v = [0] * 18 if m0 == 0 else ([int(x) for x in rng.integers(0, p, size=9) for _ in (0, 1)] if m0 == 1 else [int(x) for x in rng.integers(0, p, size=18)])
        if q > p: v = [a + p * int(b) for a, b in zip(v, rng.integers(0, 2, size=18))]
        res.append(v)
    sc = score(res, mods); evals += 1; stale = 0
    while stale < 40 and time.time() - t0 < budget:
        j = int(rng.integers(len(mods))); i = int(rng.integers(18)); old = res[j][i]
        res[j][i] = int(rng.integers(mods[j])) if rng.random() < 0.6 else res[j][int(rng.integers(18))]
        new = score(res, mods); evals += 1
        if new[0] >= sc[0]:
            stale = 0 if new[0] > sc[0] else stale + 1
            sc = new
        else:
            res[j][i] = old; stale += 1
    climbs += 1; hist[sc[0]] = hist.get(sc[0], 0) + 1
    if sc[0] > best[0]: best = (sc[0], sc[1], sc[2], sc[3], sorted(sc[4]))
print('first split', sizes, 'seed', seed, ': climbs', climbs, '; evaluations', evals, '; seconds', round(time.time() - t0, 1))
print('   largest', key, 'met:', best[0], '(|S\'| =', best[1], ', s_C =', best[2], ') on Z_%d' % best[3], best[4])
print('   ends of climbs (value: how often), largest first:', sorted(hist.items(), reverse=True)[:10])
