# Referee: multisets of eighteen elements with the first split (8,6,4); every piece from the definition, exact.
# positions 0..7 = X, 8..13 = Y, 14..17 = Z.
# modes:  named                       the named multisets
#         rand SECONDS SEED           built multisets on Z_(3^K * m) with 3-trees inside the classes, split levels 1, 2, 3
#         fam STRUCT SECONDS          every pair-dealt multiset on Z_105 (structure STRUCT of 5, (4,4,2,2,2,2,2) of 7), up to symmetry
#         dep                         a planted pair: same residues modulo the power of 3, different III
import sys, time, random, itertools
import numpy as np
import plib

T0 = time.time()
import os
PLANT = int(os.environ.get('PLANT', '0'))  # a planted test of the checks themselves: PLANT=1 lowers two bounds below values that occur
ONE = lambda idx, m=18: [1 if i in idx else 0 for i in range(m)]
SX = plib.allsums(ONE(range(0, 8)))
SY = plib.allsums(ONE(range(8, 14)))
SZ = plib.allsums(ONE(range(14, 18)))
F0 = (SX + SY + SZ) == 0
ALLEQ = (SX == SY) & (SY == SZ)
EE = ALLEQ & (SX != 0)
assert int(F0.sum()) == 48620 and int(EE.sum()) == 7056
_ssum = {}


def ssum(m):
    if m not in _ssum:
        _ssum[m] = plib.allsums([1] * m)
    return _ssum[m]


def nprime(sub, n):
    """|N'(A)| from the definition: signings of A bad at some e | n prime to 3, not of sum 0."""
    m = len(sub)
    res = np.zeros(1 << m, dtype=bool)
    for e in plib.divisors(n):
        if e % 3:
            res |= plib.bad_at(sub, n, e)
    return int((res & (ssum(m) != 0)).sum())


def pairs86(X, Y, n):
    """pairs (bad signing of X, bad signing of Y) bad at one common divisor, not both of sum 0."""
    divs = plib.divisors(n)
    bx = np.stack([plib.bad_at(X, n, d) for d in divs])  # D x 256
    by = np.stack([plib.bad_at(Y, n, d) for d in divs])  # D x 64
    common = (bx.astype(np.int64).T @ by.astype(np.int64)) > 0  # 256 x 64
    zz = (ssum(8) == 0)[:, None] & (ssum(6) == 0)[None, :]
    return int((common & ~zz).sum())


def arrange(els, n):
    j0, classes = plib.split_of(els, n)
    if j0 is None:
        return None
    classes = sorted(classes, key=len, reverse=True)
    if [len(c) for c in classes] != [8, 6, 4]:
        return None
    return [els[i] for c in classes for i in c]


fails = []
met = {}
cnt = {}


def bump(k, v=1):
    cnt[k] = cnt.get(k, 0) + v


def note(k, v, ex):
    if k not in met or v > met[k][0]:
        met[k] = (v, ex)


