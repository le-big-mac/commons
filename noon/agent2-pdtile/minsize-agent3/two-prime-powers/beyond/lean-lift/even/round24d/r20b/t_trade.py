"""R20b: the trade at 7 in case (alpha), on built multisets: the class C of Z20's Fact 8 (a) (3-split (8,6,6), (6,6,4,4,0) modulo 5,
|Z(C)| = 31850 with its residues modulo 7) with its residues modulo 81 and 25 kept and its residues modulo 7 (or 49) laid in
every list of FORM(l) (the four lists of the shape (A), at level 1 or 2; the shape (B)), and the two pairs, in the fifth class
modulo 5, placed modulo 7^l in every way (on one class, on two classes, a pair split, a pair outside).  B = (C times 3) u P u P'
on Z_(243*25*7) or Z_(243*25*49).  Every clause of frame24.analyse and struct24.check is ASSERTED on every multiset
(Lemma P7, Lemma S7, the table of Lemma T7, the bound 501954), over all 2^24 signings.
usage: t_trade.py K SEED SECONDS [first]      (K = 1: modulus with 7; K = 2: with 49)"""
import sys, time, random
import cnt24b as c, frame24, struct24, after24

K = int(sys.argv[1]); seed = int(sys.argv[2]); limit = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
q7 = 7 ** K; n = 243 * 25 * q7
cl = {}
for i, x in enumerate(CZ): cl.setdefault(x % 3, []).append(i)
parts = sorted(cl.values(), key=lambda v: -len(v)); assert [len(p) for p in parts] == [8, 6, 6]
K8, K6, K6b = parts
miss = [v for v in range(5) if all(x % 5 != v for x in CZ)]; assert len(miss) == 1
NQ = {'(4,4,4,2,2,2,2)': [2, 2, 2, 2, 0, 0, 0], '(4,4,3,3,2,2,2)': [2, 2, 2, 1, 1, 0, 0], '(4,3,3,3,3,2,2)': [2, 2, 1, 1, 1, 1, 0], '(3,3,3,3,3,3,2)': [2, 1, 1, 1, 1, 1, 1]}

def lay(shape, lst, level):
    """residues modulo 7^K of the twenty elements of C with FORM(level); returns (residues, list of the classes modulo 7^level with their sizes)"""
    r = [None] * 20
    if shape == 'A':
        nq = list(NQ[lst]); rng.shuffle(nq)
        if level == 1: cls = list(range(7)); 
        else: g = rng.randrange(7); cls = [g + 7 * t for t in range(7)]
        if level == 1 and K == 2: lift = lambda v: v + 7 * rng.randrange(7)
        else: lift = lambda v: v
        for part, cnt in ((K8, nq), (K6, [2 - x for x in nq]), (K6b, [2 - x for x in nq])):
            slots = [cls[t] for t in range(7) for _ in range(cnt[t])]; rng.shuffle(slots)
            for i, v in zip(part, slots): r[i] = lift(v)
        sz = {cls[t]: 4 - nq[t] for t in range(7)}
    else:                                              # shape (B): level 2, two classes modulo 7
        g1, g2 = rng.sample(range(7), 2); n1 = rng.randrange(1, 8); n2 = 8 - n1
        c1 = [g1 + 7 * t for t in range(7)]; c2 = [g2 + 7 * t for t in range(7)]; rng.shuffle(c1); rng.shuffle(c2)
        single = c1[:n1] + c2[:n2]; double = c1[n1:] + c2[n2:]
        rng.shuffle(single); rng.shuffle(double); d2 = list(double); rng.shuffle(d2)
        for i, v in zip(K8, single): r[i] = v
        for i, v in zip(K6, double): r[i] = v
        for i, v in zip(K6b, d2): r[i] = v
        sz = {v: 1 for v in single}; sz.update({v: 2 for v in double})
    return r, sz

