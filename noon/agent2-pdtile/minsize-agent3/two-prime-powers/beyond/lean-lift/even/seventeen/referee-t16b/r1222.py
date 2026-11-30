# The row (12,2,2): built and random multisets with classes C (twelve), P, P' (two each) modulo 3; exact counts by
# rfcore; held against the numbers of the row: T = "three equal sums outside F_0, in II" at most 1584;
# S = II \ (F_0 u T u N'(B)) at most 34; II \ (F_0 u N'(B)) at most 1618; III \ (F_0 u N'(B)) at most 584;
# N'(B) at most 136; Bad \ F_0 at most 2338; Lemma T.
# usage: r1222.py SEED SECONDS
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()

def crt(parts):
    x, m = 0, 1
    for r, mod in parts:
        t = ((r - x) * pow(m, -1, mod)) % mod
        x += m * t; m *= mod
    return x % m

P5 = [(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2), (4,4,2,2,2,2), (6,2,2,2,2,2), (10,1,1,1,1,2), (12,1,1,1,1), (10,3,1,1,1), (5,5,2,2,2), (4,4,4,4), (16,), (8,8)]
P7 = [(4,2,2,2,2,2,2), (2,2,2,2,2,2,2,2), (10,1,1,1,1,1,1), (3,3,2,2,2,2,2), (8,3,1,1,1,1,1), (6,5,1,1,1,1,1), (16,), (8,8), (4,4,4,4), (12,2,2)]
P11 = [(6,1,1,1,1,1,1,1,1,1,1), (4,3,1,1,1,1,1,1,1,1,1), (4,1,1,1,1,1,1,1,1,1,1,2), (16,)]
def classes_by(pattern, q):
    pat = [x for x in pattern]
    # a pattern with more parts than q: merge the last ones
    while len(pat) > q:
        a = pat.pop(); pat[-1] += a
    cls = rng.sample(range(q), len(pat))
    out = []
    for c, s in zip(cls, pat):
        out += [c] * s
    return out
def arrange(v):
    """order of the sixteen: as listed (equal neighbours stay pairs), or shuffled in pairs, or shuffled"""
    r = rng.random()
    if r < 0.35: return v
    if r < 0.7:
        prs = [v[i:i + 2] for i in range(0, 16, 2)]; rng.shuffle(prs); return [x for p in prs for x in p]
    v = v[:]; rng.shuffle(v); return v
def lifts(keys, p):
    pool = rng.sample(range(p), rng.randint(1, p))
    if rng.random() < 0.6:
        d = {}
        return [d.setdefault(k, rng.choice(pool)) for k in keys]
    return [rng.choice(pool) for _ in keys]

def make():
    which = rng.choice([105, 105, 315, 945, 945, 135, 165, 1155, 525])
    c5 = arrange(classes_by(rng.choice(P5), 5))
    c7 = arrange(classes_by(rng.choice(P7), 7))
    c11 = arrange(classes_by(rng.choice(P11), 11))
    # roles: indices 0..11 = C, 12, 13 = P, 14, 15 = P'
    order = list(range(16))
    if rng.random() < 0.5:
        prs = [order[i:i + 2] for i in range(0, 16, 2)]; rng.shuffle(prs); order = [x for p in prs for x in p]
    else:
        rng.shuffle(order)
    c5 = [c5[i] for i in order]; c7 = [c7[i] for i in order]; c11 = [c11[i] for i in order]
    if rng.random() < 0.5:
        # P' gets the residues of P at 5, 7, 11 (in this order or the other)
        a, b = (12, 13) if rng.random() < 0.5 else (13, 12)
        for c in (c5, c7, c11):
            c[14], c[15] = c[a], c[b]
    row = [0] * 12 + [1, 1, 2, 2]
    keys = list(zip(row, c5, c7))
    l1 = lifts(keys, 3); l2 = lifts(list(zip(keys, l1)), 3)
    if rng.random() < 0.6:
        l1[13] = l1[12]; l2[13] = l2[12]
    if rng.random() < 0.6:
        l1[15] = l1[14]; l2[15] = l2[14]
    n = which
    B = []
    for i in range(16):
        parts = []
        if n % 27 == 0: parts.append((row[i] + 3 * l1[i] + 9 * l2[i], 27))
        elif n % 9 == 0: parts.append((row[i] + 3 * l1[i], 9))
        else: parts.append((row[i], 3))
        if n % 25 == 0:
            parts.append((c5[i] + 5 * l2[i], 25))
        elif n % 5 == 0: parts.append((c5[i], 5))
        if n % 7 == 0: parts.append((c7[i], 7))
        if n % 11 == 0: parts.append((c11[i], 11))
        B.append(crt(parts))
    return n, B

count = 0; fails = 0; byn = {}; big = {}
while time.time() - t0 < secs:
    n, B = make()
    R = rc.analyse(B, n)
    if R['split'] != (12, 2, 2):
        print('GENERATOR', R['split']); continue
    count += 1; byn[n] = byn.get(n, 0) + 1
    bad = []
    if R['lowT'] != 0: bad.append('Lemma T')
    if R['eq3'] > 1584: bad.append('T > 1584')
    if R['SxN'] > 34: bad.append('S > 34')
    if R['IIxN'] > 1618: bad.append('II outside N\' > 1618')
    if R['IIIxN'] > 584: bad.append('III outside N\' > 584')
    if R['Np'] > 136: bad.append('N\' > 136')
    if R['beyond'] > 2338: bad.append('beyond > 2338')
    if bad:
        fails += 1
        print('FAILURE', bad, 'Z_%d' % n, B, R, flush=True)
    for nm in ('eq3', 'SxN', 'Sp', 'IIxN', 'IIIxN', 'III', 'Np', 'beyond'):
        if R[nm] > big.get(nm, (-1,))[0]:
            big[nm] = (R[nm], n, list(B))
print('row (12,2,2), seed', seed, ':', count, 'multisets in', round(time.time() - t0), 's; failures', fails)
print('by modulus:', dict(sorted(byn.items())))
names = dict(eq3='T (three equal sums, in II, outside F_0; row: 1584)', SxN='S = II outside F_0, T and N\' (row: 34)', Sp='II outside F_0 and T, with N\'',
             IIxN='II outside F_0 and N\' (row: 1618)', IIIxN='III outside F_0 and N\' (row: 584)', III='III outside F_0', Np='N\' (136)', beyond='Bad outside F_0 (row: 2338)')
for nm in big:
    print('largest', names[nm], ':', big[nm])
