# Referee's own: climbs outside case (c) ("not both large"), seeded with multisets that have exactly one large union and a
# large T_Z or T_Y (the pattern met in my run 'one': X u Z large (4,4,2,2,2), Y u Z a full group (4,2,2,2,2), |T_Z| = 128).
# usage: push_one.py SEED SECONDS TARGET     TARGET: 'Sp' or 'SpNp'
import sys, time, random
seed = int(sys.argv[1]); secs = float(sys.argv[2]); target = sys.argv[3]
argv = sys.argv
sys.argv = ['t20.py', str(seed), '0', 'none']
src = open('t20.py').read().split("MODL = [")[0]
ns = {}
exec(compile(src, 't20-defs', 'exec'), ns)
analyse, crt, mutate, stats = ns['analyse'], ns['crt'], ns['mutate'], ns['stats']
import pieces20
random.seed(seed)
T0 = time.time()


def val(o):
    if target == 'S44444':
        full = o['kind'].startswith('d') or ('s' in o and sorted(o['s']) == [4, 4, 4, 4, 4])
        return o['Sp'] if full else -1
    if o['kind'].startswith('c'):
        return -1
    return o['Sp'] if target == 'Sp' else o['Sp'] + o['Np']


def make(mods, vecs, pairs7=True):
    """vecs: three lists of residues modulo 5 for X, Y, Z; residues modulo the other moduli: by pairs or random"""
    r5 = vecs[0] + vecs[1] + vecs[2]
    cols = [r5]
    for q in mods[2:]:
        if pairs7:
            pool = random.sample(range(q), min(q, 7))
            col = []
            for part in (8, 6, 6):
                c = []
                for _ in range(part // 2):
                    r = random.choice(pool)
                    c += [r, r]
                col += c
        else:
            col = [random.randrange(q) for _ in range(20)]
        cols.append(col)
    c3 = [0] * 8 + [1] * 6 + [2] * 6
    if mods[1] == 25:
        cols[0] = [r + 5 * random.randrange(5) if random.random() < 0.2 else r for r in r5]
    return [crt([c3[t]] + [c[t] for c in cols], mods) for t in range(20)]


SEEDS5 = [
    ([0, 0, 0, 0, 3, 3, 3, 3], [0, 0, 0, 0, 3, 3], [1, 1, 2, 2, 4, 4]),      # the pattern of my multiset on Z_525
    ([0, 0, 0, 0, 3, 3, 3, 3], [0, 0, 3, 3, 3, 3], [1, 1, 2, 2, 4, 4]),
    ([0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 3, 3], [3, 3, 4, 4, 4, 4]),
    ([0, 0, 1, 1, 2, 2, 3, 3], [4, 4, 4, 4, 4, 4], [0, 0, 0, 0, 1, 1]),      # X u Y (6,2,2,2,2) with Y the class of six
    ([0, 0, 1, 1, 2, 2, 3, 3], [4, 4, 4, 4, 4, 4], [0, 0, 1, 1, 2, 2]),
    ([0, 0, 0, 0, 1, 1, 1, 1], [2, 2, 3, 3, 4, 4], [0, 0, 1, 1, 2, 2]),
    ([0, 0, 0, 0, 1, 1, 2, 2], [1, 1, 2, 2, 3, 4], [3, 3, 3, 3, 4, 4]),
]
if target == 'S44444':
    SEEDS5 = [([0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 1, 1, 4, 4], [2, 2, 3, 3, 4, 4]),
              ([0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 2, 2, 4, 4], [1, 1, 3, 3, 4, 4]),
              ([0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 4, 4, 4, 4], [1, 1, 2, 2, 3, 3]),
              ([0, 0, 0, 0, 1, 1, 1, 1], [2, 2, 3, 3, 4, 4], [2, 2, 3, 3, 4, 4])]
best = []
n_start = 0
while time.time() - T0 < secs:
    mods = random.choice([[3, 5, 7], [3, 5, 7], [3, 25, 7], [3, 5, 7, 11], [3, 5, 49], [3, 5, 11]])
    n = 1
    for m in mods:
        n *= m
    B = make(mods, random.choice(SEEDS5), pairs7=random.random() < 0.7)
    o = analyse(B, n)      # no assertion is caught: a failure stops the run
    cur = val(o)
    n_start += 1
    for step in range(120):
        if time.time() - T0 > secs:
            break
        B2 = mutate(B, n, mods)
        try:
            pieces20.reorder(B2, n)
        except AssertionError:
            continue
        o2 = analyse(B2, n)
        v = val(o2)
        if v >= cur:
            if v > cur:
                best.append((v, o2['kind'], o2['Sp'], o2['Np'], o2['total'], o2['TX'], o2['TY'], o2['TZ'], o2['nXY'], o2['nXZ'], o2['nYZ'], o2['n5XY'], o2['n5XZ'], n, tuple(sorted(B2))))
            B, cur, o = B2, v, o2
print('push_one seed', seed, 'target', target, 'seconds', round(time.time() - T0), 'starts', n_start)
for k, v in sorted(stats.items()):
    print(k, v)
best.sort(reverse=True)
print('records (value, kind, S\', N\', all bad, T_X, T_Y, T_Z, n_XY, n_XZ, n_YZ, |N_5| of the two unions, modulus, multiset):')
for b in best[:8]:
    print(b)
