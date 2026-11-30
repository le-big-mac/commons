# referee's test of Fact S8+, Lemma S8's table as used, Lemma P88+ (752 and case bounds), and the case bounds of the report t20b (E1).
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
seed = int(sys.argv[1]); limit = float(sys.argv[2]); random.seed(seed)
SIGN = np.array([[1 - 2 * ((s >> i) & 1) for i in range(8)] for s in range(256)], dtype=np.int16)
SUM8 = SIGN.sum(axis=1)
vcache = {}
def vmat(C, d):
    return np.array([vec(b, d) for b in C], dtype=np.int16)
def bad8(C, n):
    out = {}
    for d in divisors(n):
        V = vmat(C, d)
        out[d] = ~np.any(SIGN @ V, axis=1)
    return out
def split_of(C, n):
    j, cls = split3(C, n)
    return j, tuple(len(c) for c in cls)
PARTS = {8: [(8,), (7,1), (6,2), (5,3), (4,4), (6,1,1), (5,2,1), (4,3,1), (4,2,2), (3,3,2)]}
def parts(s):
    res = [(s,)]
    for a in range(s - 1, 0, -1):
        b = s - a
        if a >= b: res.append((a, b))
        for c in range(1, b):
            b2 = b - c
            if a >= b2 >= c: res.append((a, b2, c))
    return res
def gen3(size, level, top, pstop):
    """3-adic digits from level `level` to `top` for `size` elements: list of residues (multiples of 3^(level-1))"""
    if level > top or size == 1 or random.random() < pstop:
        return [0] * size
    p = random.choice(parts(size))
    digs = random.sample([0, 1, 2], len(p))
    res = []
    for sz, dg in zip(p, digs):
        sub = gen3(sz, level + 1, top, pstop)
        res += [dg * 3**(level - 1) + x for x in sub]
    return res
