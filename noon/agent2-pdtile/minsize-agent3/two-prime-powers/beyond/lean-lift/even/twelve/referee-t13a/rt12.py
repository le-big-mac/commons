# Referee's direct test of Lemma C (twelve elements, divisors prime to 3) and Lemma A7 (seven elements, powers of 5).
# usage: rt12.py KIND SEED SECONDS
import sys, time, random, itertools, collections
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t13a')
from rlib import *
KIND, SEED, SECONDS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
random.seed(SEED); T0 = time.time()
fails = collections.Counter(); failex = {}; stat = collections.Counter(); mx = collections.defaultdict(int)
where = collections.defaultdict(collections.Counter)

def fail(name, B, n, extra=None):
    fails[name] += 1
    if name not in failex:
        failex[name] = (list(B), n, extra); print('FAIL', name, list(B), n, extra, flush=True)

def check12(D, n):
    stat['twelve'] += 1
    es = [e for e in divisors(n) if e % 3]
    bad = bad_sets(D, n, es)
    FULL = 1 << 12
    F0 = bad[1]
    N = union(bad.values(), FULL)
    ld = live_divisors(D, n)
    Nq = collections.defaultdict(lambda: np.zeros(FULL, dtype=bool))
    for e, q in ld: Nq[q] = Nq[q] | bad[e]
    if not np.array_equal(N, union([F0] + list(Nq.values()), FULL)): fail('N != F0 u N_q', D, n)
    Np = N & ~F0
    if np.any(Np & ~(Nq[5] | Nq[7])): fail('C: N-prime not inside N5 u N7', D, n)
    for q in list(Nq):
        if q >= 11 and Nq[q].any(): fail('C: N_%d nonempty' % q, D, n)
    if any(q == 11 for e, q in ld): stat['a live level of 11'] += 1
    n7 = int(Nq[7].sum()); n5 = int((Nq[5] & ~F0).sum())
    mx['N7'] = max(mx['N7'], n7); mx['N5 minus F0'] = max(mx['N5 minus F0'], n5); mx['N-prime'] = max(mx['N-prime'], int(Np.sum()))
    if n7 > 6: fail('C: |N7| > 6', D, n, n7)
    if n5 > 8: fail('C: |N5 minus F0| > 8', D, n, n5)
    if n7:
        stat['N7 = %d' % n7] += 1
        for l in range(1, vp(n, 7) + 1):
            for s, R, subs in full_groups(D, 7, l): where['N7 = %d' % n7][(s, R)] += 1
    if n5:
        stat['N5 minus F0 = %d' % n5] += 1
        for i in range(1, vp(n, 5) + 1):
            fg = full_groups(D, 5, i)
            if fg: where['N5 minus F0 = %d' % n5][tuple(sorted((s, R) for s, R, subs in fg))] += 1
    if n7 and n5 and (Nq[7] & ~F0).any(): stat['both N7 minus F0 and N5 minus F0 nonempty'] += 1
    if (Nq[7] & ~F0).any(): stat['N7 minus F0 nonempty'] += 1; mx['N7 minus F0'] = max(mx['N7 minus F0'], int((Nq[7] & ~F0).sum()))

def check7(A, n):
    stat['seven'] += 1
    a = vp(n, 5)
    bad = bad_sets(A, n, [5 ** k for k in range(0, a + 1)])
    FULL = 1 << 7
    U = union(bad.values(), FULL); c = int(U.sum())
    S = signs(7)
    lev = None
    for k in range(1, a + 1):
        subs = structure0(A, 5, k, (3, 1, 1, 1, 1))
        if subs: lev = (k, subs)
    stat['seven: %d signings' % c] += 1
    if c > 6: fail('A7: more than 6', A, n, c)
    if lev:
        k, subs = lev
        so = S[:, subs[0]].sum(axis=1); ev = np.abs(so) == 1
        for s in subs[1:]: ev &= (S[:, s[0]] == so)
        if not (c == 6 and np.array_equal(U, ev) and np.array_equal(U, bad[5 ** k])): fail('A7: six with (3,1,1,1,1)', A, n, c)
    else:
        if c > 4: fail('A7: otherwise more than 4', A, n, c)

