# p4n.py -- the counts copy of the second look of referee z20b.  Propositions 4+, 5++ and N of Z20 against exact counts
# from the definitions (y20.study), on multisets of twenty elements under (H), all eight first splits of three even classes.
# modes: pat (the pattern of Proposition 4 laid in every way that the sizes allow; Z_75 and Z_525),
#        n5  (random residues modulo 25, 125 under (H) with i = 1 or 2; no prime from 7 on, so Proposition N says N'(C) is empty),
#        rnd (random and laid residues modulo 7, 11, 13; Proposition 5++ where no level of 7 is live; Proposition N; 4+).
# A failed clause is printed as a line "FAIL ..." and counted; the run goes on.
# usage: p4n.py MODE SECONDS SEED
import sys, time, random, itertools
from collections import Counter
from y20 import study, crt, vp

mode = sys.argv[1]; secs = float(sys.argv[2]); seed = int(sys.argv[3])
rng = random.Random(seed)
SPLITS = [(16,2,2), (14,4,2), (12,6,2), (12,4,4), (10,8,2), (10,6,4), (8,8,4), (8,6,6)]
ROW48 = {(14,4,2), (12,4,4), (10,6,4), (8,8,4)}
t0 = time.time(); total = 0; fails = 0
maxY5 = Counter(); maxYE = Counter(); maxNp = Counter(); cnt = Counter(); stats = Counter(); best = {}

def check(n, C, tag):
    global total, fails
    r = study(n, C)
    sp = r['split']; total += 1; cnt[sp] += 1
    lines = []
    if r['Np_not_kindE'] != 0: lines.append(f"Proposition N: {r['Np_not_kindE']} signings of N'(C) are bad at no e > 1 prime to 15")
    if r['Np'] > 128: lines.append(f"Proposition N: |N'(C)| = {r['Np']} > 128")
    maxNp[sp] = max(maxNp[sp], r['Np'])
    if r['Np'] > 0: stats["N' not empty"] += 1
    if r['Y'] is not None and sp in SPLITS:
        y5 = len(r['Y5']); ye = len(r['YE'])
        if y5 > maxY5[sp]: maxY5[sp] = y5; best[sp] = (n, C)
        maxYE[sp] = max(maxYE[sp], ye)
        if y5 > (48 if sp in ROW48 else 72): lines.append(f"Proposition 4+ / 4: |Y_5| = {y5} for {sp}")
        if not r['live7']:
            stats['no live level of 7'] += 1
            if r['live11'] or r['live13']: stats['no live level of 7, a live level of 11 or 13'] += 1
            if ye: lines.append(f"Proposition 5++: no level of 7 is live and |Y_E| = {ye}")
            if r['Z'] > 31848: lines.append(f"Proposition 5++: |Z| = {r['Z']}")
        else:
            stats['a live level of 7'] += 1
            if ye: stats['a live level of 7 and Y_E not empty'] += 1
        if y5: stats['Y_5 not empty'] += 1
    if lines:
        fails += 1; print("FAIL", tag, n, C, "|", " || ".join(lines), flush=True)
    return r

def pattern(split, k3, rooms_fill, fstyle, with7):
    """the pattern of Proposition 4: K_3 = the class number k3 of the split (at least eight elements)"""
    sizes = list(split); others = [t for t in range(3) if t != k3]
    cls = []      # per element: (class modulo 3, residue modulo 25)
    a, a2, f, f2 = rng.sample(range(5), 4)
    t0_, t1_ = rng.randrange(5), rng.randrange(5)
    for base, tp in ((a, t0_), (a2, t1_)):
        for t in range(5):
            if t == tp:
                cls.append((others[0], base + 5 * t)); cls.append((others[1], base + 5 * t))
            else:
                cls.append((k3, base + 5 * t))
    # F and F': rooms_fill = (f3, f1, f2) elements of F in K_3, K_1, K_2; F' takes the rest of the room
    room = [sizes[k3] - 8, sizes[others[0]] - 2, sizes[others[1]] - 2]
    order = [k3, others[0], others[1]]
    for base, counts in ((f, rooms_fill), (f2, [room[x] - rooms_fill[x] for x in range(3)])):
        if fstyle == 'equal': ts = [rng.randrange(5)] * 4
        elif fstyle == 'pairs':
            x, y = rng.sample(range(5), 2); ts = [x, x, y, y]; rng.shuffle(ts)
        else: ts = [rng.randrange(5) for _ in range(4)]
        k = 0
        for x in range(3):
            for _ in range(counts[x]):
                cls.append((order[x], base + 5 * ts[k])); k += 1
        assert k == 4
    assert len(cls) == 20
    if with7:
        n = 525; mods = [3, 25, 7]
        return n, [crt(n, mods, [c3, r25, rng.randrange(7)]) for c3, r25 in cls]
    n = 75; mods = [3, 25]
    return n, [crt(n, mods, [c3, r25]) for c3, r25 in cls]

