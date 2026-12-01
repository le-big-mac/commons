# run4.py -- the two referees' remarks that carry 8458 and 8430, held against counts from the definition:
#   fourteen elements: |N'| <= 22 if N_5 is empty (T14's Lemma N14 with Remark N14': |N_7x| <= 20, |N_11| <= 2)
#   sixteen elements:  |N'| <= 96 if N_5 is empty (T16's Remark N16')
# climbs on |N'| among the multisets with N_5 empty, from starts that lay one full group of 7 with single elements.
# usage: run4.py SECONDS SEED M     (M = 14 or 16)
import sys, time, numpy as np
from chk import n5, crt
from zc import factorize

t0 = time.time()
budget = float(sys.argv[1]); seed = int(sys.argv[2]); M = int(sys.argv[3])
rng = np.random.default_rng(seed)
LIMIT = 22 if M == 14 else 96
MODS = [(5, 7), (5, 7), (25, 7), (5, 7, 11), (5, 49), (5, 7, 13)]

def score(res, mods):
    n = 1
    for q in mods: n *= q
    U = [crt([(res[j][i], q) for j, q in enumerate(mods)]) for i in range(M)]
    nU, c5, _, _ = n5(U, n)
    return (nU if c5 == 0 else -1), nU, c5, U, n

def start(mods):
    res = []
    for q in mods:
        p = min(factorize(q))
        if p == 7:      # one full group with k single elements, the rest in one or two classes
            k = int(rng.integers(3, 7)); v = [0] * M
            idx = rng.permutation(M)
            for t in range(k): v[int(idx[t])] = t + 1
            if k < 6:
                for i in idx[k:k + int(rng.integers(2, 6))]: v[int(i)] = 6
        elif p == 5:
            v = [int(x) for x in rng.integers(0, 5, size=M)]
            if rng.random() < 0.5:
                big = int(rng.integers(0, 5))
                for i in rng.choice(M, size=int(rng.integers(5, 11)), replace=False): v[int(i)] = big
        else:
            v = [0] * M
            if rng.random() < 0.7:
                for t, i in enumerate(rng.choice(M, size=min(p - 1, 4 if p == 11 else 2), replace=False)): v[int(i)] = t + 1
        if q > p: v = [a + p * int(b) for a, b in zip(v, rng.integers(0, 2, size=M))]
        res.append(v)
    return res

best = (-1,); evals = 0; climbs = 0; fails = 0; hist = {}
while time.time() - t0 < budget:
    mods = MODS[int(rng.integers(len(MODS)))]
    res = start(mods); sc = score(res, mods); evals += 1; stale = 0
    while stale < 60 and time.time() - t0 < budget:
        j = int(rng.integers(len(mods))); i = int(rng.integers(M)); old = res[j][i]
        res[j][i] = int(rng.integers(mods[j])) if rng.random() < 0.7 else res[j][int(rng.integers(M))]
        new = score(res, mods); evals += 1
        if new[0] >= sc[0]:
            stale = 0 if new[0] > sc[0] else stale + 1
            sc = new
        else:
            res[j][i] = old; stale += 1
        if new[0] > LIMIT:
            fails += 1; print('ABOVE THE REMARK:', M, 'elements, |N\'| =', new[1], 'with N_5 empty, on Z_%d' % new[4], sorted(new[3]), flush=True)
    climbs += 1
    hist[sc[0]] = hist.get(sc[0], 0) + 1
    if sc[0] > best[0]: best = (sc[0], sc[4], sorted(sc[3]))
print(M, 'elements, seed', seed, ': climbs', climbs, '; evaluations', evals, '; above', LIMIT, 'with N_5 empty:', fails, '; seconds', round(time.time() - t0, 1))
print('   largest |N\'| met with N_5 empty:', best)
print('   ends of climbs (|N\'| with N_5 empty: how often):', sorted(hist.items()))
