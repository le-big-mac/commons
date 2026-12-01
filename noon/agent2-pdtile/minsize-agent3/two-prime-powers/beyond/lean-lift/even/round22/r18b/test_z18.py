"""R18b: Lemma W22 (2), Lemma Y14, Lemma H22 (a') and Fact Z14 on multisets of EIGHTEEN (or FOURTEEN) elements alone,
exactly over all signings (lib22.z_of: the set Z from its definition).  The multisets: elements in pairs or single,
a random 3-tree with a random first split (classes of odd size too), residues modulo 5 and 7 from lists or at random,
on Z_8505 (or Z_42525 with a second level of 5).
ASSERTED: m = 18: in the four rows |Z minus Y| <= base and |Y| <= cap; in the other rows |Z| <= the number of T18's
table (read from the text); under (nu) (counted): |Y| <= 0, 0, 2, 8 and |Z| <= 8432; always |Z| <= 8604.
m = 14: |Z| <= 596, and |Z| <= the sum of the two columns of T14's table for every row but (10,2,2) (read from the text).
usage: test_z18.py M SEED SECONDS      (M = 18 or 14)"""
import sys, time, random, re
from collections import Counter
import numpy as np
import lib22
from lib22 import exactn

M_, SEED, SECS = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(SEED); T0 = time.time()
STAT = Counter(); MAXV = {}; FAILS = 0


def check(cond, name, info):
    global FAILS
    STAT['asserted ' + name] += 1
    if not cond:
        FAILS += 1
        print('FAIL %s %s' % (name, info), flush=True)


def mx(k, v):
    if k not in MAXV or v > MAXV[k]:
        MAXV[k] = v


def last_int(c):
    return int(re.findall(r'\d+', c.split(';')[-1])[0])


ROWS18 = {}
for line in open('/home/agent3/lean/lift-check/even/round19/t18/result.final.md', encoding='utf-8'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        cells = mm.group(2).split('|')
        if len(cells) == 6:
            ROWS18[tuple(int(x) for x in mm.group(1).split(','))] = tuple(last_int(c) for c in cells[:3])
assert len(ROWS18) == 37
ROWS14 = {}
for line in open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md', encoding='utf-8'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        cells = mm.group(2).split('|')
        if len(cells) == 4:
            k = tuple(int(x) for x in mm.group(1).split(','))
            ii = int(re.findall(r'\d+', cells[0])[0]); iii = int(re.findall(r'\d+', cells[1])[0])
            ROWS14[k] = iii if len(k) <= 2 else ii + iii
assert len(ROWS14) == 24
SPECIAL = {(6, 6, 6): (8432, 96), (8, 6, 4): (8400, 178), (10, 4, 4): (8400, 204), (14, 2, 2): (8390, 136)}
NU_CAP = {(6, 6, 6): 0, (8, 6, 4): 0, (10, 4, 4): 2, (14, 2, 2): 8}


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        Mm = n // m
        x += r * Mm * pow(Mm, -1, m)
    return x % n, n


def gen_tree(items, level, dig):
    if level > 4 or len(items) <= 1:
        return
    if rng.random() < 0.3:
        gen_tree(items, level + 1, dig)
        return
    k = len(items)
    sl = items[:]
    rng.shuffle(sl)
    nparts = 2 if k == 2 else rng.choice([2, 3, 3])
    cuts = sorted(rng.sample(range(1, k), nparts - 1))
    parts = [sl[a:b] for a, b in zip([0] + cuts, cuts + [k])]
    digs = rng.sample([0, 1, 2], len(parts))
    for p, dg in zip(parts, digs):
        for s in p:
            dig[s][level] = dg
        gen_tree(p, level + 1, dig)


def make(m):
    # units: pairs (two equal elements modulo 243) or single elements
    units = []
    left = m
    ppair = rng.choice([1.0, 1.0, 0.8, 0.5])
    while left > 0:
        if left >= 2 and rng.random() < ppair:
            units.append(2); left -= 2
        else:
            units.append(1); left -= 1
    rng.shuffle(units)
    dig = [[0] * 5 for _ in units]
    idx = list(range(len(units)))
    # the first split: a random composition into 2 or 3 classes at level 1 (or the record's kind)
    rng.shuffle(idx)
    nparts = rng.choice([2, 3, 3, 3])
    if len(idx) >= nparts:
        cuts = sorted(rng.sample(range(1, len(idx)), nparts - 1))
        parts = [idx[a:b] for a, b in zip([0] + cuts, cuts + [len(idx)])]
        digs = rng.sample([0, 1, 2], len(parts))
        for p, dg in zip(parts, digs):
            for s in p:
                dig[s][1] = dg
            if rng.random() < 0.4 and len(p) == 3:
                lev = rng.choice([2, 3, 4])
                for t, s in enumerate(p):
                    dig[s][lev] = t
            else:
                gen_tree(p, 2, dig)
    r3 = []
    for s, u in enumerate(units):
        v = 3 * (dig[s][1] + 3 * dig[s][2] + 9 * dig[s][3] + 27 * dig[s][4])
        r3 += [v] * u
    # modulo 5 and 7: by units, from a list of sizes or at random
    def lay(p, lists):
        if rng.random() < 0.3:
            return [rng.randrange(p) for _ in range(m)]
        out = []
        perm = rng.sample(range(p), p)
        pool = []
        sizes = rng.choice(lists)
        for t, sz in enumerate(sizes[:p]):
            pool += [perm[t]] * sz
        pool = pool[:m] + [rng.randrange(p) for _ in range(max(0, m - len(pool)))]
        # keep pairs together where possible
        rng.shuffle(pool)
        cnt = Counter(pool)
        for u in units:
            c = [r for r, v in cnt.items() if v >= u]
            r = rng.choice(c) if c else rng.choice(list(cnt))
            out += [r] * u
            cnt[r] -= u
            if cnt[r] <= 0:
                del cnt[r]
            if not cnt:
                cnt = Counter(pool)
        return out
    L5 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (4, 4, 4, 4), (6, 4, 4, 4), (4, 4, 2, 2, 2), (6, 4, 2, 2)]
    L7 = [(4, 4, 2, 2, 2, 2, 2), (4, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2)]
    r5 = lay(5, L5)
    r7 = lay(7, L7)
    mod5 = 5
    if rng.random() < 0.2:
        mod5 = 25
        r5 = [r + 5 * rng.randrange(5) for r in r5]
    B = []
    for k in range(m):
        x, n = crt([r3[k], r5[k], r7[k]], [243, mod5, 7])
        B.append(x)
    return B, n