if mode == 'pat':
    jobs = []
    for sp in SPLITS:
        for k3 in sorted(set(t for t in range(3) if sp[t] >= 8), key=lambda t: t):
            others = [t for t in range(3) if t != k3]
            room = [sp[k3] - 8, sp[others[0]] - 2, sp[others[1]] - 2]
            for fill in itertools.product(range(5), repeat=3):
                if sum(fill) == 4 and all(fill[x] <= room[x] for x in range(3)) and sum(room[x] - fill[x] for x in range(3)) == 4:
                    for fs in ('equal', 'pairs', 'random'):
                        jobs.append((sp, k3, fill, fs))
    print(f"jobs (split, K_3, the shares of F in K_3, K_1, K_2, the style of F and F'): {len(jobs)}", flush=True)
    done = 0
    for with7 in (False, True):
        for sp, k3, fill, fs in jobs:
            if time.time() - t0 > secs: break
            n, C = pattern(sp, k3, fill, fs, with7)
            r = check(n, C, f"pat {sp} K3={k3} F={fill} {fs} {'with 7' if with7 else ''}")
            assert r['split'] == sp or sorted(r['split'], reverse=True) == list(sp), (r['split'], sp)
            done += 1
            if not with7 and r['Np'] != 0:
                fails += 1; print("FAIL N' not empty on Z_75 under (H):", n, C, r['Np'], flush=True)
        stats[f"jobs done {'with 7' if with7 else 'on Z_75'}"] = done; done = 0