def pairs(sz, level, how):
    """residues modulo 7^K of p1, p2, q, q'"""
    q = 7 ** level; keys = list(sz); by = {}
    for v, s in sz.items(): by.setdefault(s, []).append(v)
    def pick(size=None):
        return rng.choice(by[size]) if size in by else rng.choice(keys)
    if how == 'same': a = pick(); res = [a, a, a, a]
    elif how == 'same2': a = pick(2); res = [a, a, a, a]
    elif how == 'same4': a = pick(4); res = [a, a, a, a]
    elif how == 'diff22': a, b = rng.sample(by[2], 2); res = [a, a, b, b]
    elif how == 'diff44': a, b = rng.sample(by[4], 2); res = [a, a, b, b]
    elif how == 'diff42': a = pick(4); b = pick(2); res = [a, a, b, b]
    elif how == 'diff': a, b = rng.sample(keys, 2); res = [a, a, b, b]
    elif how == 'split': a, b = rng.sample(keys, 2); cc = rng.choice(keys); res = [a, b, cc, cc]
    elif how == 'splitsame': a, b = rng.sample(keys, 2); res = [a, b, a, b]
    elif how == 'out': a = pick(); o = (keys[0] + 1) % 7 if level == 2 else None; assert level == 2; res = [a, a, o + 7 * rng.randrange(7), None]; res[3] = res[2]
    if K == 2 and level == 1: res = [v + 7 * rng.randrange(7) if how in ('split', 'splitsame') else v for v in res]; res = [res[0], res[1] if how in ('split', 'splitsame') else res[0], res[2], res[3] if how in ('split', 'splitsame') else res[2]]
    return res

def build(shape, lst, level, how, eq3=True):
    r7, sz = lay(shape, lst, level); p7 = pairs(sz, level, how)
    p3 = 1 + 3 * rng.randrange(81); q3 = 2 + 3 * rng.randrange(81)
    r3 = [3 * (x % 81) for x in CZ] + [p3, p3 if eq3 else 1 + 3 * rng.randrange(81), q3, q3]
    d = rng.randrange(5); d_ = rng.randrange(5)
    r25 = [x % 25 for x in CZ] + [miss[0] + 5 * d, miss[0] + 5 * d, miss[0] + 5 * d_, miss[0] + 5 * d_]
    return [c.crt([r3[i], r25[i], (r7 + p7)[i]], [243, 25, q7]) for i in range(24)]

if K == 1:
    CASES = [('A', '(4,4,4,2,2,2,2)', 1, h) for h in ('diff22', 'same2', 'same4', 'diff44', 'diff42', 'split', 'splitsame')]
    CASES += [('A', l, 1, h) for l in list(NQ)[1:] for h in ('same', 'diff', 'split')]
else:
    CASES = [('B', '', 2, h) for h in ('same', 'diff', 'split', 'out')] + [('A', l, 2, h) for l in NQ for h in ('same', 'diff', 'out')] + [('A', '(4,4,4,2,2,2,2)', 1, 'diff22'), ('A', '(4,4,3,3,2,2,2)', 1, 'same')]
k = 0; rows = {}
first = len(sys.argv) > 4
if first:                                             # Fact 8 (a) itself, with its own residues modulo 7, pairs on two classes of two / on one
    pass
while time.time() - t0 < limit:
    for shape, lst, level, how in CASES:
        if time.time() - t0 > limit: break
        eq3 = rng.random() < 0.85
        B = build(shape, lst, level, how, eq3)
        res = frame24.analyse(B, n, 1); out = struct24.check(res); after24.check2(res, out); k += 1
        tag = 'shape (%s) %s level %d, pairs %s%s' % (shape, lst, level, how, '' if eq3 else ', p1 != p2 modulo 243')
        print('%s || %s' % (tag, struct24.line(res, out)), flush=True)
        key = 'shape (%s) %s level %d, pairs %s' % (shape, lst, level, how)
        m = rows.setdefault(key, dict(cnt=0, XW=0, Z=0, S=0, Np=0, out=0, bound=0, hi=0))
        m['cnt'] += 1; m['XW'] = max(m['XW'], res['XW']); m['Z'] = max(m['Z'], res['ZC']); m['out'] = max(m['out'], res['out_F0']); m['bound'] = max(m['bound'], out['bound'])
        if res['XW'] > 31848: m['hi'] += 1; m['S'] = max(m['S'], res['S']); m['Np'] = max(m['Np'], res['Np'])
for key in rows:
    m = rows[key]
    print('SUMMARY Z_%d seed %d %s: %d multisets, %d of them with X_W > 31848; largest X_W %d, |Z(C)| %d; where X_W > 31848: largest |S| %d, |N\'(B)| %d; largest Bad minus F_0 %d; largest bound asserted %d' % (
        n, seed, key, m['cnt'], m['hi'], m['XW'], m['Z'], m['S'], m['Np'], m['out'], m['bound']))
print('ALL ASSERTIONS HELD on %d multisets; %.0f s' % (k, time.time() - t0))
