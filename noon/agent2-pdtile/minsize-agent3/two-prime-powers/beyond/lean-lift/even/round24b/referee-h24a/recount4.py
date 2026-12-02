# Second look, referee h24a: counts against the clauses added after the reports, with the Gram counter (gramcount.py,
# checked set by set against the cyclotomic counter in recount3.py) under the assertions of reflib2.py.
# usage: recount4.py PART SEED SECONDS
import sys, time, random
import numpy as np
import refcount as rc, gramcount
rc.bad_at = gramcount.bad_at_gram
from reflib2 import analyse, Refuted
from refstruct import tool1, all_structures, case_of
part, seed, budget = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

def crt(res, mods):
    x, m = 0, 1
    for rr, qq in zip(res, mods):
        t = ((rr - x) * pow(m, -1, qq)) % qq
        x += m * t; m *= qq
    return x

if part == 'e':
    # moduli prime to 77 (Statement 6 (e), last clause; N24's Proposition B24): A(B) empty; not heavy => at most 15384
    tops = [((6, 4, 4, 4, 4), (2,)), ((6, 6, 4, 4, 2), (2,)), ((8, 4, 4, 4, 2), (2,)), ((10, 4, 4, 2, 2), (2,)), ((6, 4, 4, 4, 2), (4,)),
            ((4, 4, 4, 4, 4), (2, 2)), ((12, 4, 2, 2, 2), (2,)), ((14, 2, 2, 2, 2), (2,)), ((4, 4, 4, 2, 2), (8,)),
            ((13, 3, 1, 1, 1), (1, 1, 1, 1, 1)), ((15, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((13, 1, 1, 1, 1), (3, 1, 1, 1, 1))]
    cnt = 0; cases = {}; best = {}; bymod = {}
    while time.time() - t0 < budget:
        qs = rng.choice([[13], [17], [19], [13, 17], [13, 19], [17, 19], [13, 17, 19]])
        kind = rng.random()
        if kind < 0.5:
            p5 = 25
            H, rest = rng.choice(tops)
            r5 = []
            for dg, s in enumerate(H): r5 += [5 * dg] * s
            for dg, s in enumerate(rest): r5 += [1 + 5 * dg] * s
        elif kind < 0.8:
            p5 = 5                                        # no pure signing: one class of twenty, or fifteen and a few
            sizes = rng.choice([(20, 1, 1, 1, 1), (16, 5, 1, 1, 1), (15, 6, 1, 1, 1), (17, 4, 1, 1, 1), (21, 1, 1, 1), (12, 9, 1, 1, 1)])
            r5 = [c for c, s in enumerate(sizes) for _ in range(s)]
        else:
            p5 = 25
            cl = rng.sample(range(25), rng.randint(2, 9)); r5 = [rng.choice(cl) for _ in range(24)]
        order = list(range(24))
        cols = []
        for q in qs:
            mode = rng.randrange(5)
            if mode == 0: col = [0] * 24
            elif mode == 1: col = [rng.randrange(2) for _ in range(24)]
            elif mode == 2:                                # one full group at q: the first 25 - q elements in one class, the others single
                col = [0] * (25 - q) + list(range(1, q))
            elif mode == 3:                                # the same with the big class chosen at random
                col = [0] * (25 - q) + list(range(1, q)); rng.shuffle(col)
            else: col = [rng.randrange(q) for _ in range(24)]
            cols.append(col)
        n = p5
        for q in qs: n *= q
        B = [crt([r5[e]] + [c[e] for c in cols], [p5] + qs) for e in range(24)]
        info = analyse(B, n)
        cnt += 1
        cases[info['case']] = cases.get(info['case'], 0) + 1
        bymod[n] = bymod.get(n, 0) + 1
        assert info['A'] == 0, ('A(B) not empty on a modulus prime to 77', n, B)
        if info['case'] != 'heavy':
            assert info['N'] <= 15384, ('above 15384 on a modulus prime to 77', n, B)
            if info['case'] == 'no5':
                assert info['N'] <= 330 + 26 + 8, ('case (a) above 364 on a modulus prime to 77', n, B)
            best[info['case']] = max(best.get(info['case'], 0), info['N'])
    print('part e: %d multisets on moduli prime to 77 %s; A(B) empty on each; not heavy: at most 15384 on each (no pure signing: at most 364); by case %s; largest by case %s' % (cnt, dict(sorted(bymod.items())), cases, best))
if part == 'f':
    # Statement 4c (c): every structure of cases C and C5 at level 3 with no live level below, (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11
    structs, _ = all_structures()
    pool = [s for s in structs if case_of(*s) in ('C', 'C5')]
    cnt = 0; vals = {}
    for (full, outside, g) in pool:
        if time.time() - t0 > budget: break
        groups = [list(G) for G in full]
        while True:
            parts = [[] for _ in range(g)]
            idx = list(range(len(outside))); rng.shuffle(idx)
            for k, j in enumerate(idx):
                parts[k if k < g else rng.randrange(g)].append(outside[j])
            if all(1 <= len(p) <= 4 for p in parts): break
        groups += parts
        r5 = []
        for gi, sizes in enumerate(groups):
            pre = gi // 4 + 5 * (gi % 4)
            for dg, s in zip(rng.sample(range(5), len(sizes)), sizes):
                r5 += [pre + 25 * dg] * s
        r7 = [c for c, s in enumerate([4, 4, 4, 4, 4, 2, 2]) for _ in range(s)]; rng.shuffle(r7)
        r11 = [c for c, s in enumerate([4] + [2] * 10) for _ in range(s)]; rng.shuffle(r11)
        B = [crt([a, b, c], [125, 7, 11]) for a, b, c in zip(r5, r7, r11)]
        info = analyse(B, 9625)
        P = tool1(full, outside)
        assert info['case'] == case_of(full, outside, g) and info['st'] == (full, outside, g) and info['i'] == 3
        assert info['A'] == 2056 and info['N'] == P + 2056, (full, outside, g, info['N'], P)
        assert info['N'] <= (3736 if info['case'] == 'C' else 4072)
        vals[info['case']] = max(vals.get(info['case'], 0), info['N'])
        cnt += 1
    print('part f: %d of the %d structures of cases C and C5 built at level 3 of Z_9625 without a live level below, the two lists at 7 and 11: |N\'| = Tool 1 + 2056 on each; largest by case %s' % (cnt, len(pool), vals))
if part == 'g':
    # Statement 3 (e'): (2,2,2,2,2) with a class of fourteen; the class of fourteen parts at the higher levels; T+ at most 1024
    cnt = 0; best = 0; bestall = 0; hit = 0
    while time.time() - t0 < budget:
        n = rng.choice([875, 4375, 125, 625, 9625])
        a5 = 3 if n in (875, 125, 9625) else 4
        r5 = [5 * d for d in range(5) for _ in range(2)]
        if rng.random() < 0.3:                      # the classes of H part higher up or not
            r5 = [x + 25 * rng.randrange(5) * (e % 2) for e, x in enumerate(r5)]
        shape = rng.choice([(4, 4, 2, 2, 2), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (2, 2, 2, 2, 2, 4), (3, 3, 3, 3, 2), (5, 5, 2, 1, 1), (14,), (10, 4), (4, 2, 2, 2, 2, 2), (6, 4, 2, 1, 1), (8, 2, 2, 1, 1), (4, 4, 4, 1, 1)])
        K = []
        for d, s in enumerate(shape):
            for e in range(s):
                x = 1 + 25 * (d % 5) + (125 * rng.randrange(5) if (a5 == 4 and rng.random() < 0.5) else 0)
                if d >= 5: x = 1 + 25 * rng.randrange(5)
                K.append(x)
        r5 += K
        cols = []; mods = []
        m = n // 5 ** a5
        if m % 7 == 0:
            mode = rng.randrange(4)
            if mode == 0: col = [0] * 24
            elif mode == 1: col = [0] * 10 + [e % 7 for e in range(14)]
            elif mode == 2: col = [rng.randrange(7) for _ in range(24)]
            else: col = [rng.randrange(2) for _ in range(10)] + [e // 2 for e in range(14)]
            cols.append(col); mods.append(7)
        if m % 11 == 0:
            cols.append([0] * 24 if rng.random() < 0.5 else [rng.randrange(11) for _ in range(24)]); mods.append(11)
        B = [crt([r5[e]] + [c[e] for c in cols], [5 ** a5] + mods) for e in range(24)]
        info = analyse(B, n)
        cnt += 1
        if info['case'] == 'E+' and info['st'] == (((2, 2, 2, 2, 2),), (14,), 1):
            hit += 1
            assert info['Tplus'] <= 1024, ('Statement 3 (e\'): T+ above 1024', n, B, info['Tplus'])
            best = max(best, info['Tplus']); bestall = max(bestall, info['Thigh'])
    print('part g: %d multisets, %d of them with (2^5) and a class of fourteen at the lowest level with a pure signing; T+ at most 1024 on each; largest T+ met %d; largest number at all higher exponents %d' % (cnt, hit, best, bestall))
if part == 'h':
    # Statement 4: (4,4,2,2,2)+(2,2,2,2,2) with the two lists at 7 and 11 dealt at random: 3688 each
    cnt = 0
    while time.time() - t0 < budget:
        r5 = [c for dg, s in enumerate([4, 4, 2, 2, 2]) for c in [5 * dg] * s] + [1 + 5 * dg for dg in range(5) for _ in range(2)]
        r7 = [c for c, s in enumerate([4, 4, 4, 4, 4, 2, 2]) for _ in range(s)]; rng.shuffle(r7)
        r11 = [c for c, s in enumerate([4] + [2] * 10) for _ in range(s)]; rng.shuffle(r11)
        B = [crt([a, b, c], [25, 7, 11]) for a, b, c in zip(r5, r7, r11)]
        info = analyse(B, 1925)
        assert info['case'] == 'V' and info['N'] == 3688 and info['A'] == 2056, (info['N'], B)
        cnt += 1
    print('part h: %d multisets with (4,4,2,2,2)+(2,2,2,2,2) at the second level of 5 and the two lists at 7 and 11 on Z_1925: |N\'| = 3688 on each' % cnt)
