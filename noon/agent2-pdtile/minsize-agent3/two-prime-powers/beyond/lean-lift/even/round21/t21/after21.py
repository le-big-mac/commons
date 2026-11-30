"""Role T21, after the referees' reports.  Exact counts (lib21) for the statements added after the reports:
(1) the referees' named multisets: the second's for 247556 (fourth case) and for the families (c), (d) of 248460,
    the third's with 245720 outside the setting M;
(2) systems of my own for the families (c) (level of 17: ((3,3,1^15); 0)) and (d) (level of 19: ((1^19); 2), the two
    outside elements in one class or in two) against the formulas of Proposition T2;
(3) Proposition 3': systems with (i) to (viii) for several (j, h), reduced modulo 105 * prod(Pi) for all sixteen Pi.
usage: after21.py SEED"""
import sys, random, time, itertools
import lib21, setm21
rng = random.Random(int(sys.argv[1])); t0 = time.time(); M = 21
def system(j, h, s17='5', s19='3', uy=0):
    """residues by prime; s17: '5' or '33'; s19: '3' (class of three, h of it in Y), 'U2' (nineteen single elements
    at level 2 and two outside elements in one class, uy of them in Y), 'two' (the two outside elements in two classes)"""
    perm = list(range(M)); rng.shuffle(perm)
    S3 = perm[0:2]; S5 = perm[2:6]; Y = perm[6:11]; rest = perm[11:]
    Z = Y[:j] + rng.sample(rest, 3 - j)
    T = {11: S3 + S5 + Y, 13: S3 + S5 + Z}; S7 = rng.sample(perm[6:], 6)
    res = {}; mods = []
    for p, S in ((3, S3), (5, S5), (7, S7)):
        digs = rng.sample(range(p), p); res[p] = {t: digs[0] for t in range(M)}
        for d, s in zip(digs[1:], S): res[p][s] = d
        mods.append(p)
    for q in (11, 13):
        digs = rng.sample(range(q), q); res[q] = {t: digs[0] for t in T[q]}; k = 1
        for t in range(M):
            if t not in T[q]: res[q][t] = digs[k]; k += 1
        mods.append(q)
    digs = rng.sample(range(17), 17); order = perm[:]; rng.shuffle(order)
    if s17 == '5': cls = [order[:5]] + [[x] for x in order[5:]]
    else: cls = [order[:3], order[3:6]] + [[x] for x in order[6:]]
    res[17] = {x: digs[i] for i, c in enumerate(cls) for x in c}; mods.append(17)
    if s19 == '3':
        T19 = rng.sample(Y, h) + rng.sample(S3 + S5 + rest, 3 - h)
        digs = rng.sample(range(19), 19); res[19] = {t: digs[0] for t in T19}; k = 1
        for t in range(M):
            if t not in T19: res[19][t] = digs[k]; k += 1
        mods.append(19)
    else:
        U = rng.sample(Y, uy) + rng.sample(S3 + S5 + rest, 2 - uy); c0 = rng.sample(range(19), 2); digs = rng.sample(range(19), 19); k = 0; res[19] = {}
        for t in range(M):
            if t not in U: res[19][t] = c0[0] + 19 * digs[k]; k += 1
        dg = rng.sample(range(19), 2)
        res[19][U[0]] = c0[1] + 19 * dg[0]; res[19][U[1]] = c0[1] + 19 * (dg[0] if s19 == 'U2' else dg[1]); mods.append(361)
    ps = (3, 5, 7, 11, 13, 17, 19); n = 1
    for x in mods: n *= x
    return [lib21.crt([res[p][t] for p in ps], mods) for t in range(M)], n
