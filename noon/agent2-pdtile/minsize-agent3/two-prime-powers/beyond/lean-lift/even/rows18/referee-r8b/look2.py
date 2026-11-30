# Second look of the referee of the frame: the statements added after the reports, against exact counts, from the definition.
# positions 0..7 = X, 8..13 = Y, 14..17 = Z.   Everything by plib (my exact counter).
# modes:  deals15            every multiset on Z_15 (classes modulo 3 = X, Y, Z) whose structure of 5 is (4,4,4,4,2) or (6,4,4,2,2)
#         fam STRUCT SECS    every pair-dealt multiset on Z_105 ((4,4,2,2,2,2,2) of 7), structure STRUCT of 5
#         built SECS SEED    built multisets of eighteen (not dealt in pairs) under (4,4,4,4,2) and (6,4,4,2,2), on Z_105, Z_525, Z_735, Z_1155
#         clause SECS SEED   the clause "n_X != 0 gives n_Y in {0, 8}" on ten and twelve elements only, moduli 35 ... 1925
#         tree SECS SEED     multisets with 3-trees: |III outside F_0| > 1224 only in the shape of Remark E864'' (b)
#         pc                 the pair counts P_X, P_Y, P_Z of my multiset on Z_4725
import sys, time, random, itertools
import numpy as np
import plib

T0 = time.time()
ONE = lambda idx, m=18: [1 if i in idx else 0 for i in range(m)]
SX = plib.allsums(ONE(range(0, 8)))
SY = plib.allsums(ONE(range(8, 14)))
SZ = plib.allsums(ONE(range(14, 18)))
F0 = (SX + SY + SZ) == 0
ALLEQ = (SX == SY) & (SY == SZ)
POS = {'X': list(range(0, 8)), 'Y': list(range(8, 14)), 'Z': list(range(14, 18))}
SUM = {'X': SX, 'Y': SY, 'Z': SZ}
_ssum = {}
fails = []
cnt = {}
met = {}


def bump(k, v=1):
    cnt[k] = cnt.get(k, 0) + v


def note(k, v, ex=None):
    if k not in met or v > met[k][0]:
        met[k] = (v, ex)


def ssum(m):
    if m not in _ssum:
        _ssum[m] = plib.allsums([1] * m)
    return _ssum[m]


def nset(sub, n):
    """N'(A) with the divisors: list of (signing index, set of e prime to 3 at which it is bad), sum not 0."""
    m = len(sub)
    es = [e for e in plib.divisors(n) if e % 3]
    mask = np.zeros(1 << m, dtype=np.int64)
    for t, e in enumerate(es):
        mask |= plib.bad_at(sub, n, e).astype(np.int64) << t
    mask[ssum(m) == 0] = 0
    idx = np.flatnonzero(mask)
    return {int(i): int(mask[i]) for i in idx}, es


def structure5(els, n):
    """sizes of the classes at the first level of 5 at which the multiset meets more than one class, and the classes."""
    q = 5
    while n % q == 0:
        res = [b % q for b in els]
        if len(set(res)) > 1:
            cl = {}
            for i, x in enumerate(res):
                cl.setdefault(x, []).append(i)
            return tuple(sorted((len(v) for v in cl.values()), reverse=True)), list(cl.values())
        q *= 5
    return None, None