elif mode == 'n5':
    while time.time() - t0 < secs:
        sp = rng.choice(SPLITS)
        r3 = [t for t in range(3) for _ in range(sp[t])]
        lab = [0]*6 + [1]*6 + [2]*4 + [3]*4; rng.shuffle(lab)
        rs = rng.sample(range(5), 4)
        i = rng.choice([1, 1, 2])
        def digits(style, size):
            if style == 'equal': return [rng.randrange(5)] * size
            if style == 'spread':
                p = rng.sample(range(5), 5); return [p[k % 5] for k in range(size)]
            if style == 'pairs':
                p = rng.sample(range(5), 3); return [p[k // 2] for k in range(size)]
            return [rng.randrange(5) for _ in range(size)]
        r = [None] * 20
        if i == 1:
            n = 3 * 125; mods = [3, 125]
            for c in range(4):
                pos = [k for k in range(20) if lab[k] == c]
                d1 = digits(rng.choice(['equal', 'spread', 'pairs', 'random']), len(pos)); rng.shuffle(d1)
                d2 = digits(rng.choice(['equal', 'equal', 'spread', 'random']), len(pos)); rng.shuffle(d2)
                for k, p in enumerate(pos): r[p] = rs[c] + 5 * d1[k] + 25 * d2[k]
        else:
            n = 3 * 125; mods = [3, 125]; g = rng.randrange(5)
            for c in range(4):
                pos = [k for k in range(20) if lab[k] == c]
                d2 = digits(rng.choice(['equal', 'spread', 'pairs', 'random']), len(pos)); rng.shuffle(d2)
                for k, p in enumerate(pos): r[p] = g + 5 * rs[c] + 25 * d2[k]
        C = [crt(n, mods, [r3[k], r[k]]) for k in range(20)]
        rr = check(n, C, f"n5 i={i}")
        stats[f'i = {i}'] += 1
        if rr['Np'] != 0:
            fails += 1; print("FAIL N' not empty on Z_375 under (H):", n, C, rr['Np'], flush=True)
        if rr['live5']: stats['a live level of 5: ' + str(rr['live5'])] += 1
else:
    MODS = [(165, [3, 5, 11]), (195, [3, 5, 13]), (2145, [3, 5, 11, 13]), (1155, [3, 5, 7, 11]), (1365, [3, 5, 7, 13]), (105, [3, 5, 7]), (735, [3, 5, 49])]
    while time.time() - t0 < secs:
        sp = rng.choice(SPLITS)
        n, mods = rng.choice(MODS)
        r3 = [t for t in range(3) for _ in range(sp[t])]
        lab = [0]*6 + [1]*6 + [2]*4 + [3]*4; rng.shuffle(lab)
        rs = rng.sample(range(5), 4)
        res = [r3, [rs[x] for x in lab]]
        # a pair of classes whose union is laid for the kinds at 7, 11, 13
        s, t = rng.sample(range(3), 2)
        Upos = [k for k in range(20) if r3[k] in (s, t)]; rest = [k for k in range(20) if r3[k] not in (s, t)]
        for q in mods[2:]:
            st = rng.choice(['random', 'pairs', 'miss', 'laid', 'laid', 'six'])
            if q in (7, 49) and rng.random() < 0.5: st = 'miss'
            p = q if q != 49 else 7
            if st == 'random': v = [rng.randrange(q) for _ in range(20)]
            elif st == 'pairs':
                v = [rng.randrange(q) for _ in range(10)] * 2; rng.shuffle(v)
            elif st == 'miss':
                allowed = rng.sample(range(p), rng.randint(1, p - 1)); v = [rng.choice(allowed) for _ in range(20)]
            elif st == 'laid':
                # the union: p different residues, the others in one class or spread evenly; the third class as part of the union's residues
                perm = rng.sample(range(p), p); v = [0] * 20
                rng.shuffle(Upos)
                for k, pos in enumerate(Upos): v[pos] = perm[k % p] if rng.random() < 0.9 else rng.randrange(p)
                for pos in rest: v[pos] = v[rng.choice(Upos)] if rng.random() < 0.7 else rng.randrange(p)
            else:
                # (6,1^(p-1)) or (r, 1, ..., 1) on the union: one class of r, the others single
                perm = rng.sample(range(p), p); v = [0] * 20
                rng.shuffle(Upos); big = len(Upos) - (p - 1)
                for k, pos in enumerate(Upos): v[pos] = perm[0] if k < big else perm[(k - big) % (p - 1) + 1]
                for pos in rest: v[pos] = v[rng.choice(Upos)] if rng.random() < 0.7 else rng.randrange(p)
            if q == 49: v = [x + 7 * rng.randrange(7) for x in v]
            res.append(v)
        C = [crt(n, mods, [rr[k] for rr in res]) for k in range(20)]
        check(n, C, "rnd")
        stats['modulus ' + str(n)] += 1
print(f"mode {mode}, seed {seed}, {secs:.0f} s: {total} multisets of twenty under (H); multisets with a failed clause: {fails}")
print("  by first split:", sorted(cnt.items(), reverse=True))
print("  largest |Y_5| by first split (48 claimed for (14,4,2), (12,4,4), (10,6,4), (8,8,4); 72 for the others):", sorted(maxY5.items(), reverse=True))
print("  largest |Y_E| by first split:", sorted(maxYE.items(), reverse=True))
print("  largest |N'(C)| by first split (128 claimed):", sorted(maxNp.items(), reverse=True))
print("  stats:", sorted(stats.items()))
if mode == 'pat': print("  a multiset with the largest |Y_5| of each row:", sorted(best.items(), reverse=True))