def analyse(els, n, tag='', full=True, dopairs=True):
    """els arranged X, Y, Z. Returns dict of the pieces; appends to fails."""
    j0, classes = plib.split_of(els, n)
    assert j0 is not None and sorted(map(sorted, classes)) == [list(range(0, 8)), list(range(8, 14)), list(range(14, 18))], (els, n)
    divs = plib.divisors(n)
    N = np.zeros(1 << 18, dtype=bool)
    LOW = N.copy(); II = N.copy(); III = N.copy()
    P5 = N.copy()
    for d in divs:
        b = plib.bad_at(els, n, d)
        j = plib.v3(d)
        if j == 0:
            N |= b
            dd = d
            while dd % 5 == 0:
                dd //= 5
            if d > 1 and dd == 1:
                P5 |= b
        elif j < j0:
            LOW |= b
        elif j == j0:
            II |= b
        else:
            III |= b
    BAD = N | LOW | II | III
    ex = (n, list(els))
    assert not (F0 & ~N).any()
    if (LOW & ~N).any():
        fails.append(('Lemma T, first case: bad at 3^j e with j < j0 but not at e', ex))
    if (EE & ~II).any():
        fails.append(('E not inside II', ex))
    Sp = II & ~F0 & ~ALLEQ
    IIIo = III & ~F0
    Np = N & ~F0
    out = BAD & ~F0
    cover = EE | Sp | IIIo | Np
    if (out != cover).any():
        fails.append(('cover: Bad outside F0 is not E u S\' u III u N\'', ex))
    TX = Sp & (SX != SY) & (SX != SZ)
    TY = Sp & (SY != SX) & (SY != SZ)
    TZ = Sp & (SZ != SX) & (SZ != SY)
    if (Sp != (TX | TY | TZ)).any():
        fails.append(("S' is not T_X u T_Y u T_Z", ex))
    r = dict(j0=j0, bad=int(BAD.sum()), out=int(out.sum()), E=int(EE.sum()), S=int(Sp.sum()), III=int(IIIo.sum()), N=int(Np.sum()),
             SuN=int((Sp | Np).sum()), TX=int(TX.sum()), TY=int(TY.sum()), TZ=int(TZ.sum()), P5=int((P5 & ~F0).sum()))
    X, Y, Z = els[0:8], els[8:14], els[14:18]
    if full:
        r['nX'] = nprime(Y + Z, n); r['nY'] = nprime(X + Z, n); r['nZ'] = nprime(X + Y, n)
        r['pairs'] = pairs86(X, Y, n) if dopairs else 0
        if r['TX'] > r['nY'] * r['nZ'] / 2:
            fails.append(('(1): |T_X| = %d > n_Y n_Z / 2 = %g' % (r['TX'], r['nY'] * r['nZ'] / 2), ex))
        if r['TY'] > r['nX'] * r['nZ'] / 2:
            fails.append(('(1): |T_Y| = %d > n_X n_Z / 2 = %g' % (r['TY'], r['nX'] * r['nZ'] / 2), ex))
        if r['TZ'] > r['nX'] * r['nY'] / 2:
            fails.append(('(1): |T_Z| = %d > n_X n_Y / 2 = %g' % (r['TZ'], r['nX'] * r['nY'] / 2), ex))
        if r['nX'] > 2 or r['nY'] not in (0, 4, 6, 8) or r['nZ'] > 34:
            fails.append(('n_X, n_Y, n_Z = %d, %d, %d outside 2, {0,4,6,8}, 34' % (r['nX'], r['nY'], r['nZ']), ex))
        if r['pairs'] > 208:
            fails.append(('pairs of X and Y: %d > 208' % r['pairs'], ex))
        if dopairs and r['III'] > 6 * r['pairs']:
            fails.append(('III outside F0 = %d > 6 * pairs = %d' % (r['III'], 6 * r['pairs']), ex))
        if r['nX'] == 0 and r['S'] > 136:
            fails.append(("|S'| > 136 with n_X = 0", ex))
        for k in ('nX', 'nY', 'nZ', 'pairs', 'TX', 'TY', 'TZ'):
            note(k, r[k], ex)
        if r['TX'] and 2 * r['TX'] == r['nY'] * r['nZ']:
            bump('T_X = n_Y n_Z / 2 with T_X not empty')
        if r['TY'] and 2 * r['TY'] == r['nX'] * r['nZ']:
            bump('T_Y = n_X n_Z / 2 with T_Y not empty')
        if r['TZ'] and 2 * r['TZ'] == r['nX'] * r['nY']:
            bump('T_Z = n_X n_Y / 2 with T_Z not empty')
    if r['E'] != 7056:
        fails.append(('|E| != 7056', ex))
    if r['III'] > 1248 - PLANT:
        fails.append(('|III outside F0| = %d > %d' % (r['III'], 1248 - PLANT), ex))
    if r['S'] + r['N'] > 662 - 100 * PLANT:
        fails.append(("|S'| + |N'| = %d > %d" % (r['S'] + r['N'], 662 - 100 * PLANT), ex))
    if r['S'] > 178:
        fails.append(("|S'| = %d > 178" % r['S'], ex))
    if r['S'] + r['N'] > 662:
        fails.append(("|S'| + |N'| = %d > 662" % (r['S'] + r['N']), ex))
    if r['N'] > 544:
        fails.append(("|N'| = %d > 544" % r['N'], ex))
    if r['out'] > 8966:
        fails.append(('Bad outside F0 = %d > 8966' % r['out'], ex))
    # Lemma N18 as used in (4), and the FINAL T18's Remark N18' (i), (ii)
    p5 = r['P5']
    if p5 <= 168 and r['N'] > 456:
        fails.append(('N18 (c): P5 <= 168 and N\' = %d > 456' % r['N'], ex))
    if 168 < p5 <= 256 and r['N'] > 288:
        fails.append(('N18 (d): 168 < P5 <= 256 and N\' = %d > 288' % r['N'], ex))
    if 141 <= p5 <= 159 or 163 <= p5 <= 168:
        fails.append(("final T18, Remark N18' (i): P5 = %d occurs" % p5, ex))
    if p5 <= 140 and r['N'] > 428:
        fails.append(("final T18, Remark N18' (ii): P5 <= 140 and N' > 428", ex))
    if 140 < p5 <= 256 and r['N'] > 288:
        fails.append(("final T18, Remark N18' (ii): 140 < P5 <= 256 and N' > 288", ex))
    rng = 'P5 > 256' if p5 > 256 else ('168 < P5 <= 256' if p5 > 168 else 'P5 <= 168')
    bump('eighteen, ' + rng)
    bump('eighteen with split level %d' % j0)
    note("|S'|+|N'| in range " + rng, r['S'] + r['N'], ex)
    note("|N'| in range " + rng, r['N'], ex)
    for k in ('out', 'S', 'III', 'N', 'SuN'):
        note(k, r[k], ex)
    note('S+N', r['S'] + r['N'], ex)
    if r['III'] == 1248:
        bump('III outside F0 = 1248')
    if p5 > 256:
        # which structure: sizes of the classes modulo 5^i at the lowest level i with a signing bad at 5^i outside F0
        st = None
        q = 5
        while n % q == 0:
            vals = sorted([sum(1 for b in els if b % q == v) for v in set(b % q for b in els)], reverse=True)
            if len(vals) == 5:
                st = tuple(vals)
                break
            if len(vals) > 1:
                break
            q *= 5
        bound = {(4, 4, 4, 4, 2): 544, (6, 4, 4, 2, 2): 512, (6, 6, 2, 2, 2): 482, (8, 4, 2, 2, 2): 480, (10, 2, 2, 2, 2): 484}
        if st not in bound:
            fails.append(('C18 (5): P5 = %d > 256 but the structure is %s' % (p5, st), ex))
        else:
            if r['N'] > bound[st]:
                fails.append(("N18 (b): N' = %d > %d for %s" % (r['N'], bound[st], st), ex))
            note("|S'|+|N'| for %s" % (st,), r['S'] + r['N'], ex)
            note("|S'| for %s" % (st,), r['S'], ex)
            note("|N'| for %s" % (st,), r['N'], ex)
            bump('eighteen, heavy %s' % (st,))
    return r