def check(els, n, tag=''):
    ex = (n, list(els))
    j0, classes = plib.split_of(els, n)
    assert j0 is not None and sorted(map(sorted, classes)) == [POS['X'], POS['Y'], POS['Z']], ex
    N = np.zeros(1 << 18, dtype=bool)
    II = N.copy(); III = N.copy(); P5 = N.copy()
    for d in plib.divisors(n):
        j = plib.v3(d)
        if 0 < j < j0:
            continue
        b = plib.bad_at(els, n, d)
        if j == 0:
            N |= b
            dd = d
            while dd % 5 == 0:
                dd //= 5
            if d > 1 and dd == 1:
                P5 |= b
        elif j == j0:
            II |= b
        else:
            III |= b
    Sp = II & ~F0 & ~ALLEQ
    Np = N & ~F0
    T = {'X': Sp & (SX != SY) & (SX != SZ), 'Y': Sp & (SY != SX) & (SY != SZ), 'Z': Sp & (SZ != SX) & (SZ != SY)}
    S = int(Sp.sum()); NN = int(Np.sum()); p5 = int((P5 & ~F0).sum()); III_ = int((III & ~F0).sum())
    out = int(((II | III | N) & ~F0).sum())
    X, Y, Z = els[0:8], els[8:14], els[14:18]
    # N' of the three unions, each in the order (first class, second class)
    U = {('X', 'Y'): nset(X + Y, n), ('X', 'Z'): nset(X + Z, n), ('Y', 'Z'): nset(Y + Z, n)}
    nZ, nY, nX = len(U[('X', 'Y')][0]), len(U[('X', 'Z')][0]), len(U[('Y', 'Z')][0])
    tX, tY, tZ = int(T['X'].sum()), int(T['Y'].sum()), int(T['Z'].sum())
    sidx = np.flatnonzero(Sp)
    # Fact (S), signing by signing: two classes with different sums give a signing of N' of their union
    for (a, b), (dic, es) in U.items():
        if len(sidx) == 0:
            break
        diff = SUM[a][sidx] != SUM[b][sidx]
        if diff.any():
            ii = sidx[diff]
            sub = np.zeros(len(ii), dtype=np.int64)
            for k, p in enumerate(POS[a]):
                sub |= ((ii >> p) & 1) << k
            for k, p in enumerate(POS[b]):
                sub |= (1 - ((ii >> p) & 1)) << (len(POS[a]) + k)
            keys = set(dic.keys())
            if not all(int(x) in keys for x in sub):
                fails.append(('Fact (S) fails for the classes %s, %s' % (a, b), ex))
            bump('signings of S\' put through Fact (S) (with a pair of classes of different sums)', len(ii))
    # three different sums need n_X, n_Y, n_Z all not 0
    if len(sidx):
        three = (SX[sidx] != SY[sidx]) & (SY[sidx] != SZ[sidx]) & (SX[sidx] != SZ[sidx])
        if three.any():
            bump('multisets with a signing of S\' of three different sums')
            if not (nX and nY and nZ):
                fails.append(('three different sums with some n_C = 0', ex))
    # Remark E864'' (a): pairs agreeing on the common class and bad at one common divisor
    def pairs(common, d1, d2):
        # d1 = N' of (common, other1), d2 = N' of (common, other2); both have the common class in their low bits?
        return None
    lowX = 255
    PX = sum(1 for a, ea in U[('X', 'Y')][0].items() for b, eb in U[('X', 'Z')][0].items() if (a & 255) == (b & 255) and (ea & eb))
    # T_Y: (eps|Y, -eps|X) in N'(X u Y) [negated: (eps|X, -eps|Y)], (eps|Y, -eps|Z) in N'(Y u Z): agree on Y
    #   in U[('X','Y')] the bits of Y are 8..13 and stand for -eps|Y of the stored signing (eps|X, -eps|Y); N' is closed under negation,
    #   so count pairs (a in N'(X u Y), b in N'(Y u Z)) with (bits 8..13 of a, negated) == (bits 0..5 of b)
    PY = sum(1 for a, ea in U[('X', 'Y')][0].items() for b, eb in U[('Y', 'Z')][0].items() if (((a >> 8) ^ 63) & 63) == (b & 63) and (ea & eb))
    # T_Z: (eps|X, -eps|Z) in N'(X u Z), (eps|Y, -eps|Z) in N'(Y u Z): agree on Z (bits 8..11 of a, bits 6..9 of b)
    PZ = sum(1 for a, ea in U[('X', 'Z')][0].items() for b, eb in U[('Y', 'Z')][0].items() if ((a >> 8) & 15) == ((b >> 6) & 15) and (ea & eb))
    # the same pairs WITHOUT the condition on the divisor (agree on the common class only)
    AX = sum(1 for a in U[('X', 'Y')][0] for b in U[('X', 'Z')][0] if (a & 255) == (b & 255))
    AY = sum(1 for a in U[('X', 'Y')][0] for b in U[('Y', 'Z')][0] if (((a >> 8) ^ 63) & 63) == (b & 63))
    AZ = sum(1 for a in U[('X', 'Z')][0] for b in U[('Y', 'Z')][0] if ((a >> 8) & 15) == ((b >> 6) & 15))
    for name, t, P, A in (('X', tX, PX, AX), ('Y', tY, PY, AY), ('Z', tZ, PZ, AZ)):
        if P < A:
            bump('the common divisor gains something: P_%s below the number of pairs that agree on %s' % (name, name))
            note('pairs that agree on %s MINUS P_%s' % (name, name), A - P, ex)
        if A:
            bump('multisets with a pair that agrees on %s' % name)
        if t < P:
            bump('|T_%s| below P_%s' % (name, name))
    for name, t, P, bound in (('X', tX, PX, nY * nZ / 2), ('Y', tY, PY, nX * nZ / 2), ('Z', tZ, PZ, nX * nY / 2)):
        if t > P:
            fails.append(("Remark E864'' (a): |T_%s| = %d > P_%s = %d" % (name, t, name, P), ex))
        if P > bound:
            fails.append(('P_%s = %d > the product bound %g' % (name, P, bound), ex))
        if t and t == P:
            bump('|T_%s| = P_%s with T_%s not empty' % (name, name, name))
        if P < bound:
            bump('P_%s below n n/2' % name)
    st, cls5 = structure5(els, n)
    r = dict(S=S, N=NN, p5=p5, III=III_, out=out, nX=nX, nY=nY, nZ=nZ, tX=tX, tY=tY, tZ=tZ, PX=PX, PY=PY, PZ=PZ, AX=AX, AY=AY, AZ=AZ, st=st)
    bump('eighteen put through the checks')
    # the seven sums of (4+)
    full = st is not None and len(st) == 5 and sum(st) == 18
    if p5 > 256:
        lim = {(4, 4, 4, 4, 2): 560, (6, 4, 4, 2, 2): 648, (6, 6, 2, 2, 2): 660, (8, 4, 2, 2, 2): 658, (10, 2, 2, 2, 2): 662}.get(st)
        if lim is None:
            fails.append(('P5 > 256 with the structure %s' % (st,), ex))
        elif S + NN > lim:
            fails.append(("(4+): |S'| + |N'| = %d > %d under %s" % (S + NN, lim, st), ex))
        else:
            note("|S'|+|N'| under %s" % (st,), S + NN, ex)
    elif p5 > 140:
        if S + NN > 466 or NN > 288:
            fails.append(("(4+): 140 < P5 <= 256 and |S'| + |N'| = %d, |N'| = %d" % (S + NN, NN), ex))
        note("|S'|+|N'| for 140 < P5 <= 256", S + NN, ex)
    else:
        if S + NN > 606 or NN > 428:
            fails.append(("(4+): P5 <= 140 and |S'| + |N'| = %d, |N'| = %d" % (S + NN, NN), ex))
        note("|S'|+|N'| for P5 <= 140", S + NN, ex)
    if full and st == (4, 4, 4, 4, 2):
        bump('one full group (4,4,4,4,2)')
        if out > 8864:
            fails.append(('(4,4,4,4,2): Bad outside F_0 = %d > 8864' % out, ex))
        if S > 16:
            fails.append(("(2+): |S'| = %d > 16" % S, ex))
        if nX == 0:
            bump('(4,4,4,4,2), n_X = 0')
            note("(2+) |S'|, n_X = 0", S, ex)
        elif nY == 0:
            bump('(4,4,4,4,2), n_X != 0, n_Y = 0')
            note("(2+) |S'|, n_X != 0, n_Y = 0", S, ex)
            if S > 8:
                fails.append(("(2+): n_X != 0, n_Y = 0 and |S'| = %d > 8" % S, ex))
        else:
            bump('(4,4,4,4,2), n_X != 0, n_Y != 0')
            note("(2+) |S'|, n_X != 0, n_Y != 0", S, ex)
            if tX or tY or tZ > 4 or S != tZ:
                fails.append(("(2+): both not 0 and T_X, T_Y, T_Z = %d, %d, %d, |S'| = %d" % (tX, tY, tZ, S), ex))
    if full and st == (6, 4, 4, 2, 2):
        bump('one full group (6,4,4,2,2)')
        if S > 136:
            fails.append(("(3+): |S'| = %d > 136" % S, ex))
        if nX:
            bump('(6,4,4,2,2), n_X != 0, n_Y = %d' % nY)
            note("(3+) |S'|, n_X != 0", S, ex)
            if S > 34:
                fails.append(("(3+): n_X != 0 and |S'| = %d > 34" % S, ex))
            if nY not in (0, 8):
                fails.append(('(3+), the clause: n_X != 0 and n_Y = %d' % nY, ex))
            if nY == 8 and S > 18:
                fails.append(("(3+): n_X != 0, n_Y = 8 and |S'| = %d > 18" % S, ex))
        else:
            note("(3+) |S'|, n_X = 0", S, ex)
    return r