ok = 0
NAMED = [('the second referee\'s multiset for the fourth case (S_5 and S_7 share one element)', [536792, 2773817, 1598657, 4162745, 4541072, 4612766, 1753637, 2081402, 4255772, 2018762, 1115272, 3609764, 2759717, 4260197, 2543567, 4488642, 2850572, 1686752, 1129832, 1126283, 3328472], 4849845, 247556),
         ('the second referee\'s witness for family (c)', [3612071, 1174636, 3448908, 3731190, 4235694, 4283742, 3864081, 2039676, 1886886, 2859396, 2628396, 1837506, 2977941, 3625686, 1508256, 1057701, 4530081, 2092566, 1716786, 2278071, 3001776], 4849845, 248460),
         ('the second referee\'s witness for family (d)', [3661957, 38897157, 37489751, 47417669, 48444695, 21856133, 78556997, 16587452, 23835572, 22321367, 51975332, 40306292, 66874862, 31031537, 26839472, 62548547, 64907492, 27909362, 62191442, 51360587, 47832572], 92147055, 248460),
         ('the third referee\'s multiset outside the setting M', [1742424, 4680359, 3528208, 3125806, 4423102, 1528210, 3889624, 3508804, 2121649, 3262369, 731089, 3433099, 3166084, 662554, 1161514, 1929604, 650119, 2477509, 2229934, 263674, 726379], 4849845, 245720)]
for nm, B, n, want in NAMED:
    cnt = lib21.count(B, n); pr = setm21.predict(B, n)
    print('%s on Z_%d: exact count %d (the report: %d); in the setting M: %s%s; classes modulo 3, 5, 7: %s %s %s' % (nm, n, cnt, want, pr is not None, ('' if pr is None else ', S_3, S_5, S_7 pairwise disjoint: %s' % pr['disjoint']), lib21.sizes(B, 3), lib21.sizes(B, 5), lib21.sizes(B, 7)), flush=True)
    assert cnt == want; ok += 1
nc = nd = n2 = 0
for j, h in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 2), (3, 3)):
    B, n = system(j, h, s17='33'); cnt = lib21.count(B, n); want = 248460 - j * (j + 1) - 2 * h
    print('family (c), level of 17 ((3,3,1^15); 0), j = %d, h = %d: exact count %d, formula %d' % (j, h, cnt, want), flush=True); assert cnt == want; nc += 1
for j, uy in ((0, 0), (0, 1), (0, 2), (1, 0), (2, 1), (3, 0)):
    B, n = system(j, 0, s19='U2', uy=uy); cnt = lib21.count(B, n); want = 248460 - j * (j + 1) - 2 * uy
    print('family (d), level of 19 ((1^19); 2), two outside elements in one class, %d of them in Y, j = %d, modulus %d: exact count %d, formula %d' % (uy, j, n, cnt, want), flush=True); assert cnt == want; nd += 1
for j, uy in ((0, 0), (1, 1), (2, 0)):
    B, n = system(j, 0, s19='two', uy=uy); cnt = lib21.count(B, n); want = 248456 - j * (j + 1)
    print('two outside elements of 19 in two classes, j = %d: exact count %d, formula %d' % (j, cnt, want), flush=True); assert cnt == want; n2 += 1
ADD = {11: 994, 13: 272, 17: 20, 19: 6}; n3 = 0
for j, h in ((0, 0), (1, 0), (0, 1), (2, 1), (1, 3), (3, 2)):
    B, n = system(j, h)
    for size in range(5):
        for Pi in itertools.combinations((11, 13, 17, 19), size):
            m = 105
            for q in Pi: m *= q
            cnt = lib21.count([b % m for b in B], m)
            want = 247170 + sum(ADD[q] for q in Pi) - j * (j + 1) * (11 in Pi and 13 in Pi) - 2 * h * (11 in Pi and 19 in Pi)
            assert cnt == want, (j, h, Pi, cnt, want); n3 += 1
    print('Proposition 3\': j = %d, h = %d: the sixteen reductions equal the formula' % (j, h), flush=True)
print('seed %s: named multisets %d (counts as in the reports: asserted); family (c): %d systems, family (d): %d, two classes: %d, each equal to its formula (asserted); Proposition 3\': %d exact counts equal to the formula (asserted); seconds %d' % (sys.argv[1], ok, nc, nd, n2, n3, time.time() - t0))
