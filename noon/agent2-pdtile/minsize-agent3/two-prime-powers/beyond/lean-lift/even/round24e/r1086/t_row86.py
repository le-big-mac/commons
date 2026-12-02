# Theorem R1086 end to end on multisets of twenty-four elements: X, Y, Z from random trees of classes above the first
# split (levels 2 to 4 of 3), a random placement in the five classes of 5 (heavy lists, or any residues), residues at 7
# from a small pool; every multiset goes through pieces86.pieces, which ASSERTS the cover, the numbers of Lemma III1086
# and Lemma S1086 (c) for the placement, N24's number of the list (or H24's 17440), and the 500952 of the theorem.
# usage: t_row86.py SEED COUNT
import sys, random, time
from lib86 import *
from pieces86 import pieces
seed = int(sys.argv[1]); count = int(sys.argv[2]); rng = random.Random(seed)
n = 81 * 5 * 7
def crt2(pairs):
    x, mod = 0, 1
    for r, m in pairs:
        t = ((r - x) * pow(mod, -1, m)) % m
        x += mod * t; mod *= m
    return x
def gen_tree(k, a):
    out = []
    def rec(cnt, level, prefix):
        if cnt == 1 or level > a:
            out.extend([prefix] * cnt); return
        r = rng.random()
        stay = 0.8 if cnt == 2 else (0.3 if cnt <= 4 else 0.2)
        if r < stay:
            rec(cnt, level + 1, prefix + rng.randrange(3) * 3 ** (level - 1)); return
        if cnt >= 3 and rng.random() < 0.6:
            for _ in range(50):
                x = rng.randint(1, cnt - 2); y = rng.randint(1, cnt - x - 1); z = cnt - x - y
                if rng.random() < 0.3 or (x % 2 == 0 and y % 2 == 0): break
            parts = [x, y, z]
        else:
            x = rng.randint(1, cnt - 1)
            if rng.random() < 0.7 and cnt % 2 == 0 and cnt > 2: x = 2 * rng.randint(1, cnt // 2 - 1)
            parts = [x, cnt - x]
        digs = rng.sample(range(3), len(parts))
        for pt, dg in zip(parts, digs): rec(pt, level + 1, prefix + dg * 3 ** (level - 1))
    rec(k, 1, 0)
    return out
def placements(s):
    out = []
    for kZ in vecs(6, s):
        capY = tuple(s[c] - kZ[c] for c in range(5))
        for kY in vecs(8, capY): out.append((tuple(s[c] - kZ[c] - kY[c] for c in range(5)), kY, kZ))
    return out
PL = {}
stats = dict(multisets=0, heavy=0, maxunion=0, maxIIIo=0, maxIII=0, maxSp=0, maxNp=0, npX=0, minspare=10 ** 9)
t0 = time.time()
for t in range(count):
    trees = [gen_tree(10, 3), gen_tree(8, 3), gen_tree(6, 3)]
    if rng.random() < 0.8:
        s = list(rng.choice(list(NB24))); rng.shuffle(s); s = tuple(s)
        if s not in PL: PL[s] = placements(s)
        ks = rng.choice(PL[s])
    else:
        ks = None
    pool = [rng.randrange(7) for _ in range(rng.choice([1, 2, 7]))]
    B = []
    for r, (tr, k) in enumerate(zip(trees, (10, 8, 6))):
        if ks is not None:
            c5 = [c for c in range(5) for _ in range(ks[r][c])]
        else:
            c5 = [rng.randrange(5) for _ in range(k)]
        # equal residues modulo 27 get neighbouring classes of 5: sort both, so that pairs stay pairs often
        order = sorted(range(k), key=lambda i: tr[i]); c5s = sorted(c5) if rng.random() < 0.7 else rng.sample(c5, k)
        f7 = {}
        for pos, i in enumerate(order):
            key = (tr[i], c5s[pos])
            if key not in f7 or rng.random() < 0.2: f7[key] = rng.choice(pool)
            B.append(crt2([(3 * tr[i] + r, 81), (c5s[pos], 5), (f7[key], 7)]))
    if three_split(B, n) != (10, 8, 6): continue
    res = pieces(B, n, quiet=True)
    stats['multisets'] += 1; stats['heavy'] += 1 if res['list5'] else 0
    stats['maxunion'] = max(stats['maxunion'], res['union']); stats['maxIIIo'] = max(stats['maxIIIo'], res['IIIo']); stats['maxIII'] = max(stats['maxIII'], res['III'])
    stats['maxSp'] = max(stats['maxSp'], res['Sp']); stats['maxNp'] = max(stats['maxNp'], res['Np']); stats['npX'] += 1 if res['npX'] else 0
    stats['minspare'] = min(stats['minspare'], 500952 - res['union'])
    if time.time() - t0 > 780: break
print('Z_%d seed %d: %s; %d s; every assertion of pieces86 held' % (n, seed, stats, time.time() - t0))