def report():
    print('counts:')
    for k in sorted(cnt):
        print('   %-80s %d' % (k, cnt[k]))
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


def set_partitions(items, sizes, lastmin=-1, lastsize=None):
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


def vec_of(els_class, order):
    return tuple(sum(1 for b in els_class if b % 5 == r) for r in order)


def main():
    mode = sys.argv[1]
    if mode == 'deals15':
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
        heavy = [k for k in todo if tuple(sorted((sum(c) for c in k), reverse=True)) in ((4, 4, 4, 4, 2), (6, 4, 4, 2, 2))]
        print('every deal (k_X, k_Y, k_Z) on Z_15 up to the permutations of the residues modulo 5: %d; of them with the structure (4,4,4,4,2) or (6,4,4,2,2): %d' % (len(todo), len(heavy)))
        for key in heavy:
            els = []
            for c3, idx in ((0, 0), (1, 1), (2, 2)):
                for r5, col in enumerate(key):
                    els += [plib.crt(c3, 3, r5, 5)] * col[idx]
            check(els, 15)
    elif mode == 'fam':
        st = tuple(int(x) for x in sys.argv[2].split(','))
        secs = float(sys.argv[3])
        s7 = (4, 4, 2, 2, 2, 2, 2)
        cls = [0] * 4 + [1] * 3 + [2] * 2
        half5 = [v for v, s in enumerate(st) for _ in range(s // 2)]
        perm5 = [p for p in itertools.permutations(range(5)) if all(st[p[i]] == st[i] for i in range(5))]
        sizes7 = sorted([s // 2 for s in s7], reverse=True)
        c5 = set()
        for a in set(itertools.permutations(half5)):
            c5.add(min(tuple(sorted((cls[i], p[a[i]]) for i in range(9))) for p in perm5))
        plist = list(set_partitions(list(range(9)), sizes7))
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
        done = 0
        for key in todo:
            if time.time() - T0 > secs:
                break
            els = []
            for (c, x5, x7) in sorted(key):
                b = plib.crt(plib.crt(c, 3, x5, 5), 15, x7, 7)
                els += [b, b]
            check(els, 105)
            done += 1
        print('structure %s of 5 with %s of 7, dealt pair by pair, on Z_105: gone through %d of %d%s' % (st, s7, done, len(todo), '' if done == len(todo) else '  (STOPPED BY THE CLOCK)'))
    elif mode == 'built':
        secs, seed = float(sys.argv[2]), int(sys.argv[3])
        rnd = random.Random(seed)
        while time.time() - T0 < secs:
            kind = rnd.choice(['44a', '44b', '44c', '64a', '64b', '64c', '64d'])
            mm = rnd.choice([35, 35, 35, 175, 245, 385])
            # first digit of 5 for the 18 positions
            if kind.startswith('44'):
                s = (4, 4, 4, 4, 2)
                kX = (2, 2, 2, 2, 0) if kind != '44c' else None
            else:
                s = (6, 4, 4, 2, 2)
                kX = {'64a': (4, 2, 2, 0, 0), '64b': (0, 3, 3, 1, 1), '64c': (0, 3, 3, 1, 1), '64d': None}[kind]
            if kX is None:
                lab = [v for v, x in enumerate(s) for _ in range(x)]
                rnd.shuffle(lab)
                d5 = lab
            else:
                rest = [v for v in range(5) for _ in range(s[v] - kX[v])]
                rnd.shuffle(rest)
                if kind == '44a':  # k_Y by (B): 0 at c_5 and at one class of four, 2 at the three others
                    p = rnd.randrange(4)
                    ky = [2 if (v != p and v < 4) else 0 for v in range(5)]
                    kz = [s[v] - kX[v] - ky[v] for v in range(5)]
                    rest = [v for v in range(5) for _ in range(ky[v])] + [v for v in range(5) for _ in range(kz[v])]
                if kind == '64a' and rnd.random() < 0.5:  # the case (C'): k_Y = (2,2,2,0,0), k_Z = (0,0,0,2,2)
                    rest = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
                d5 = [v for v in range(5) for _ in range(kX[v])] + rest
            # residues modulo 7 (or 49), 11
            r7 = [rnd.randrange(7) for _ in range(18)]
            k = rnd.random()
            if kind in ('64b', '64c'):
                # Y u Z = (6,1,1,1,1) with N' not empty: the six of c_1 on six residues of 7, the four single elements on the seventh
                six = [i for i in range(8, 18) if d5[i] == 0]
                per = list(range(7)); rnd.shuffle(per)
                for a, i in enumerate(six):
                    r7[i] = per[a]
                for i in range(8, 18):
                    if d5[i] != 0:
                        r7[i] = per[6]
                if kind == '64c':  # X: few values
                    vals = [rnd.randrange(7) for _ in range(2)]
                    for i in range(8):
                        r7[i] = rnd.choice(vals)
            elif k < 0.35:  # pairs inside the classes of 5 where possible, seven classes
                byc = {}
                for i in range(18):
                    byc.setdefault((i < 8, 8 <= i < 14, d5[i]), []).append(i)
                v = 0
                for key, lst in byc.items():
                    for a in range(0, len(lst), 2):
                        for i in lst[a:a + 2]:
                            r7[i] = v % 7
                        v += 1
            elif k < 0.6:  # X u Y in seven pairs
                order = list(range(14)); rnd.shuffle(order)
                for a, i in enumerate(order):
                    r7[i] = a // 2
            elif k < 0.75:
                r7 = [0] * 18
            m7 = 49 if mm == 245 else 7
            if m7 == 49:
                r7 = [x + 7 * rnd.choice([0, 0, rnd.randrange(7)]) for x in r7] if rnd.random() < 0.5 else [7 * x for x in r7]
            n = 3 * mm
            els = []
            for i in range(18):
                c3 = 0 if i < 8 else (1 if i < 14 else 2)
                r = plib.crt(c3, 3, d5[i] if mm % 25 else (d5[i] + 5 * rnd.choice([0, 0, 0, rnd.randrange(5)])), 25 if mm % 25 == 0 else 5)
                q = 3 * (25 if mm % 25 == 0 else 5)
                r = plib.crt(r, q, r7[i], m7)
                q *= m7
                if mm % 11 == 0:
                    r = plib.crt(r, q, rnd.choice([0, 0, rnd.randrange(11)]), 11)
                els.append(r)
            check(els, n)
            bump('built, kind %s' % kind)
    elif mode == 'clause':
        # B one full group (6,4,4,2,2) at level 1 (or 2) of 5, k_X = (4,2,2,0,0) or (0,3,3,1,1): then n_Y is 8 exactly if
        # k_X = (4,2,2,0,0) and k_Z = (0,0,0,2,2), and 0 otherwise (what the proof of the clause gives).  Ten and twelve elements only.
        secs, seed = float(sys.argv[2]), int(sys.argv[3])
        rnd = random.Random(seed)
        s = (6, 4, 4, 2, 2)
        bym = {}
        while time.time() - T0 < secs:
            m = rnd.choice([35, 175, 175, 245, 385, 455, 1225, 1925])
            kX = rnd.choice([(4, 2, 2, 0, 0), (0, 3, 3, 1, 1)])
            rest = [v for v in range(5) for _ in range(s[v] - kX[v])]
            rnd.shuffle(rest)
            style = rnd.random()
            if style < 0.25 and kX == (4, 2, 2, 0, 0):
                rest = [3, 3, 4, 4] + [0, 0, 1, 1, 2, 2]  # Z = (0,0,0,2,2): the case n_Y = 8  (rest = Z then Y below)
            elif style < 0.5 and kX == (4, 2, 2, 0, 0):
                rest = [0, 0, 3, 4] + [1, 1, 2, 2, 3, 4]  # Z = (2,0,0,1,1): A^Y = (6,2,2,1,1)
            kZ = tuple(rest[:4].count(v) for v in range(5))
            d5 = [v for v in range(5) for _ in range(kX[v])] + rest[4:] + rest[:4]  # X (8), Y (6), Z (4)
            lvl2 = (m % 25 == 0)
            low = rnd.random() < 0.3 and lvl2  # the structure one level down (level 2 of 5)
            pr = []
            if m % 7 == 0:
                pr.append(49 if m % 49 == 0 else 7)
            if m % 11 == 0:
                pr.append(11)
            if m % 13 == 0:
                pr.append(13)
            els = [0] * 18
            mod = 1
            # 5-part
            if lvl2:
                if low:
                    r5 = [5 * x for x in d5]
                else:
                    sec = [rnd.randrange(5) for _ in range(18)]
                    k = rnd.random()
                    if k < 0.5:  # the elements of X u Z in c_1 on different second digits
                        a = 0
                        for i in list(range(8)) + list(range(14, 18)):
                            if d5[i] == 0:
                                sec[i] = a % 5
                                a += 1
                    elif k < 0.7:
                        sec = [0] * 18
                    r5 = [d5[i] + 5 * sec[i] for i in range(18)]
                q5 = 25
            else:
                r5 = d5[:]
                q5 = 5
            els = r5[:]
            mod = q5
            for p in pr:
                base = 7 if p == 49 else p
                k = rnd.random()
                rr = [rnd.randrange(base) for _ in range(18)]
                A = list(range(8)) + list(range(14, 18))  # X u Z
                if k < 0.3:      # the elements of X u Z in c_1 on different residues, the others on one more
                    per = list(range(base)); rnd.shuffle(per)
                    a = 0
                    for i in A:
                        if d5[i] == 0:
                            rr[i] = per[a % (base - 1)]
                            a += 1
                        else:
                            rr[i] = per[base - 1] if rnd.random() < 0.8 else rnd.randrange(base)
                elif k < 0.5:    # few values
                    vals = [rnd.randrange(base) for _ in range(2)]
                    rr = [rnd.choice(vals) for _ in range(18)]
                elif k < 0.65:   # by class of 5
                    dg = [rnd.randrange(base) for _ in range(5)]
                    rr = [dg[d5[i]] for i in range(18)]
                elif k < 0.75:
                    rr = [0] * 18
                if p == 49:
                    rr = [x + 7 * rnd.choice([0, 0, rnd.randrange(7)]) for x in rr] if rnd.random() < 0.5 else [7 * x for x in rr]
                els = [plib.crt(els[i], mod, rr[i], p) for i in range(18)]
                mod *= p
            X, Y, Z = els[0:8], els[8:14], els[14:18]
            nX = len(nset(Y + Z, m)[0])
            nY = len(nset(X + Z, m)[0])
            want = 8 if (kX == (4, 2, 2, 0, 0) and kZ == (0, 0, 0, 2, 2)) else 0
            bump('clause: multisets, k_X = %s' % (kX,))
            bym[m] = bym.get(m, 0) + 1
            if nX:
                bump('clause: with n_X != 0, n_Y = %d' % nY)
            if kZ == (2, 0, 0, 1, 1) and kX == (4, 2, 2, 0, 0):
                bump('clause: A^Y with the classes (6,2,2,1,1)')
            if nY != want:
                fails.append(('n_Y = %d where the proof of the clause gives %d (k_X = %s, k_Z = %s, n_X = %d)' % (nY, want, kX, kZ, nX), (m, els)))
            if nX and nY not in (0, 8):
                fails.append(('THE CLAUSE FAILS: n_X = %d, n_Y = %d' % (nX, nY), (m, els)))
        print('mode clause, seed %d; multisets by modulus: %s' % (seed, sorted(bym.items())))
    elif mode == 'tree':
        secs, seed = float(sys.argv[2]), int(sys.argv[3])
        rnd = random.Random(seed)
        sys.argv = ['r864.py', 'none']
        import r864  # its main() does nothing for this mode but print an empty report
        print('---- (the lines above are the empty report of the imported program) ----')
        big = 0
        tot = 0
        while time.time() - T0 < secs:
            n, els = r864.build(rnd)
            if n > 2835:
                continue
            r = r864.analyse(els, n, full=False)
            tot += 1
            X, Y = els[0:8], els[8:14]
            jx, cx = plib.split_of(X, n)
            jy, cy = plib.split_of(Y, n)
            sx = sorted((len(c) for c in cx), reverse=True) if cx else None
            ox = np.zeros(256, dtype=bool); oy = np.zeros(64, dtype=bool)
            for d in plib.divisors(n):
                ox |= plib.bad_at(X, n, d)
                oy |= plib.bad_at(Y, n, d)
            OX = int((ox & (ssum(8) != 0)).sum()); OY = int((oy & (ssum(6) != 0)).sum())
            shape = (sx == [4, 2, 2] and jy is not None and jx is not None and jy > jx and OX > 0 and OY > 0)
            if r['III'] > 1224:
                big += 1
                if not shape:
                    fails.append(("Remark E864'' (b): |III outside F_0| = %d without the shape" % r['III'], (n, els)))
            else:
                note('|III outside F_0| without the shape' if not shape else '|III outside F_0| at most 1224 with the shape', r['III'], (n, els))
        fails.extend(r864.fails)
        print('mode tree, seed %d: %d multisets with 3-trees (moduli up to 2835); |III outside F_0| > 1224 in %d, each with the shape asserted' % (seed, tot, big))
    elif mode == 'pc':
        for n, els in ((4725, [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595]),
                       (105, [30, 30, 30, 72, 72, 72, 9, 51, 43, 13, 73, 88, 28, 103, 2, 86, 44, 65])):
            X, Y, Z = els[0:8], els[8:14], els[14:18]
            j0, classes = plib.split_of(els, n)
            if sorted(map(sorted, classes)) != [POS['X'], POS['Y'], POS['Z']]:
                print('Z_%d %s: not arranged X, Y, Z; skipped' % (n, els))
                continue
            r = check(els, n)
            out = []
            for name, sub in (('N\'(Y u Z)', Y + Z), ('N\'(X u Z)', X + Z), ('N\'(X u Y)', X + Y)):
                dic, es = nset(sub, n)
                ds = sorted(set(es[t] for msk in dic.values() for t in range(len(es)) if (msk >> t) & 1))
                out.append('%s: %d signings, bad at the divisors prime to 3: %s' % (name, len(dic), ds))
            print('Z_%d %s:\n   n_X, n_Y, n_Z = %d, %d, %d; P_X, P_Y, P_Z = %d, %d, %d; |T_X|, |T_Y|, |T_Z| = %d, %d, %d; |S\'| = %d, |N\'| = %d, outside F_0 %d\n   %s\n   pairs that agree on the common class, whatever the divisors: %s'
                  % (n, els, r['nX'], r['nY'], r['nZ'], r['PX'], r['PY'], r['PZ'], r['tX'], r['tY'], r['tZ'], r['S'], r['N'], r['out'], '; '.join(out), (r['AX'], r['AY'], r['AZ'])))
    report()


main()
