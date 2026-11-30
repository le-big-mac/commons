# t_classes.py SEED SECONDS -- Fact 3, Lemma L6, Lemma L8 (and K6, S8 as they stand) on random and built classes.
import sys, time
import numpy as np
import exact3 as ex, chk, gen, built

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
QS = [1, 5, 7, 35]
cnt = {}
osplit = {}
twolev = 0
bcnt = {}
bO = {}
while time.time() - t0 < secs:
    if rng.random() < 0.3:
        K, n, m, name = built.built(rng)
        bcnt[name] = bcnt.get(name, 0) + 1
        a = chk.check6(K, n) if m == 6 else chk.check8(K, n)
        if a['O']:
            bO[name] = bO.get(name, 0) + 1
            osplit[(m, a['split'])] = osplit.get((m, a['split']), 0) + 1
            if m == 8 and len(set(a['lev'].values())) > 1:
                twolev += 1
        continue
    k = int(rng.integers(1, 6))
    q = QS[int(rng.integers(4))]
    if k == 5 and q == 35 and rng.random() < 0.7:
        q = QS[int(rng.integers(3))]
    P = 3 ** k
    n = P * q
    m = [3, 6, 8, 8][int(rng.integers(4))]
    j = int(rng.integers(1, k + 1))
    if m == 3:
        split = None
    else:
        split = gen.PARTS[m][int(rng.integers(len(gen.PARTS[m])))] if rng.random() < 0.8 else None
        if split is not None and len(split) == 1:
            split = None
    T3 = gen.class3(m, split, j, k, rng)
    K = gen.build(T3, P, q, rng)
    key = (m, k, q)
    cnt[key] = cnt.get(key, 0) + 1
    if m == 3:
        chk.check3(K, n)
    elif m == 6:
        a = chk.check6(K, n)
        if a['O']:
            osplit[(6, a['split'])] = osplit.get((6, a['split']), 0) + 1
    else:
        a = chk.check8(K, n)
        if a['O']:
            osplit[(8, a['split'])] = osplit.get((8, a['split']), 0) + 1
            if len(set(a['lev'].values())) > 1:
                twolev += 1
print("seed", seed, "seconds %.0f" % (time.time() - t0))
tot = {}
for (m, k, q), c in sorted(cnt.items()):
    tot[m] = tot.get(m, 0) + c
print("classes by size:", tot)
print("by (size, k, q):", sorted(cnt.items()))
print("built classes by shape:", sorted(bcnt.items()))
print("built classes with O nonempty:", sorted(bO.items()))
print("classes with O nonempty, by (size, 3-split):", sorted(osplit.items()))
print("classes of eight with two levels:", twolev)
print("largest values met:")
for name in sorted(chk.MET):
    print("   ", name, "=", chk.MET[name])
print("FAILURES:", len(chk.FAIL))
for f in chk.FAIL[:40]:
    print("   ", f)