def rand_tree(m, p, a, heavy):
    res = [0] * m; groups = [list(range(m))]
    for lev in range(a):
        ng = []
        for g in groups:
            if len(g) == 1 or random.random() < (0.3 if lev < a - 1 else 0.03):
                r = random.randrange(p)
                for t in g: res[t] += r * p ** lev
                ng.append(g); continue
            digs = random.sample(range(p), p); parts = {}
            if heavy:
                k = min(random.choice([1, 2, 3, 4, 5, 6, 8]), len(g) - 1); gg = g[:]; random.shuffle(gg)
                parts[digs[0]] = gg[k:]
                for x, t in enumerate(gg[:k]):
                    parts.setdefault(digs[1 + x % (p - 1)] if random.random() < .8 else random.choice(digs), []).append(t)
            else:
                for t in g: parts.setdefault(random.choice(digs), []).append(t)
            for dg, part in parts.items():
                for t in part: res[t] += dg * p ** lev
                ng.append(part)
        groups = ng
    return res

def partitions(m, k, mxp=None):
    """partitions of m into at most k parts"""
    if mxp is None: mxp = m
    if m == 0: yield (); return
    if k == 0: return
    for first in range(min(m, mxp), 0, -1):
        for rest in partitions(m - first, k - 1, first): yield (first,) + rest

def shapes25(m):
    """every tree shape of m elements on Z_25 (classes modulo 5, then modulo 25), one multiset each"""
    for top in partitions(m, 5):
        subs = [list(partitions(r, 5)) for r in top]
        for combo in itertools.product(*subs):
            B = []
            for c, sp in enumerate(combo):
                for x, r in enumerate(sp): B += [c + 5 * x] * r
            yield B