def inner_tree(m, L, rnd, style):
    """offsets in [0, 3^L) for m elements: the 3-tree inside a class."""
    off = [0] * m
    if L == 0 or style == 'flat':
        return off
    if style == 'best8' and m == 8:  # (4,2,2) at the first inner level
        dig = [0, 0, 0, 0, 1, 1, 2, 2]
        for i in range(m):
            off[i] = dig[i]
        return off
    if style == 'best6' and m == 6:  # (2,2,2) at a deeper level
        lv = rnd.randrange(1, L) if L > 1 else 0
        dig = [0, 0, 1, 1, 2, 2]
        for i in range(m):
            off[i] = dig[i] * 3 ** lv
        return off
    # clumps: pairs mostly
    parts = [list(range(m))]
    for t in range(L):
        new = []
        for p in parts:
            if len(p) == 1 or rnd.random() < 0.4:
                d = rnd.randrange(3)
                for i in p:
                    off[i] += d * 3 ** t
                new.append(p)
            else:
                rnd.shuffle(p)
                cl = {}
                i = 0
                while i < len(p):
                    size = rnd.choice([2, 2, 2, 1, 3, 4] if style == 'clump' else [1, 2, 3])
                    d = rnd.randrange(3)
                    for x in p[i:i + size]:
                        off[x] += d * 3 ** t
                        cl.setdefault(d, []).append(x)
                    i += size
                new.extend(cl.values())
        parts = new
    return off


HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
OTHER5 = [(5, 5, 4, 2, 2), (6, 6, 4, 1, 1), (12, 2, 2, 1, 1), (4, 4, 4, 3, 3), (7, 5, 2, 2, 2), (9, 3, 2, 2, 2), (14, 1, 1, 1, 1), (8, 6, 2, 1, 1)]
SEVEN = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (3, 3, 3, 3, 2, 2, 2), (12, 1, 1, 1, 1, 1, 1), (8, 4, 2, 1, 1, 1, 1)]


def deal(sizes, rnd, pairwise):
    """labels for the 18 positions with the given class sizes; pairwise: positions (0,1), (2,3), ... get one label where possible."""
    lab = []
    for v, s in enumerate(sizes):
        lab += [v] * s
    if pairwise and all(s % 2 == 0 for s in sizes):
        half = lab[::2]
        rnd.shuffle(half)
        return [x for x in half for _ in range(2)]
    rnd.shuffle(lab)
    return lab


def labels(mm, rnd):
    """residues modulo mm (mm in 1, 5, 7, 25, 35, 175) for the 18 positions."""
    out = [0] * 18
    mod = 1
    for p in (5, 7):
        if mm % p:
            continue
        pk = p
        while mm % (pk * p) == 0:
            pk *= p
        k = rnd.random()
        if p == 5 and pk > p and rnd.random() < 0.4:
            # the middle range: sixteen elements one full group at level 2 of 5, a pair outside it
            st16 = rnd.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2)])
            lab2 = deal(st16 + (2,), rnd, rnd.random() < 0.7)
            lab = [x * 5 if x < 5 else 1 for x in lab2]
            out = [plib.crt(out[i], mod, lab[i], pk) for i in range(18)]
            mod *= pk
            continue
        if p == 5:
            if k < 0.55:
                lab = deal(rnd.choice(HEAVY), rnd, rnd.random() < 0.7)
            elif k < 0.75:
                lab = deal(rnd.choice(OTHER5), rnd, False)
            elif k < 0.85:
                lab = [0] * 18
            else:
                lab = [rnd.randrange(5) for _ in range(18)]
        else:
            if k < 0.5:
                lab = deal(rnd.choice(SEVEN), rnd, rnd.random() < 0.7)
            elif k < 0.75:
                lab = [0] * 18
            else:
                lab = [rnd.randrange(7) for _ in range(18)]
        if pk > p:  # a second digit: constant, by class of the first digit, or random; or the structure one level down
            k2 = rnd.random()
            if k2 < 0.3:
                lab = [x for x in lab]
            elif k2 < 0.6:
                lab = [x * p for x in lab]
            elif k2 < 0.8:
                dg = [rnd.randrange(p) for _ in range(p)]
                lab = [x + p * dg[x] for x in lab]
            else:
                lab = [x + p * rnd.randrange(p) for x in lab]
        out = [plib.crt(out[i], mod, lab[i], pk) for i in range(18)]
        mod *= pk
    return out


