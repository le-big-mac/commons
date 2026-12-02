"""R20b: Statement 13 (the remark on (Z1)) on four named classes of twenty elements with 3-split (16,2,2), each over all
2^20 signings: the record of twenty elements (the planner's pieces24.py), Z20's Fact 8 (c) on Z_14175 and R16a's B_X and B_Y on Z_15015 (read from those texts; on B_X and B_Y the map
c -> (c|C_16, -c|Q) is known not to be one-to-one).  ASSERTED for each: theta(Y(C)) lies in N'(A_18); theta is at most
two-to-one on Y(C); every value taken twice lies in Exc(A_18); |Y(C)| <= |N'(A_18)| + |Exc(A_18)| <= 544;
Z(C) lies in E(C) u Y(C) u Z_III(C); |Z(C)| <= 22880 + |Y(C)| + 8904 <= 32328.
usage: t_z1.py"""
import numpy as np, time
import cnt24b as c, frame24
t0 = time.time()
NAMED = [("the record of twenty elements (ten pairs on Z_2835, as the planner's pieces24.py has it)", 2835, [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]),
         ('Z20, Fact 8 (c)', 14175, [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]),
         ('R16a, B_X', 15015, [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]),
         ('R16a, B_Y', 15015, [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928])]
for name, n, C20 in NAMED:
    j1 = 1
    while len({x % 3 ** j1 for x in C20}) == 1: j1 += 1
    cls = {}
    for x in C20: cls.setdefault(x % 3 ** j1, []).append(x)
    parts = sorted(cls.values(), key=lambda v: -len(v)); assert [len(p) for p in parts] == [16, 2, 2]
    C = parts[0] + parts[1] + parts[2]; N = 1 << 20; ds = c.divisors(n); q = 3 ** j1
    sets = {}
    for d in ds:
        a = np.zeros(N, dtype=bool); a[c.bad_set(C, d)] = True; sets[d] = a
    F0 = sets[1]
    ZII = np.zeros(N, dtype=bool); ZIII = np.zeros(N, dtype=bool)
    for e in ds:
        if e % 3 == 0: continue
        low = np.zeros(N, dtype=bool)
        for g in ds:
            if e % g == 0: low |= sets[g]
        for d in ds:
            if d % e == 0 and d % 3 == 0 and set(c.factor(d // e)) == {3}:
                if c.v3(d) == j1: ZII |= sets[d] & ~low
                elif c.v3(d) > j1: ZIII |= sets[d] & ~low
                else: assert not (sets[d] & ~low).any()
    Z, _ = frame24.zset(C, n); assert (Z == (ZII | ZIII)).all()
    idx = np.arange(N, dtype=np.int64)
    s16 = 16 - 2 * c.popcount(idx, 16); sQ = 2 - 2 * c.popcount(idx >> 16, 2); sQ2 = 2 - 2 * c.popcount(idx >> 18, 2)
    eq = (s16 == sQ) & (s16 == sQ2)
    E = eq & (s16 != 0); assert int(E.sum()) == 22880
    Y = ZII & ~eq; assert not (ZII & F0).any()
    assert not (Z & ~E & ~Y & ~ZIII).any()                                      # W18's Lemma 1
    yi = np.flatnonzero(Y)
    assert (sQ[yi] == sQ2[yi]).all() and (sQ[yi] != s16[yi]).all()
    theta = (yi & ((1 << 18) - 1)) ^ (3 << 16)
    sd = frame24.side(C[:18], n)
    assert sd['Np'][theta].all()
    u, cnt = np.unique(theta, return_counts=True); assert cnt.max(initial=0) <= 2
    twice = u[cnt == 2]; assert sd['Exc'][twice].all()
    nN = int(sd['Np'].sum()); nX = int(sd['Exc'].sum())
    assert len(yi) <= nN + nX <= 544
    nZ = int(Z.sum()); assert nZ <= 22880 + len(yi) + 8904 <= 32328
    print('%s on Z_%d: |Z(C)| = %d; |E(C)| = 22880; |Y(C)| = %d, theta takes %d values, %d of them twice; |N\'(A_18)| = %d, |Exc(A_18)| = %d; |Z_III(C)| = %d; signings of Y(C) in N\'(C): %d' % (
        name, n, nZ, len(yi), len(u), len(twice), nN, nX, int(ZIII.sum()), int((Y & np.any([sets[d] for d in ds if d % 3], axis=0)).sum())), flush=True)
print('ALL ASSERTIONS HELD on %d classes; %.0f s' % (len(NAMED), time.time() - t0))