def gen(kind):
    if kind == 'seven-exh':       # all multisets of seven elements containing 0 on Z_5 and Z_25
        for n in (5, 25):
            for rest in itertools.combinations_with_replacement(range(n), 6):
                yield 7, [0] + list(rest), n
    elif kind == 'seven-rand':
        for B in shapes25(7): yield 7, B, 25
        while True:
            n = random.choice([125, 625, 125, 375, 875, 3125])
            a = vp(n, 5); r5 = rand_tree(7, 5, a, random.random() < .7)
            o = n // 5 ** a
            yield 7, [crt([r5[t], random.randrange(o)], [5 ** a, o]) for t in range(7)], n
    elif kind == 'twelve-exh':    # all multisets of twelve elements containing 0 on Z_5, Z_7, Z_11; all shapes on Z_25
        for n in (5, 7):
            for rest in itertools.combinations_with_replacement(range(n), 11): yield 12, [0] + list(rest), n
        for B in shapes25(12): yield 12, B, 25
        for rest in itertools.combinations_with_replacement(range(11), 11): yield 12, [0] + list(rest), 11
    elif kind == 'twelve-7':      # a structure at 7 with single elements; the residues modulo 5 (25) biased
        structs = [(6, 1, 1, 1, 1, 1, 1), (4, 3, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1), (1,) * 7, (5, 1, 1, 1, 1, 1, 1), (3, 3, 1, 1, 1, 1, 1),
                   (3, 1, 1, 1, 1, 1, 1), (5, 2, 1, 1, 1, 1, 1), (3, 3, 2, 1, 1, 1, 1), (4, 2, 2, 1, 1, 1, 1), (2, 2, 2, 2, 2, 1, 1), (3, 2, 2, 2, 1, 1, 1)]
        while True:
            n = random.choice([35, 35, 175, 245, 245, 1225, 385, 455, 875])
            f = factor(n); a7 = f[7]
            s = random.choice(structs[:4] if random.random() < .7 else structs)
            R = 12 - sum(s)
            lv = random.randint(1, a7) if R == 0 else (2 if a7 >= 2 else 1)
            base = random.randrange(7 ** (lv - 1)); dg = random.sample(range(7), 7)
            r7 = []
            for x, r in enumerate(s): r7 += [base + dg[x] * 7 ** (lv - 1)] * r
            if R:
                if lv >= 2:
                    b2 = (base + random.randint(1, 6) * 7 ** (lv - 2)) % 7 ** (lv - 1)
                    o = random.randrange(7)
                    r7 += [b2 + (o if random.random() < .8 else random.randrange(7)) * 7 ** (lv - 1) for _ in range(R)]
                else:
                    r7 += [random.randrange(7) for _ in range(R)]
            r7 = [r + (random.randrange(7 ** (a7 - lv)) * 7 ** lv if a7 > lv else 0) for r in r7]
            cols = {7: r7}
            for p, a in f.items():
                if p == 7: continue
                if p == 5:
                    mode = random.random()
                    c = rand_tree(12, 5, a, True) if mode < .5 else [random.randrange(5 ** a) for _ in range(12)]
                    if mode < .8:       # single elements of 7 congruent modulo 5^a
                        pos = 0; sing = []
                        for x, r in enumerate(s):
                            if r == 1: sing.append(pos)
                            pos += r
                        for t in sing: c[t] = c[sing[0]]
                        if mode < .5 and random.random() < .7 and s[0] >= 4:
                            # the first class with the single one: (3,1,1,1,1) at 5 (level a)
                            A = list(range(s[0])) + [sing[0]]; random.shuffle(A)
                            b5 = random.randrange(5 ** (a - 1)); d5 = random.sample(range(5), 5)
                            for x, t in enumerate(A): c[t] = b5 + d5[max(0, x - (len(A) - 5))] * 5 ** (a - 1)
                            for t in sing: c[t] = c[sing[0]]
                    cols[p] = c
                else:
                    cols[p] = rand_tree(12, p, a, random.random() < .5)
            mods = [p ** a for p, a in f.items()]
            yield 12, [crt([cols[p][t] for p in f], mods) for t in range(12)], n
    elif kind == 'twelve-rand':
        moduli = [25, 35, 55, 77, 125, 175, 245, 385, 275, 539, 605, 847, 1225, 105, 315, 1155, 625, 65, 91, 143, 1001, 5005, 4235]
        while True:
            n = random.choice(moduli); f = factor(n)
            cols = {p: (rand_tree(12, p, a, random.random() < .6) if random.random() < .85 else [random.randrange(p ** a) for _ in range(12)]) for p, a in f.items()}
            mods = [p ** a for p, a in f.items()]
            yield 12, [crt([cols[p][t] for p in f], mods) for t in range(12)], n
    elif kind == 'twelve-5':      # the structures of 5 of Lemma C and their neighbours, on Z_25, Z_125, Z_175, Z_275
        tops = [((4, 2, 2, 2, 2),), ((2, 2, 2, 2, 2), 'pair'), ((1, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), 'pair'),
                ((3, 3, 2, 2, 2),), ((6, 2, 2, 1, 1),), ((3, 3, 3, 2, 1),), ((1, 1, 1, 1, 1), (2, 2, 1, 1, 1)), ((2, 2, 2, 2, 2), 'two'), ((4, 4, 2, 1, 1),)]
        while True:
            n = random.choice([25, 125, 125, 175, 275, 625, 875])
            f = factor(n); a = f[5]
            top = random.choice(tops[:4] if random.random() < .6 else tops)
            lv = 1 if all(isinstance(g, tuple) for g in top) and len(top) == 1 else random.randint(2, a) if a >= 2 else None
            if lv is None: continue
            if len(top) == 1: lv = random.randint(1, a)
            bases = random.sample(range(5), 5)
            pre = random.randrange(5 ** (lv - 2)) if lv >= 2 else 0
            r5 = []
            for gi, g in enumerate(top):
                gb = pre + bases[gi] * 5 ** (lv - 2) if lv >= 2 else 0
                dg = random.sample(range(5), 5)
                if g == 'pair': r5 += [gb + dg[0] * 5 ** (lv - 1)] * 2
                elif g == 'two': r5 += [gb + dg[0] * 5 ** (lv - 1), gb + dg[1] * 5 ** (lv - 1)]
                else:
                    for x, r in enumerate(g): r5 += [gb + dg[x] * 5 ** (lv - 1)] * r
            if len(r5) != 12: continue
            r5 = [r + (random.randrange(5 ** (a - lv)) * 5 ** lv if a > lv and random.random() < .7 else 0) for r in r5]
            cols = {5: r5}
            for p, aa in f.items():
                if p != 5: cols[p] = rand_tree(12, p, aa, random.random() < .5)
            mods = [p ** aa for p, aa in f.items()]
            yield 12, [crt([cols[p][t] for p in f], mods) for t in range(12)], n

bymod = collections.Counter()
for m, B, n in gen(KIND):
    if time.time() - T0 > SECONDS: stat['stopped by the clock'] = 1; break
    (check12 if m == 12 else check7)(B, n); bymod[(m, n)] += 1
print('kind', KIND, 'seed', SEED, 'seconds', round(time.time() - T0, 1))
print('by (size, modulus):', dict(sorted(bymod.items())))
print('stat:', dict(sorted(stat.items())))
print('largest:', dict(sorted(mx.items())))
for k in sorted(where): print('structures where', k, ':', dict(where[k].most_common(12)))
print('FAILURES:', dict(fails))
for k, v in failex.items(): print('first failure of', k, ':', v)