def build(rnd):
    K = rnd.choice([2, 2, 3, 3, 4, 5])
    mm = rnd.choice([1, 5, 5, 7, 35, 35, 35, 35, 25, 175])
    if 3 ** K * mm > 8505:
        mm = 35
    j0 = rnd.randrange(1, min(3, K) + 1)
    n = 3 ** K * mm
    q = 3 ** K
    pre = rnd.randrange(3 ** (j0 - 1))
    cls = [0, 1, 2]
    rnd.shuffle(cls)
    L = K - j0
    r3 = []
    best = rnd.random() < 0.45
    for ci, (m, c) in enumerate(zip((8, 6, 4), cls)):
        if best and ci == 0:
            style = 'best8'
        elif best and ci == 1:
            style = 'best6'
        elif best and ci == 2:
            style = rnd.choice(['flat', 'flat', 'clump'])
        else:
            style = rnd.choice(['flat', 'clump', 'clump', 'mixed'])
        off = inner_tree(m, L, rnd, style)
        r3 += [pre + c * 3 ** (j0 - 1) + o * 3 ** j0 for o in off]
    lab = labels(mm, rnd)
    # positions inside a class are dealt in pairs (0,1), (2,3), ...: keep the 3-tree pairs and the label pairs aligned or not
    if rnd.random() < 0.3:
        for (a, b) in ((0, 8), (8, 14), (14, 18)):
            seg = lab[a:b]
            rnd.shuffle(seg)
            lab[a:b] = seg
    els = [plib.crt(r3[i], q, lab[i], mm) for i in range(18)]
    return n, els


def set_partitions(items, sizes, lastmin=-1, lastsize=None):
    """set partitions of items into blocks of the given sizes (blocks of equal size are not ordered)."""
    if not sizes:
        yield ()
        return
    s = sizes[0]
    for blk in itertools.combinations(items, s):
        if s == lastsize and blk[0] < lastmin:
            continue
        rest = [x for x in items if x not in blk]
        for more in set_partitions(rest, sizes[1:], blk[0], s):
            yield (blk,) + more


def report():
    print('counts:')
    for k in sorted(cnt):
        print('   %-48s %d' % (k, cnt[k]))
    print('largest values met:')
    for k in sorted(met):
        print('   %-40s %6d   on Z_%d %s' % (k, met[k][0], met[k][1][0], met[k][1][1]))
    if fails:
        print('FAILURES: %d' % len(fails))
        for f in fails[:30]:
            print('   ', f)
    else:
        print('no check failed')
    print('%.0f seconds' % (time.time() - T0))