while time.time() - T0 < SECS:
    C, n = make(M_)
    j1, parts = lib22.split3(C, n)
    split = tuple(len(p) for p in parts)
    info = (n, C)
    Z, byj, setsC, F0C, badC = lib22.z_of(C, n)
    zc = int(Z.sum())
    STAT['multisets'] += 1
    STAT['3-split %s' % (split,)] += 1
    if M_ == 14:
        check(zc <= 596, 'Z14 |Z(D)| <= 596', (info, zc))
        mx('Z(D), fourteen elements (at most 596)', zc)
        if split != (10, 2, 2) and split in ROWS14:
            check(zc <= ROWS14[split], 'Z14 |Z(D)| <= the columns of T14\'s table in the row', (info, split, zc))
            if ROWS14[split] > 0:
                mx('Z(D) minus the number of the row, rows other than (10,2,2) whose number is not 0', zc - ROWS14[split])
                mx('Z(D) in the row %s (T14: at most %d)' % (split, ROWS14[split]), zc)
            else:
                STAT['[number] multisets of fourteen in a row whose number is 0 (Z empty: asserted)'] += 1
        if split == (10, 2, 2):
            mx('Z(D) in the row (10,2,2) (at most 596)', zc)
        continue
    check(zc <= 8604, 'W22 |Z(C)| <= 8604', (info, zc))
    yc = 0
    Y = np.zeros(1 << 18, dtype=bool)
    if len(split) == 3 and j1 in byj:
        ar = np.flatnonzero(byj[j1])
        s0 = lib22.ssum(ar, parts[0]); s1 = lib22.ssum(ar, parts[1]); s2 = lib22.ssum(ar, parts[2])
        uneq = ~((s0 == s1) & (s1 == s2))
        Y[ar[uneq]] = True
        yc = int(Y.sum())
    if split in SPECIAL:
        base, cap = SPECIAL[split]
        check(zc - yc <= base, 'W22 |Z minus Y| <= base of the row', (info, split, zc, yc))
        check(yc <= cap, 'W22 |Y| <= cap of the row', (info, split, yc))
        mx('Z - Y in the row %s (base %d)' % (split, base), zc - yc)
        mx('Y in the row %s (cap %d)' % (split, cap), yc)
        mx('Z in the row %s' % (split,), zc)
        nu = True
        for a_ in range(3):
            for b_ in range(a_ + 1, 3):
                U = [C[k] for k in parts[a_] + parts[b_]]
                dU = lib22.nprime_data(U, n)
                if not np.array_equal(dU['Np'], dU['E']):
                    nu = False
        if nu:
            STAT['[number] multisets with (nu) in the row %s' % (split,)] += 1
            check(yc <= NU_CAP[split] and zc <= 8432, 'H22 (a\') under (nu)', (info, split, zc, yc))
            mx('Y under (nu) in the row %s (at most %d)' % (split, NU_CAP[split]), yc)
    elif split in ROWS18:
        e, s2_, s3_ = ROWS18[split]
        zb = s3_ if len(split) == 2 else e + s2_ + s3_
        check(zc <= zb, 'W22 |Z(C)| <= the number of T18\'s table in the row', (info, split, zc, zb))
        if zb > 0:
            mx('Z(C) minus the number of the row, other rows whose number is not 0', zc - zb)
        else:
            STAT['[number] multisets in a row whose number is 0 (Z empty: asserted)'] += 1
        if any(x % 2 for x in split):
            STAT['[number] multisets in a row with a class of odd size'] += 1
            if zb > 0:
                mx('Z(C) minus the number of the row, rows with a class of odd size whose number is not 0', zc - zb)
    mx('Z(C), eighteen elements (at most 8604)', zc)
print('SUMMARY m %d seed %d seconds %d: multisets %d, failures of asserted clauses %d' % (M_, SEED, time.time() - T0, STAT['multisets'], FAILS))
for k in sorted(STAT):
    print('STAT %s: %d' % (k, STAT[k]))
for k in sorted(MAXV):
    print('MAX %s: %d' % (k, MAXV[k]))
