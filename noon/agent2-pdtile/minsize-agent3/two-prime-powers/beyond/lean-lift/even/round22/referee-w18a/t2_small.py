"""Second look, small checks: (1) the enumeration of Statement 6+ (4); (2) Remark 5+ on built multisets; (3) Remark E4 at ten;
(4) the structure of Remark 5+ and the second referee's multiset with 120 on Z_15."""
import itertools, math, random, time
import rf
# (1) eta in N_5(X u Y) with a given part xi on X: lists (6,2,2,2,2), (4,4,2,2,2); y = vector of Y, x = sizes - y
bc = bn = 0; both = 0; argc = argn = None
for sizes in ((6, 2, 2, 2, 2), (4, 4, 2, 2, 2)):
    for y in itertools.product(*[range(s + 1) for s in sizes]):
        if sum(y) != 6:
            continue
        x = tuple(s - a for s, a in zip(sizes, y))
        for sx in itertools.product(*[range(-a, a + 1, 2) for a in x]):       # the sums of xi on the classes of X
            const = any(all(sx[t] == w * x[t] for t in range(5)) for w in (1, -1))
            cnts = []
            for u in (1, -1):
                p = 1
                for t in range(5):
                    need = 2 * u - sx[t]
                    p *= math.comb(y[t], (y[t] + need) // 2) if (abs(need) <= y[t] and (y[t] + need) % 2 == 0) else 0
                cnts.append(p)
            if cnts[0] and cnts[1]:
                both += 1
            m = max(cnts)
            if const and m > bc: bc, argc = m, (sizes, y, sx)
            if not const and m > bn: bn, argn = m, (sizes, y, sx)
print('(1) Statement 6+ (4): largest number of eta for a constant xi:', bc, 'at', argc, '; for a xi that is not constant:', bn, 'at', argn, '; parts xi with eta for both u:', both)
# (2) Remark 5+: C_10 two in each class of 5, D in class a, D' in class b
rnd = random.Random(7); t0 = time.time(); cnt = 0; smax = 0; spmax = 0; spset = set()
while time.time() - t0 < 40:
    m7 = rnd.choice([1, 7])
    n = 3 * 25 * m7
    a, b = rnd.sample(range(5), 2)
    r5 = [t for t in range(5) for _ in (0, 1)] + [a] * 4 + [b] * 4
    dg = [rnd.randrange(5) if rnd.random() < .5 else 0 for _ in range(18)]
    pl = [rnd.randrange(7) for _ in range(rnd.choice([1, 2, 7]))]
    C = [rf.crt([0 if k < 10 else (1 if k < 14 else 2), r5[k] + 5 * dg[k]] + ([rnd.choice(pl)] if m7 > 1 else []), [3, 25] + ([7] if m7 > 1 else [])) for k in range(18)]
    r = rf.analyse(C, n)
    assert r['split'] == (10, 4, 4) and r['s'] <= 2 and r['L1a'] and r['L1b'] and r['L1c'], ('Remark 5+', C, n, r['s'])
    cnt += 1; smax = max(smax, r['s']); spmax = max(spmax, r['Sp']); spset.add(r['Sp'])
print("(2) Remark 5+:", cnt, "multisets on Z_75 and Z_525, s_C <= 2 asserted; largest s_C met", smax, "; largest |S'| met", spmax, '; values of |S\'|', sorted(spset))
# (3) Remark E4 at ten: ten elements (2,2,2,2,2) at level 2 inside one class of 5, a pair in another class
U = [0 + 5 * d for d in (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)] + [1, 1]
print('(3) twelve elements, ten of them in one class modulo 5 as (2,2,2,2,2) at level 2, two in another class, on Z_25: 5-free and n(U):', rf.five_free(U, 25))
# (4) named multisets on Z_15
for name, C in (("the second referee's multiset with 120", [3, 3, 5, 5, 5, 5, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 12, 12]),
                ("Remark 5+ on Z_15 (a = 0, b = 1)", [rf.crt([0, t], [3, 5]) for t in range(5) for _ in (0, 1)] + [rf.crt([1, 0], [3, 5])] * 4 + [rf.crt([2, 1], [3, 5])] * 4)):
    r = rf.analyse(C, 15)
    print('(4)', name, C, '| first split', r['split'], "| |S'| =", r['Sp'], '; s_C =', r['s'], '; |Z(C)| =', r['Z'], '; |E| =', r['E'])
