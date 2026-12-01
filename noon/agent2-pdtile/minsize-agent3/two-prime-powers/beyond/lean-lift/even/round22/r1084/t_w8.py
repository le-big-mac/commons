"""R1084: test of Fact W8 on multisets Y of eight elements alone, by exact counts.  W(Y) = the signings of sum 0 that are
bad at some d = 3^v e with v >= j_Y and not bad at e.  ASSERTED: |W(Y)| <= the number of the 3-split of Y
(0 for (8), (7,1), (5,2,1), (4,4), (4,3,1); 24 for (4,2,2); 16 for (6,2); 6 for (5,3); 8 for (6,1,1); 4 for (3,3,2));
for (4,2,2): every such (kappa, d) has v = j_Y; |O(Y)| <= 8 and every signing of O(Y) has ONE level, >= j_Y;
(added for the second run, Remark W) every such (kappa, d) has v among the levels of O(Y), unless Y is (6,1,1).
usage: t_w8.py seed seconds"""
import sys, random, time
import numpy as np
import r1084lib as L
import t_pairs

WB = {(8,): 0, (7, 1): 0, (5, 2, 1): 0, (4, 4): 0, (4, 3, 1): 0, (4, 2, 2): 24, (6, 2): 16, (5, 3): 6, (6, 1, 1): 8, (3, 3, 2): 4}
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time(); sy = L.sums(8)
stat = {}; cnt = 0
while time.time() - t0 < secs:
    q = rng.choice([5, 5, 7, 35, 25, 11, 55, 13])
    K = rng.choice([2, 3, 4]) if q < 30 else rng.choice([2, 3])
    n = 3 ** K * q
    top = rng.choice([(4, 2, 2)] * 5 + [(6, 2)] * 3 + [(5, 3), (6, 1, 1), (3, 3, 2), (4, 4), (4, 3, 1), (7, 1), (5, 2, 1), (8,)])
    T = sorted(t_pairs.gen_tree(8, 1, K, rng, pstop=0.3, top=top, toplev=rng.randint(1, K - 1)))
    r = rng.random()
    if r < 0.45:
        vals = sorted(set(T)); pool = [rng.randrange(q) for _ in range(rng.choice([2, 2, 3, 3, 4]))]
        mp = {v: [rng.choice(pool), rng.choice(pool)] for v in vals}
        rq = [rng.choice(mp[t]) for t in T]
    elif r < 0.8:
        pool = [rng.randrange(q) for _ in range(rng.choice([2, 3, 3]))]
        rq = [rng.choice(pool) for _ in T]
    else:
        rq = [rng.randrange(q) for _ in T]
    Y = [t_pairs.crt(t, 3 ** K, a, q) for t, a in zip(T, rq)]
    ds = L.divisors(n); ty = L.bad_table(Y, n, ds)
    jY, cY = L.split(Y, n); sp = tuple(len(c) for c in cY)
    jv = 99 if jY is None else jY
    w = np.zeros(256, dtype=bool); wlev = set(); bad = np.zeros(256, dtype=bool)
    for d in ds:
        bad |= ty[d]
        v = L.v3(d)
        if v >= jv:
            x = ty[d] & ~ty[d // 3 ** v] & (sy == 0)
            if x.any(): wlev.add(v)
            w |= x
    nW = int(w.sum())
    assert nW <= WB[sp], ('W8', n, Y, sp, nW)
    if sp == (4, 2, 2): assert wlev <= {jY}, ('W8 level', n, Y, wlev)
    OY = np.flatnonzero(bad & (sy != 0))
    assert len(OY) <= 8
    for k in OY:
        lv = t_pairs.levels_of(ty, k)
        assert len(lv) == 1 and min(lv) >= jv, ('level', n, Y, lv)
    levO = set()
    for k in OY: levO |= t_pairs.levels_of(ty, k)
    assert wlev <= levO or sp == (6, 1, 1), ('Remark W', n, Y, sp, wlev, levO)
    cnt += 1
    s = stat.setdefault(sp, [0, 0, 0, None]); s[0] += 1; s[1] += nW > 0
    if nW > s[2]: s[2], s[3] = nW, (n, Y)
print('seed %d: %d multisets of eight elements counted exactly, no assertion failed' % (seed, cnt))
print('3-split of Y | multisets | with W(Y) not empty | largest |W(Y)| met | the bound | a multiset with the largest')
for sp in sorted(stat):
    s = stat[sp]
    print('%s | %d | %d | %d | %d | %s' % (sp, s[0], s[1], s[2], WB[sp], s[3]))
print('%d s' % (time.time() - t0))