def main():
    mode = sys.argv[1]
    if mode == 'named':
        named = [
            (2835, [453, 453, 672, 672, 961, 961, 1350, 1350, 1509, 1509, 1951, 1951, 2171, 2171, 2306, 2306, 2401, 2401]),
            (2835, [117, 206, 300, 406, 819, 942, 1090, 1234, 1413, 1515, 1637, 1637, 1745, 1954, 1968, 2026, 2601, 2719]),
            (2835, [0, 3, 81, 245, 249, 405, 407, 407, 650, 813, 1396, 1468, 1701, 1702, 1801, 2107, 2679, 2683]),
        ]
        for n, els in named:
            a = arrange(els, n)
            r = analyse(a, n)
            print('Z_%d %s:\n   %d bad signings; split level %d; outside F0 %d = union of E %d, S\' %d, III %d, N\' %d (sum of the four %d); |S\' u N\'| %d; T_X, T_Y, T_Z %d, %d, %d; n_X, n_Y, n_Z %d, %d, %d; pairs of X and Y %d; P5 %d'
                  % (n, els, r['bad'], r['j0'], r['out'], r['E'], r['S'], r['III'], r['N'], r['E'] + r['S'] + r['III'] + r['N'], r['SuN'], r['TX'], r['TY'], r['TZ'], r['nX'], r['nY'], r['nZ'], r['pairs'], r['P5']))
    elif mode == 'rand':
        secs, seed = float(sys.argv[2]), int(sys.argv[3])
        rnd = random.Random(seed)
        tot = 0
        bymod = {}
        while time.time() - T0 < secs:
            n, els = build(rnd)
            analyse(els, n)
            tot += 1
            bymod[n] = bymod.get(n, 0) + 1
        print('mode rand, seed %d: %d multisets of eighteen with first split (8,6,4); by modulus: %s' % (seed, tot, sorted(bymod.items())))
    elif mode == 'dep':
        # same residues modulo 27, different residues modulo 7: III changes
        q = 27
        r3 = [0, 0, 0, 0, 0, 0, 3, 6] + [1] * 6 + [2] * 4   # X: split (6,1,1) at level 2; Y, Z flat
        labA = [0] * 18
        labB = [0, 1, 2, 3, 4, 5, 6, 6] + [0] * 6 + [0] * 4  # the six and one single element: a full group of seven single elements
        for name, lab in (('all residues modulo 7 equal', labA), ('X = a full group of 7: six single classes and the two single elements of the 3-split in the seventh', labB)):
            els = [plib.crt(r3[i], q, lab[i], 7) for i in range(18)]
            r = analyse(els, 189)
            print('Z_189 %s  (%s): III outside F0 = %d, S\' = %d, N\' = %d, bad = %d' % (els, name, r['III'], r['S'], r['N'], r['bad']))
    elif mode == 'exh15':
        # every multiset on Z_15 with X = 0, Y = 1, Z = 2 modulo 3, up to the permutations of the residues modulo 5
        part, parts, secs = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
        cols = [(a, b, c) for a in range(9) for b in range(7) for c in range(5)]
        todo = []

        def rec(start, left, ra, rb, rc, acc):
            if left == 0:
                if ra == 0 and rb == 0 and rc == 0:
                    todo.append(tuple(acc))
                return
            for i in range(start, len(cols)):
                a, b, c = cols[i]
                if a <= ra and b <= rb and c <= rc:
                    acc.append(cols[i])
                    rec(i, left - 1, ra - a, rb - b, rc - c, acc)
                    acc.pop()
        rec(0, 5, 8, 6, 4, [])
        print('multisets on Z_15 (X, Y, Z the classes modulo 3) up to the permutations of the residues modulo 5: %d; this is part %d of %d' % (len(todo), part, parts))
        sys.stdout.flush()
        done = 0
        mine = todo[part::parts]
        for key in mine:
            if time.time() - T0 > secs:
                break
            els = []
            for c3, idx in ((0, 0), (1, 1), (2, 2)):
                for r5, col in enumerate(key):
                    els += [plib.crt(c3, 3, r5, 5)] * col[idx]
            analyse(els, 15, dopairs=False)
            done += 1
        print('gone through: %d of %d%s' % (done, len(mine), '' if done == len(mine) else '  (STOPPED BY THE CLOCK)'))
    elif mode == 'rec':
        # one full group (10,2,2,2,2) at level 1 of 5 with k_X = (0,2,2,2,2), k_Y = (6,0,0,0,0), k_Z = (4,0,0,0,0) (the pieces of the
        # best multiset known), WITH OR WITHOUT a second level of 5 at which the class of ten is one full group (2,2,2,2,2);
        # every way to deal the nine pairs to the classes modulo 7 with sizes (4,4,2,2,2,2,2) or (6,2,2,2,2,2,2).
        def mk(q3, trip):
            n = q3 * 175
            els = []
            for (r3, r25, r7) in trip:
                b = plib.crt(plib.crt(r3, q3, r25, 25), q3 * 25, r7, 7)
                els += [b, b]
            return n, els
        base3 = [0, 0, 0, 0, 1, 1, 1, 2, 2]
        tree27 = [0, 0, 3, 6, 1, 10, 19, 2, 2]  # X = (4,2,2) at level 2, Y = (2,2,2) at level 3, Z flat
        first5 = [1, 2, 3, 4, 0, 0, 0, 0, 0]
        opts = [('no second level of 5', [0] * 9), ('the class of ten one full group (2,2,2,2,2) at level 2 of 5', [0, 0, 0, 0, 0, 1, 2, 3, 4])]
        for name, sec in opts:
            best = None
            num = 0
            hist = {}
            for sizes in ([2, 2, 1, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1, 1]):
                for P in set_partitions(list(range(9)), sizes):
                    r7 = [0] * 9
                    for j, blk in enumerate(P):
                        for i in blk:
                            r7[i] = j
                    n, els = mk(3, [(base3[i], first5[i] + 5 * sec[i], r7[i]) for i in range(9)])
                    r = analyse(els, n, full=False)
                    num += 1
                    val = (r['SuN'], r['S'], r['N'])
                    hist[val] = hist.get(val, 0) + 1
                    if best is None or val > best[0]:
                        best = (val, r7[:])
            print('%s: %d dealings of 7 on Z_525; largest (|S\' u N\'|, |S\'|, |N\'|) = %s with residues modulo 7 of the nine pairs %s' % (name, num, best[0], best[1]))
            print('   the values met, with the numbers of dealings: %s' % sorted(hist.items(), reverse=True)[:8])
            n, els = mk(27, [(tree27[i], first5[i] + 5 * sec[i], best[1][i]) for i in range(9)])
            r = analyse(els, n, full=True)
            print('   with the 3-tree, on Z_%d %s:\n   %d bad signings; outside F0 %d; E %d, S\' %d, III %d, N\' %d (sum of the four %d); |S\' u N\'| %d; T_X, T_Y, T_Z %d, %d, %d; n_X, n_Y, n_Z %d, %d, %d; pairs %d; P5 %d'
                  % (n, els, r['bad'], r['out'], r['E'], r['S'], r['III'], r['N'], r['E'] + r['S'] + r['III'] + r['N'], r['SuN'], r['TX'], r['TY'], r['TZ'], r['nX'], r['nY'], r['nZ'], r['pairs'], r['P5']))
            sys.stdout.flush()
    elif mode == 'climb':
        # annealing on |S' u N'| on Z_525 (X = 0, Y = 1, Z = 2 modulo 3), from the residues modulo 25 and 7 of my multiset with 604
        secs, seed = float(sys.argv[2]), int(sys.argv[3])
        rnd = random.Random(seed)
        c3 = [0] * 8 + [1] * 6 + [2] * 4
        start25 = [1, 1, 2, 2, 3, 3, 4, 4, 0, 0, 5, 5, 10, 10, 15, 15, 20, 20]
        start7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
        if len(sys.argv) > 5:  # another start: the residues modulo 25 and modulo 7 of the eighteen positions (X, Y, Z)
            start25 = [int(x) for x in sys.argv[4].split(",")]
            start7 = [int(x) for x in sys.argv[5].split(",")]
        OBJ = sys.argv[6] if len(sys.argv) > 6 else "SuN"

        def val(r25, r7):
            els = [plib.crt(plib.crt(c3[i], 3, r25[i], 25), 75, r7[i], 7) for i in range(18)]
            r = analyse(els, 525, full=False)
            return r[OBJ], r['S'], r['N'], els
        cur25, cur7 = start25[:], start7[:]
        cur = val(cur25, cur7)
        best = cur
        steps = 0
        temp = 6.0
        hist = {}
        while time.time() - T0 < secs:
            n25, n7 = cur25[:], cur7[:]
            k = rnd.random()
            i = rnd.randrange(18)
            idx = [i] if k < 0.4 else [i - i % 2, i - i % 2 + 1]
            what = rnd.random()
            if what < 0.4:
                v = rnd.randrange(7)
                for t in idx:
                    n7[t] = v
            elif what < 0.7:
                v = rnd.randrange(5)
                for t in idx:
                    n25[t] = n25[t] - n25[t] % 5 + v      # first digit of 5
            else:
                v = rnd.randrange(5)
                for t in idx:
                    n25[t] = n25[t] % 5 + 5 * v           # second digit of 5
            new = val(n25, n7)
            steps += 1
            hist[new[0]] = hist.get(new[0], 0) + 1
            if new[0] >= cur[0] or rnd.random() < 2.718281828 ** ((new[0] - cur[0]) / temp):
                cur25, cur7, cur = n25, n7, new
            if cur[0] > best[0]:
                best = cur
                print('   new largest value of the objective %s: %d (|S\'| %d, |N\'| %d) on Z_525 %s' % (OBJ, cur[0], cur[1], cur[2], cur[3]))
                sys.stdout.flush()
            if steps % 400 == 0 and cur[0] < 0.85 * best[0]:  # back to the start when it has drifted far
                cur25, cur7 = start25[:], start7[:]
                cur = val(cur25, cur7)
        print('mode climb, seed %d, objective %s (SuN = |S\' u N\'|, N = |N\'|), start: residues modulo 25 %s, modulo 7 %s' % (seed, OBJ, start25, start7))
        print('   %d steps on Z_525; largest value of the objective met %d (|S\'| %d, |N\'| %d) on %s' % (steps, best[0], best[1], best[2], best[3]))
        print('   the five largest values met, with the numbers of steps: %s' % sorted(hist.items(), reverse=True)[:5])
    elif mode == 'fam':
        st = tuple(int(x) for x in sys.argv[2].split(','))
        secs = float(sys.argv[3])
        s7 = (4, 4, 2, 2, 2, 2, 2) if len(sys.argv) < 5 else tuple(int(x) for x in sys.argv[4].split(','))
        cls = [0] * 4 + [1] * 3 + [2] * 2  # the nine pairs: 4 of X, 3 of Y, 2 of Z
        half5 = [v for v, s in enumerate(st) for _ in range(s // 2)]
        import itertools as it
        perm5 = [p for p in it.permutations(range(5)) if all(st[p[i]] == st[i] for i in range(5))]
        sizes7 = sorted([s // 2 for s in s7], reverse=True)
        assert sum(sizes7) == 9 and all(s % 2 == 0 for s in s7) and all(s % 2 == 0 for s in st)
        # the dealings of 5 up to the permutations of the classes of 5 of equal size and of the pairs inside X, Y, Z
        c5 = set()
        for a in set(it.permutations(half5)):
            c5.add(min(tuple(sorted((cls[i], p[a[i]]) for i in range(9))) for p in perm5))

        def parts_of(items, sizes, lastmin=-1, lastsize=None):
            # set partitions into blocks of the given sizes (blocks of equal size not ordered)
            if not sizes:
                yield ()
                return
            s = sizes[0]
            for blk in it.combinations(items, s):
                if s == lastsize and blk[0] < lastmin:
                    continue
                rest = [x for x in items if x not in blk]
                for more in parts_of(rest, sizes[1:], blk[0], s):
                    yield (blk,) + more
        plist = list(parts_of(list(range(9)), sizes7))
        seen = set()
        todo = []
        for D in sorted(c5):
            for P in plist:
                best = None
                for p in perm5:
                    key = tuple(sorted(tuple(sorted((D[i][0], p[D[i][1]]) for i in blk)) for blk in P))
                    if best is None or key < best:
                        best = key
                if best not in seen:
                    seen.add(best)
                    todo.append(tuple((D[i][0], D[i][1], j) for j, blk in enumerate(P) for i in blk))
        print('dealings of 5 up to symmetry: %d; partitions of the nine pairs by 7: %d' % (len(c5), len(plist)))
        print('structure %s of 5 with %s of 7, dealt pair by pair to the classes: %d multisets up to symmetry (%.0f s)' % (st, s7, len(todo), time.time() - T0))
        sys.stdout.flush()
        done = 0
        for key in todo:
            if time.time() - T0 > secs:
                break
            els = []
            for (c, x5, x7) in sorted(key):  # by class: X, Y, Z in this order of positions
                b = plib.crt(plib.crt(c, 3, x5, 5), 15, x7, 7)
                els += [b, b]
            analyse(els, 105, full=False)
            done += 1
        print('gone through: %d of %d%s' % (done, len(todo), '' if done == len(todo) else '  (STOPPED BY THE CLOCK)'))
    report()


main()
