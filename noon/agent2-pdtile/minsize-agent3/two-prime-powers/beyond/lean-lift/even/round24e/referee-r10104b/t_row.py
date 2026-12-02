# Random and built multisets of the row (10,10,4), each analysed by rrow.analyse (all signings, every divisor; every
# assertion there: Lemma T below j0, |E| and E in II, the cover, S' = S_X + S_Y + S_ZD, 578 / 8568 / 17714,
# Lemma S10104 (1) for all three unions and every signing of II, S_X and S_Y signing by signing against the weights,
# S_ZD at most 17 for each theta_1, the clauses of T14's Lemma N14 that Lemma S10104+ takes, the 12, 7464, 7560,
# every signing of III° against Pi(X, Y), |III°| <= 6 |Pi|, |N'(B)| <= 30928).
import sys, random, time
from rfb import *
from rrow import analyse, line
fam = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
random.seed(seed)
def crtn(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q
        x += r * Mq * pow(Mq, -1, q)
    return x % n
def lay_sizes(sizes, p, idxs, pairs):
    """residues modulo p for the elements idxs with the given class sizes, classes at random; in pairs if asked"""
    classes = random.sample(range(p), len(sizes))
    r = [classes[c] for c, k in enumerate(sizes) for _ in range(k)]
    if pairs:
        # shuffle pairs of positions (2i, 2i+1) together where the sizes are even
        if all(k % 2 == 0 for k in sizes):
            pr = [(r[2 * i], r[2 * i + 1]) for i in range(len(r) // 2)]
            random.shuffle(pr)
            r = [x for q in pr for x in q]
        else:
            random.shuffle(r)
    else:
        random.shuffle(r)
    return dict(zip(idxs, r))
X = list(range(0, 10)); Y = list(range(10, 20)); Z = list(range(20, 24))
def five_res(mode):
    r = {}
    pairs = random.random() < 0.7
    if mode == 'A':      # X u Z one full group (4,4,2,2,2) or (6,2,2,2,2), Z anywhere; Y packed, or (2,2,2,2,2), or by a list
        sizes = random.choice([(4,4,2,2,2), (4,4,2,2,2), (6,2,2,2,2)])
        r.update(lay_sizes(sizes, 5, X + Z if random.random() < 0.5 else Z + X, pairs))
        t = random.random()
        if t < 0.35:
            c = r[random.choice(Z)]
            for y in Y: r[y] = c
        elif t < 0.55:
            r.update(lay_sizes((2,2,2,2,2), 5, Y, pairs))
        else:
            r.update(lay_sizes(random.choice([(10,), (8,2), (6,4), (6,2,2), (4,4,2), (4,2,2,2), (5,5), (6,2,1,1), (3,3,2,2), (7,3)]), 5, Y, pairs))
    elif mode == 'B':    # both unions full groups with one laying of Z
        zs = random.choice([(4,), (2,2), (2,1,1), (1,1,1,1), (3,1)])
        zc = random.sample(range(5), len(zs))
        zr = [zc[c] for c, k in enumerate(zs) for _ in range(k)]
        for z, c in zip(Z, zr): r[z] = c
        for cls in (X, Y):
            for attempt in range(50):
                target = list(random.choice([(4,4,2,2,2), (6,2,2,2,2)])); random.shuffle(target)
                rest = [target[c] - zr.count(c) for c in range(5)]
                if min(rest) >= 0 and sum(rest) == 10:
                    rr = [c for c in range(5) for _ in range(rest[c])]
                    if not pairs: random.shuffle(rr)
                    for x, c in zip(cls, rr): r[x] = c
                    break
            else:
                r.update(lay_sizes((4,2,2,2), 5, cls, pairs))
    else:                # heavy lists and random lists, in pairs or not
        sizes = random.choice([(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (14,4,2,2,2), (12,4,4,2,2), (6,6,6,4,2), (10,10,4), (20,4), (14,10), (9,5,4,3,3), (7,7,4,3,3)])
        order = X + Y + Z
        if random.random() < 0.5:
            random.shuffle(order)
        r.update(lay_sizes(sizes, 5, order, pairs))
    return r
def other_res(p):
    menu = {7: [(4,4,4,4,4,2,2), (24,), (14,10), (2,2,2,2,2,2,2,10), (8,4,4,2,2,2,2), (6,6,4,2,2,2,2), (10,4,2,2,2,2,2), (12,12), (4,4,4,4,4,4)],
            11: [(4,2,2,2,2,2,2,2,2,2,2), (24,), (14,10), (2,2,2,2,2,2,2,2,2,2,4)]}[p]
    sizes = random.choice(menu)
    if p == 7 and sizes == (2,2,2,2,2,2,2,10):
        # one union of fourteen is (2^7) at 7, the other class of ten in one class
        r = {}
        cl = random.choice([X, Y]); ot = Y if cl is X else X
        r.update(lay_sizes((2,2,2,2,2,2,2), 7, cl + Z, True))
        c = random.randrange(7)
        for y in ot: r[y] = c
        return r
    order = X + Y + Z
    if random.random() < 0.5: random.shuffle(order)
    return lay_sizes(sizes, p, order, random.random() < 0.8)
def three_res(K):
    # the class modulo 3 is fixed (X: 0, Y: 1, Z: 2); the higher digits by a random tree, in pairs or not
    r = {}
    for cls, c in ((X, 0), (Y, 1), (Z, 2)):
        pairs = random.random() < 0.75
        k = len(cls) // 2 if pairs else len(cls)
        vals = []
        shape = random.choice(['622', '622', '442', 'rand', 'flat', '73', '55'])
        for i in range(k):
            x = c
            for j in range(1, K):
                if shape == 'flat': dg = 0
                elif shape == 'rand': dg = random.choice([0, 0, 0, 1, 2])
                elif shape == '622' and pairs: dg = (0 if i < 3 else i - 2) if j == 1 else random.choice([0, 0, 1, 2]) if j == 2 else random.choice([0, 0, 1])
                elif shape == '442' and pairs: dg = (0 if i < 2 else 1 if i < 4 else 2) if j == 1 else random.choice([0, 0, 1, 2])
                elif shape == '73': dg = (0 if i < 0.7 * k else 1) if j == 1 else random.choice([0, 0, 1, 2])
                elif shape == '55': dg = (i % 2) if j == 1 else random.choice([0, 0, 1, 2])
                else: dg = random.choice([0, 1, 2])
                x += dg * 3 ** j
            vals.append(x)
        if pairs: vals = [v for v in vals for _ in range(2)]
        for e, v in zip(cls, vals): r[e] = v
    return r
FAM = {
 'fiveA': ([15, 45, 135], 'A'), 'fiveB': ([15, 45], 'B'), 'fiveC': ([15, 45, 135, 405], 'C'),
 'five25': ([75, 225], 'A'), 'fivesevenA': ([105, 315], 'A'), 'fivesevenB': ([105, 315, 945], 'B'), 'eleven': ([165, 1155], 'A'),
 'tree5': ([1215, 3645], 'A'), 'tree57': ([2835, 8505], 'C'),
}
mods_list, mode = FAM[fam]
t0 = time.time(); k = 0
mx = {}
def upd(key, v, B, n):
    if key not in mx or v > mx[key][0]: mx[key] = (v, n, sorted(B))
nlt = 0; n5e = [0, 0]; nIIIo = 0; nSX = nSY = nSZD = 0
while time.time() - t0 < budget:
    n = random.choice(mods_list)
    f = factor(n)
    comps = []; mods = []
    r3 = three_res(f[3]); comps.append(r3); mods.append(3 ** f[3])
    for p, e in f.items():
        if p == 3: continue
        if p == 5:
            r = five_res(mode if random.random() < 0.85 else 'C')
            if e == 2:
                t = random.random()
                for i in range(24):
                    dg = 0
                    if t < 0.5: dg = random.randrange(5)
                    elif t < 0.8: dg = random.choice([0, 0, 0, 1, 2])
                    r[i] += 5 * dg
        else:
            r = other_res(p)
        comps.append(r); mods.append(p ** e)
    B = [crtn([c[i] for c in comps], mods) for i in range(24)]
    o = analyse(B, n)
    k += 1
    for key in ('outside', 'Sp', 'SX', 'SY', 'SZD', 'IIIo', 'NP', 'XZ_Wt', 'YZ_Wt', 'XZ_n_np', 'YZ_n_np', 'XZ_n5_w252', 'YZ_n5_w252', 'Pi', 'SZD_max_per_theta1'):
        upd(key, o[key], B, n)
    if o['IIIo'] < 6 * o['Pi']: nlt += 1
    if o['IIIo'] > 0: nIIIo += 1
    nSX += o['SX'] > 0; nSY += o['SY'] > 0; nSZD += o['SZD'] > 0
    for u in ('XZ', 'YZ'):
        n5e[0 if o[u + '_n5'] == 0 else 1] += 1
print('family %s, seed %d: %d multisets of the row, each over all 16777216 signings and every divisor (moduli %s); no assertion failed' % (fam, seed, k, mods_list))
print('  with S_X not empty %d, S_Y %d, S_ZD %d; with III° not empty %d; with |III°| < 6|Pi| %d; unions of fourteen with N_5 empty %d, not empty %d' % (nSX, nSY, nSZD, nIIIo, nlt, n5e[0], n5e[1]))
for key in sorted(mx):
    print('  largest %s: %d on Z_%d %s' % (key, mx[key][0], mx[key][1], mx[key][2]))
print('seconds %.0f' % (time.time() - t0))
