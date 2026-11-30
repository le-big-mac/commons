# t_v2.py -- second look: Remark V (2).  Multisets with first split (10,4,4) on moduli with 9, 27, 81 (and 5 or 7),
# the class of ten with every kind of 3-tree.  Exact counts (rfc).  Asserted for each:
#   |III \ (F_0 u N'(B))| <= 36 * (the number of Statement O10+ for the 3-split of the class of ten), and <= 1368.
# usage: t_v2.py SEED SECONDS
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
NUM = {(10,): 0, (9, 1): 0, (7, 2, 1): 0, (8, 2): 16, (8, 1, 1): 26, (7, 3): 36, (6, 4): 12, (6, 3, 1): 24, (6, 2, 2): 38, (5, 5): 32,
       (5, 4, 1): 20, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
MODS = [(27,), (81,), (243,), (27, 5), (27, 7), (81, 5), (81, 7), (9, 5), (9, 7), (27, 5, 7)]
SPLITS = list(NUM)


def digits_for(cnt, depth):
    """deeper digits of 3 (a number below 3^depth) for cnt elements of one class: pairs, same, cycling or random"""
    q = 3 ** depth
    if q == 1:
        return [0] * cnt
    mode = rnd.choice(['pairs', 'pairs', 'same', 'cycle', 'rand', 'two'])
    if mode == 'same':
        return [rnd.randrange(q)] * cnt
    if mode == 'cycle':
        o = rnd.randrange(q)
        return [(o + j) % q for j in range(cnt)]
    if mode == 'rand':
        return [rnd.randrange(q) for _ in range(cnt)]
    if mode == 'two':
        pool = [rnd.randrange(q), rnd.randrange(q)]
        return [rnd.choice(pool) for _ in range(cnt)]
    out = []
    while len(out) < cnt:
        x = rnd.randrange(q)
        out += [x, x]
    return out[:cnt]


t0 = time.time()
stats = {}
fails = 0
total = 0
while time.time() - t0 < secs:
    mods = rnd.choice(MODS)
    q3 = mods[0]
    L = {9: 2, 27: 3, 81: 4, 243: 5}[q3]
    # the class of ten: residue 0 modulo 3; a prescribed split at the second digit, deeper digits free
    split = rnd.choice(SPLITS)
    res3 = []
    for part_i, size in enumerate(split):
        dd = digits_for(size, L - 2)
        for j in range(size):
            res3.append(0 + 3 * part_i + 9 * dd[j])
    for cls in (1, 2):
        d1 = digits_for(4, L - 1)
        for j in range(4):
            res3.append(cls + 3 * d1[j])
    res3 = [x % q3 for x in res3]
    comp = [res3]
    for q in mods[1:]:
        mode = rnd.choice(['same', 'pairs', 'few', 'rand'])
        if mode == 'same':
            col = [0] * 18
        elif mode == 'pairs':
            col = []
            for i in range(9):
                x = rnd.randrange(q)
                col += [x, x]
        elif mode == 'few':
            pool = [rnd.randrange(q) for _ in range(2)]
            col = [rnd.choice(pool) for _ in range(18)]
        else:
            col = [rnd.randrange(q) for _ in range(18)]
        comp.append(col)
    n = 1
    for q in mods:
        n *= q
    B = [rfc.crt([cc[i] for cc in comp], list(mods)) for i in range(18)]
    r = rfc.pieces(B, n)
    if r.get('split') != (10, 4, 4):
        continue
    C = [B[i] for i in r['_cls'][0]]
    jc, ccls = rfc.three_split(C, n)
    csplit = tuple(len(c) for c in ccls) if jc is not None else (10,)
    total += 1
    st = stats.setdefault(csplit, [0, 0, None])
    st[0] += 1
    if r['III-N'] > st[1]:
        st[1], st[2] = r['III-N'], (n, sorted(B))
    if not (r['III-N'] <= 36 * NUM[csplit] and r['III-N'] <= 1368 and r['cover']):
        fails += 1
        print('FAILURE', csplit, n, sorted(B), {k: v for k, v in r.items() if not k.startswith('_')}, flush=True)
print('Remark V (2) (referee, second look): seed %d, %d seconds, %d multisets with first split (10,4,4); failures %d' % (seed, secs, total, fails))
for sp in SPLITS:
    st = stats.get(sp, [0, 0, None])
    print('  3-split of the class of ten %-10s: %5d multisets; largest |III outside F_0 and N\'| met %4d; 36 * number = %4d; at %s' % (sp, st[0], st[1], 36 * NUM[sp], st[2]))
print('all assertions passed' if not fails else 'FAILURES: %d' % fails)