def make(split, j, a, m, pstop, mmode):
    # class with 3-split `split` at level j on Z_(3^a m)
    base = random.randrange(3**(j - 1)) if j > 1 else 0
    digs = random.sample([0, 1, 2], len(split))
    r3 = []
    for sz, dg in zip(split, digs):
        sub = gen3(sz, j + 1, a, pstop) if split != (8,) else [0] * sz
        r3 += [base + dg * 3**(j - 1) + x for x in sub]
    if split == (8,):
        r3 = [random.randrange(3**a)] * 8
    if m == 1: return sorted(r3)
    if mmode == 0: rm = [0] * 8
    elif mmode == 1:
        pal = [random.randrange(m) for _ in range(random.choice([2, 3]))]; rm = [random.choice(pal) for _ in range(8)]
    elif mmode == 2:
        # distinct residues on a block (five of 5, seven of 7), the rest from it
        q = random.choice([p for p in (5, 7) if m % p == 0]); vals = [k * (m // q) for k in range(q)]; random.shuffle(vals)
        rm = [vals[i % q] for i in range(8)]
        if random.random() < 0.5: random.shuffle(rm)
    else:
        rm = [random.randrange(m) for _ in range(8)]
    P3 = 3**a
    out = []
    for x, y in zip(r3, rm):
        # crt
        z = x
        while z % m != y: z += P3
        out.append(z)
    return sorted(out)
S8TAB = {(7,1): (0, 0), (4,4): (0, 70), (5,2,1): (0, 0), (6,2): (4, 40), (5,3): (8, 6), (4,3,1): (6, 0), (4,2,2): (8, 24), (3,3,2): (6, 4), (8,): (0, 70)}
TEXT = {(5,3): 672, (6,2): 632, (6,1,1): 624, (3,3,2): 500, (4,3,1): 468}
T20B = {(4,2,2): 752, (5,3): 688, (6,2): 632, (6,1,1): 560, (3,3,2): 484, (4,3,1): 420, (4,4): 288, (7,1): 0, (5,2,1): 0}
def info(C, n):
    j, sp = split_of(C, n)
    bd = bad8(C, n)
    anyb = np.zeros(256, bool); atj = np.zeros(256, bool); above = np.zeros(256, bool); below = np.zeros(256, bool)
    for d, b in bd.items():
        anyb |= b
        k = v3(d)
        if j is not None and k >= j: atj |= b
        if j is not None and k > j: above |= b
        if j is None or k < j: below |= b
    O = anyb & (SUM8 != 0)
    M = int((atj & (SUM8 == 0)).sum())
    nO = int(O.sum())
    # Lemma S8 as it stands
    assert nO <= 8, ('S8 |O|', C, n)
    assert not (O & below).any(), ('S8 level', C, n)
    if sp == (6,1,1): assert nO + M <= 8, ('S8 611', C, n, nO, M)
    else:
        assert nO <= S8TAB[sp][0] and M <= S8TAB[sp][1], ('S8 table', C, n, sp, nO, M)
    if nO: assert M <= 40
    Oabove = int((O & above).sum())
    if sp == (4,2,2): assert Oabove == 0, ('Fact S8+', C, n)
    if sp in ((7,1), (5,2,1)): assert not atj.any(), ('no bad signing at or above the level', C, n)
    return dict(j=j, sp=sp, bd=bd, O=O, nO=nO, M=M, Oabove=Oabove)
def pairs(ic, ik, n):
    P = np.zeros((256, 256), bool)
    for d in ic['bd']:
        P |= np.outer(ic['bd'][d], ik['bd'][d])
    both0 = np.outer(SUM8 == 0, SUM8 == 0)
    return int((P & ~both0).sum())
INF = 99
def check(C, K, n, stats):
    ic = info(C, n); ik = info(K, n)
    npair = pairs(ic, ik, n)
    assert npair <= 752, ('752', C, K, n, npair)
    jc = ic['j'] or INF; jk = ik['j'] or INF
    namings = []
    if jc <= jk: namings.append((ic, ik))
    if jk <= jc: namings.append((ik, ic))
    for a, b in namings:
        ja = a['j'] or INF; jb = b['j'] or INF
        # the text's case bound
        if ja == INF and jb == INF: tb = 0
        elif a['sp'] == (4,2,2) and a['nO'] > 0:
            tb = 752 if ja < jb else (576 if b['nO'] else 560)
        elif a['nO'] == 0: tb = 560
        else: tb = TEXT[a['sp']]
        assert npair <= tb, ('text case bound', C, K, n, npair, tb)
        # the referee's own: generic three-kinds bound with exact |O|, M
        # t20b's case bounds
        if ja < jb: rb = T20B[a['sp']]
        elif ja == INF: rb = 0
        else: rb = 448 if (a['nO'] and b['nO']) else 560
        assert npair <= rb, ('t20b case bound', C, K, n, npair, rb)
        if a['nO'] == 0:
            assert npair <= 8 * a['M'] and npair <= 320, ('P88pp (b)', C, K, n, npair)
            if a['sp'] == (4,4): assert npair <= 288
            if a['sp'] in ((7,1), (5,2,1)): assert npair == 0
            k2 = ('O_C empty', '<' if ja < jb else '='); s2 = STAT2.setdefault(k2, [0, 0, None]); s2[0] += 1
            if npair > s2[1]: s2[1] = npair; s2[2] = (n, C, K)
        if ja == jb and a['nO'] and b['nO']:
            assert npair <= a['nO'] * b['nO'] + b['nO'] * a['M'] + a['nO'] * b['M'] <= 448, ('P88pp (c)', C, K, n, npair)
            s2 = STAT2.setdefault(('both O nonempty', '='), [0, 0, None]); s2[0] += 1
            if npair > s2[1]: s2[1] = npair; s2[2] = (n, C, K)
        if npair > 672: assert a['sp'] == (4,2,2) and ja < jb and len(namings) == 1, ('more than 672', C, K, n, npair)
        key = (a['sp'], '<' if ja < jb else '=', b['sp'])
        st = stats.setdefault(key, [0, 0, 0, None, tb, rb]); st[0] += 1
        if npair > 0: st[1] += 1
        if npair > st[2] or st[3] is None: st[2] = npair; st[3] = (n, C, K)
    return npair
stats = {}; STAT2 = {}
# named pairs
for n, C, K in [(27, [0,0,0,0,1,1,2,2], [0,0,0,0,3,3,6,6]),
                (2835, [82,82,769,769,1093,1093,2131,2131], [219,219,1083,1083,1830,1830,2307,2307]),
                (1215, [0,0,0,0,270,270,540,783], [0,0,0,0,810,1053,648,648]),
                (189, [0,54,55,81,83,108,135,162], [0,0,0,0,84,84,168,168]), (27, [0,0,0,0,1,1,2,2], [0,0,0,0,0,0,1,1]), (27, [0,0,0,0,1,1,1,1], [0,0,0,0,3,3,6,6]),
                (135, [27,54,55,81,108,110,110,110], [0,0,0,0,30,30,60,60])]:
    print('named', n, C, split_of(C, n), K, split_of(K, n), 'pairs', check(C, K, n, stats), flush=True)
t0 = time.time(); cnt = 0
splits = PARTS[8]
while time.time() - t0 < limit:
    a = random.choice([2, 3, 3, 4]); m = random.choice([1, 1, 5, 7, 35, 5, 7])
    n = 3**a * m
    sc = random.choice(splits); sk = random.choice(splits)
    jc = random.randrange(1, a); jk = random.choice([jc, jc, random.randrange(1, a + 1), a])
    pstop = random.choice([0.2, 0.5, 0.8])
    C = make(sc, jc, a, m, pstop, random.choice([0, 0, 1, 2, 2, 3]))
    K = make(sk, jk, a, m, pstop, random.choice([0, 0, 1, 2, 2, 3]))
    check(C, K, n, stats); cnt += 1
print('seed', seed, 'pairs of classes', cnt, 'seconds', round(time.time() - t0), 'no assertion failed')
for key in sorted(stats, key=lambda k: (str(k[0]), k[1], str(k[2]))):
    st = stats[key]
    print(key, 'cases', st[0], 'with pairs', st[1], 'largest', st[2], 'text bound', st[4], 't20b bound', st[5], st[3] if st[2] else '')
agg = {}
for (a, o, b), st in stats.items():
    g = agg.setdefault((a, o), [0, 0, 0, st[4] if a != (4,2,2) else None, st[5]]); g[0] += st[0]; g[1] += st[1]; g[2] = max(g[2], st[2])
print('by lower class and order:')
for k in sorted(agg, key=str): print(k, 'cases', agg[k][0], 'with pairs', agg[k][1], 'largest', agg[k][2])
for k in sorted(STAT2): print('P88pp', k, 'cases', STAT2[k][0], 'largest', STAT2[k][1], STAT2[k][2])
