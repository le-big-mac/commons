"""Referee's test of Remark P / Lemma A22 on a class X of twelve and a class Y of six: the proof's set counted from the
definition (ref_lib.pair_count) and held against the number of its case; every quoted statement asserted on the way.
A failure is RECORDED (printed with the multisets) and does not stop the run."""
import sys, time, random
import numpy as np
import ref_lib as L

T12 = {(12,): (0, 0, 8), (11, 1): (0, 0, 8), (10, 2): (4, 80, 92), (9, 3): (0, 126, 134), (8, 4): (0, 48, 56), (7, 5): (16, 128, 152),
       (6, 6): (0, 84, 92), (10, 1, 1): (92, 0, 100), (9, 2, 1): (0, 0, 8), (8, 3, 1): (78, 0, 86), (8, 2, 2): (114, 32, 154),
       (7, 4, 1): (70, 0, 78), (7, 3, 2): (26, 72, 106), (6, 5, 1): (80, 0, 88), (6, 4, 2): (120, 24, 152), (6, 3, 3): (78, 48, 134),
       (5, 5, 2): (32, 64, 104), (5, 4, 3): (80, 60, 148), (4, 4, 4): (130, 0, 138)}
II12 = {(10, 1, 1): 184, (9, 2, 1): 0, (8, 3, 1): 208, (7, 4, 1): 256, (6, 5, 1): 80, (8, 2, 2): 508, (7, 3, 2): 256, (6, 4, 2): 420,
        (6, 3, 3): 208, (5, 5, 2): 256, (5, 4, 3): 256, (4, 4, 4): 346}
C2B = {(8, 2, 2): 3112, (6, 4, 2): 3072, (4, 4, 4): 3032, (7, 5): 2992, (5, 4, 3): 2992, (9, 3): 2904, (10, 2): 2848, (6, 3, 3): 2696,
       (6, 6): 2648, (7, 3, 2): 2184, (5, 5, 2): 2176, (8, 4): 1896, (10, 1, 1): 1840, (6, 5, 1): 1600, (8, 3, 1): 1560, (7, 4, 1): 1400,
       (11, 1): 0, (9, 2, 1): 0}
K6Z = {(6,): 0, (5, 1): 0, (3, 2, 1): 0, (4, 2): 12, (3, 3): 2, (4, 1, 1): 0, (2, 2, 2): 8}
K6O = {(6,): 0, (5, 1): 0, (3, 2, 1): 0, (4, 2): 0, (3, 3): 2, (4, 1, 1): 2, (2, 2, 2): 2}
S8M = {(6, 2): 40, (5, 3): 6, (6, 1, 1): 8, (4, 3, 1): 0, (4, 2, 2): 24, (3, 3, 2): 4}
S8O0 = [(8,), (7, 1), (4, 4), (5, 2, 1)]
B = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344}

FAIL = []
STAT = {}
NCHK = [0]


def fail(msg, X, Y, n):
    FAIL.append((msg, n, list(X), list(Y)))
    print('FAILURE: %s :: Z_%d X = %s Y = %s' % (msg, n, sorted(X), sorted(Y)), flush=True)


def popc(x):
    return bin(int(x)).count('1')


def facts6(Y, M, X=None, n=None, name='Y'):
    my = L.masks(Y, M)
    sy = L.sums(len(Y))
    jY, spY, _ = L.split(Y, M)
    O = [i for i in range(64) if sy[i] != 0 and my[i]]
    lev = set()
    for i in O:
        lev |= set(M.levels(int(my[i])))
    vY = None
    if O:
        if len(O) > 2 or len(lev) != 1:
            fail('Fact K (i) for %s: |O| = %d, levels %s' % (name, len(O), sorted(lev)), X or [], Y, M.n)
        vY = min(lev)
        if jY is None or vY < jY:
            fail('Fact K (i) for %s: level below the split level' % name, X or [], Y, M.n)
        if spY not in ((2, 2, 2), (4, 1, 1), (3, 3)):
            fail('Fact K (i) for %s: 3-split %s with O not empty' % (name, spY), X or [], Y, M.n)
    Zge = 0
    if jY is not None:
        Zge = sum(1 for i in range(64) if sy[i] == 0 and (int(my[i]) & M.GE[jY]))
        # Fact K (iii): sum 0, bad at d = 3^v e with v >= j_Y, not bad at e  ==>  O not empty and v = v_Y
        for i in range(64):
            if sy[i] == 0:
                mk = int(my[i])
                for k in range(len(M.divs)):
                    if M.v[k] >= jY and (mk >> k) & 1 and not (mk >> M.e_idx[k]) & 1:
                        if not O or M.v[k] != vY or spY not in ((2, 2, 2), (3, 3)):
                            fail('Fact K (iii) for %s' % name, X or [], Y, M.n)
    if Zge > K6Z[spY] or len(O) > K6O[spY] or (O and Zge > 8):
        fail('Lemma K6 for %s: 3-split %s, |O| = %d, |Z>=| = %d' % (name, spY, len(O), Zge), X or [], Y, M.n)
    return dict(m=my, s=sy, j=jY, sp=spY, O=O, v=vY, Z=Zge)


def facts8(C, M, X, Y):
    mc = L.masks(C, M)
    sc = L.sums(8)
    j8, sp8, _ = L.split(C, M)
    O = [i for i in range(256) if sc[i] != 0 and mc[i]]
    levs = []
    for i in O:
        lv = M.levels(int(mc[i]))
        if len(lv) != 1 or j8 is None or lv[0] < j8:
            fail('Lemma L8: a signing of O(X_8) with levels %s, j_8 = %s' % (lv, j8), X, Y, M.n)
        levs.append(min(lv))
    if len(O) > 8:
        fail('Lemma L8/S8: |O(X_8)| = %d' % len(O), X, Y, M.n)
    if O and sp8 in S8O0:
        fail('Lemma S8: O not empty for %s' % (sp8,), X, Y, M.n)
    Mge = 0
    if j8 is not None:
        Mge = sum(1 for i in range(256) if sc[i] == 0 and (int(mc[i]) & M.GE[j8]))
        if sp8 in S8M and Mge > S8M[sp8]:
            fail('Lemma S8: M = %d for %s' % (Mge, sp8), X, Y, M.n)
        if sp8 == (6, 1, 1) and Mge + len(O) > 8:
            fail('Lemma S8: |O| + M for (6,1,1)', X, Y, M.n)
    if O:
        mC = min(levs)
        z = sum(1 for i in range(256) if sc[i] == 0 and (int(mc[i]) & M.GE[mC]))
        if z > 24:
            fail('Lemma L8: %d signings of sum 0 bad from m_C on' % z, X, Y, M.n)
        if Mge > 40:
            fail('Lemma S8: M = %d > 40 with O not empty' % Mge, X, Y, M.n)
    return dict(m=mc, s=sc, j=j8, sp=sp8, O=O, levs=levs)


def facts5(T, M, X, Y):
    mt = L.masks(T, M)
    st = L.sums(5)
    j5, sp5, parts = L.split(T, M)
    S = []
    v5 = None
    for i in range(32):
        mk = int(mt[i])
        if not mk:
            continue
        lv = M.levels(mk)
        if abs(st[i]) == 5:
            # kind (N): bad at d only if no split level or v < j_T, and then bad at e
            for k in range(len(M.divs)):
                if (mk >> k) & 1:
                    if (j5 is not None and M.v[k] >= j5) or not (mk >> M.e_idx[k]) & 1:
                        fail('Fact 5 (N)', X, Y, M.n)
        else:
            S.append(i)
            if abs(st[i]) != 3 or sp5 not in ((3, 1, 1), (3, 2)) or len(lv) != 1:
                fail('Fact 5 (S): sum %d, 3-split %s, levels %s' % (st[i], sp5, lv), X, Y, M.n)
            if sp5 == (3, 1, 1):
                want = j5
            elif sp5 == (3, 2):
                want = L.split([T[i2] for i2 in parts[0]], M)[0]
            else:
                want = None
            if lv[0] != want or (sp5 == (3, 2) and not want > j5):
                fail('Fact 5 (S): level %s, v_T %s' % (lv, want), X, Y, M.n)
            v5 = lv[0]
    if len(S) > 6:
        fail('Fact 5: %d signings of kind (S)' % len(S), X, Y, M.n)
    return dict(m=mt, s=st, j=j5, sp=sp5, S=S, v=v5)


def check(X, Y, n, M=None, direct=False):
    M = M or L.Mod(n)
    NCHK[0] += 1
    mx = L.masks(X, M)
    sx = L.sums(12)
    fy = facts6(Y, M, X, n)
    my, sy = fy['m'], fy['s']
    cnt = L.pair_count(mx, sx, my, sy, M)
    if direct:
        c2 = L.pair_count_direct(X, Y, n)
        if c2 != cnt:
            fail('the two counts of the pairs differ: %d and %d' % (cnt, c2), X, Y, n)
    jX, spX, parts = L.split(X, M)
    nz = sx != 0
    P0 = M.Vm[0]
    Np = int(((mx & P0) != 0)[nz].sum())
    Nall = int(((mx & P0) != 0).sum())
    Oall = int((mx != 0)[nz].sum())
    if jX is not None:
        IIm = M.Vm[jX]
        IIIm = M.GE[jX + 1]
        IIall = int(((mx & IIm) != 0).sum())
        IIout = int(((mx & IIm) != 0)[nz].sum())
        IIIout = int(((mx & IIIm) != 0)[nz].sum())
        Ostar = int(((mx & M.GE[jX]) != 0)[nz].sum())
    else:
        IIall = IIout = IIIout = Ostar = 0
    # the quoted statements on X
    t2, t3, tall = T12[spX]
    if IIout > t2 or IIIout > t3 or Oall > tall or Oall > 154 or Np > 8:
        fail('T12 Theorem A, row %s: II out %d (%d), III out %d (%d), Bad out %d (%d), N\' %d' % (spX, IIout, t2, IIIout, t3, Oall, tall, Np), X, Y, n)
    if IIall > 924 + Np or (len(spX) == 3 and IIall > II12[spX]) or Nall > 924 + Np:
        fail('Fact II12, %s: |II| = %d, N\' = %d' % (spX, IIall, Np), X, Y, n)
    if len(spX) == 2 and jX is not None:
        # two classes: II(X) inside N(X)
        if int((((mx & IIm) != 0) & ((mx & P0) == 0)).sum()):
            fail('Fact II12: two classes, II not inside N', X, Y, n)
    aX = t2 + t3
    if Ostar > aX or Ostar + 0 > 146:
        fail('|O*(X)| = %d above a_X = %d' % (Ostar, aX), X, Y, n)
    # the case
    fine = None
    if not fy['O']:
        case = 'C1'
        bound = min(20 * Ostar, 2920)
    elif jX is None or fy['v'] <= jX:
        case = 'C2a Y=%s%s' % (fy['sp'], '' if Np else ' N\'(X) empty')
        bound = 2 * (924 + Np) + fy['Z'] * Oall
        bound = min(bound, 3096 if Np else 1848 + 8 * 146)
    else:
        vY, jY = fy['v'], fy['j']
        bound = C2B[spX]
        case = 'C2b X=%s' % (spX,)
        if spX == (8, 2, 2):
            C8 = [X[i] for i in parts[0]]
            f8 = facts8(C8, M, X, Y)
            base = 2280 if IIout > 112 else 2240
            if IIout > 112:
                # only if N'(X_8 u P) and N'(X_8 u P') are not empty
                for pp in (parts[1], parts[2]):
                    A10 = C8 + [X[i] for i in pp]
                    m10 = L.masks(A10, M)
                    s10 = L.sums(10)
                    if not int((((m10 & P0) != 0) & (s10 != 0)).sum()):
                        fail('(8,2,2): |II out| > 112 with N\'(X_8 u P) empty', X, Y, n)
            M0 = sum(1 for i in range(256) if f8['s'][i] == 0 and (int(f8['m'][i]) & M.Vm[vY]))
            per = sum(80 if a < jY else 40 for a in f8['levs'])
            fine = 20 * IIout + per + 8 * M0
            if not f8['O']:
                sub = '(i) O(X8) empty'
                bound = base + 560
            elif min(f8['levs']) < jY:
                sub = '(ii) a level of O(X8) below j_Y'
                bound = base + 640 + 192
            elif f8['j'] is None or vY < f8['j']:
                sub = '(iii) v_Y < j_8'
                bound = base + 256 + 560
            else:
                sub = '(iii) v_Y >= j_8'
                bound = base + 320 + 320
            case += ' ' + sub + (' II>112' if IIout > 112 else '')
        elif spX == (6, 4, 2):
            C6 = [X[i] for i in parts[0]]
            f6 = facts6(C6, M, X, n, name='X_6')
            if not f6['O']:
                sub = '(i) O(X6) empty'
                bound = 2880
            elif f6['v'] < jY:
                sub = '(ii) v_6 < j_Y'
                bound = 3072
            else:
                sub = '(iii) v_6 >= j_Y'
                bound = 3072
            case += ' ' + sub
        elif spX == (7, 5):
            C5 = [X[i] for i in parts[1]]
            f5 = facts5(C5, M, X, Y)
            if f5['S'] and f5['v'] == vY:
                sub = '(i) v_5 = v_Y'
                bound = 2352
            else:
                sub = '(ii) otherwise'
                bound = 2992
            case += ' ' + sub
        elif spX == (5, 4, 3) or spX == (5, 5, 2):
            facts5([X[i] for i in parts[0]], M, X, Y)
    if cnt > bound or cnt > 3112 or (fine is not None and cnt > fine):
        fail('PAIRS ABOVE THE NUMBER OF THE CASE: %d pairs, case %s, number %d, fine %s' % (cnt, case, bound, fine), X, Y, n)
    # clause (b) in the form on two classes: more than 3072 only if (C2a with N'(X) not empty) or ((8,2,2), C2b, II out > 112)
    if cnt > 3072 and not ((case.startswith('C2a') and Np) or (case.startswith('C2b X=(8, 2, 2)') and IIout > 112)):
        fail('clause (b): %d pairs in case %s' % (cnt, case), X, Y, n)
    st = STAT.setdefault(case, [0, 0, 0, None])
    st[0] += 1
    if cnt > st[1] or st[3] is None:
        st[1] = cnt
        st[2] = bound
        st[3] = (n, sorted(X), sorted(Y))
    return cnt, case, dict(Np=Np, Oall=Oall, Ostar=Ostar, IIout=IIout, IIIout=IIIout, IIall=IIall, bound=bound, fine=fine)


def report(full=True):
    print('pairs (X, Y) checked: %d; failures: %d' % (NCHK[0], len(FAIL)))
    for k in sorted(STAT, key=lambda k: -STAT[k][1]):
        st = STAT[k]
        print('  %-60s checked %6d  largest %5d  number there %5d%s' % (k, st[0], st[1], st[2], '  MET' if st[1] == st[2] else ''))
        if full:
            print('      at Z_%d X = %s Y = %s' % st[3])
    sys.stdout.flush()


def crt(r, q, x, m):
    return (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m)


# ---------- generators (mine) ----------
def tree(size, level, K, rng, pstop, pskip, even):
    """offsets modulo 3^K of `size` elements on a random 3-tree; leaves are blocks of equal elements"""
    if size == 1 or level >= K or (rng.random() < pstop and level > 0):
        return [0] * size
    if rng.random() < pskip:
        t = rng.randrange(3)
        return [t * 3 ** level + x for x in tree(size, level + 1, K, rng, pstop, pskip, even)]
    # split into two or three parts
    k = 3 if (size >= 3 and rng.random() < 0.6) else 2
    for _ in range(50):
        cuts = sorted(rng.sample(range(1, size), k - 1))
        parts = [b - a for a, b in zip([0] + cuts, cuts + [size])]
        if not even or all(p % 2 == 0 for p in parts) or rng.random() < 0.15:
            break
    digs = rng.sample(range(3), k)
    out = []
    for p, t in zip(parts, digs):
        out += [t * 3 ** level + x for x in tree(p, level + 1, K, rng, pstop, pskip, even)]
    return out


def residues(offs, m, rng):
    """residues modulo m (prime to 3) for the elements: by block of equal 3-adic offset, by element, or all equal"""
    if m == 1:
        return [0] * len(offs)
    mode = rng.random()
    pal = rng.sample(range(m), min(m, rng.choice([1, 2, 3, 5, 5, 7])))
    if mode < 0.2:
        return [pal[0]] * len(offs)
    if mode < 0.75:
        mp = {}
        return [mp.setdefault(o, rng.choice(pal)) for o in offs]
    if mode < 0.9:
        # distinct residues along the distinct offsets (full groups)
        mp = {}
        ds = sorted(set(offs))
        rng.shuffle(ds)
        for i, o in enumerate(ds):
            mp[o] = pal[i % len(pal)]
        return [mp[o] for o in offs]
    return [rng.choice(pal) for _ in offs]


def gen(rng, K, m):
    q = 3 ** K
    ox = tree(12, 0, K, rng, rng.choice([0.05, 0.2, 0.4]), rng.choice([0.0, 0.2, 0.5]), rng.random() < 0.6)
    r = rng.random()
    if r < 0.55:
        # Y three pairs split at one level
        lv = rng.randrange(K)
        base = sum(rng.randrange(3) * 3 ** i for i in range(lv))
        oy = []
        for t in range(3):
            hi = sum(rng.randrange(3) * 3 ** i for i in range(lv + 1, K)) if rng.random() < 0.5 else 0
            oy += [base + t * 3 ** lv + hi] * 2
    elif r < 0.7 and K >= 2:
        # (3,3): two classes of three with one common split level
        lv = rng.randrange(K - 1)
        l2 = rng.randrange(lv + 1, K)
        oy = []
        for t in rng.sample(range(3), 2):
            oy += [t * 3 ** lv + u * 3 ** l2 for u in range(3)]
    elif r < 0.8:
        lv = rng.randrange(K)
        oy = [0] * 4 + [3 ** lv, 2 * 3 ** lv]
    else:
        oy = tree(6, 0, K, rng, 0.2, 0.3, rng.random() < 0.5)
    rx = residues(ox, m, rng)
    ry = residues(oy, m, rng)
    X = [crt(o, q, a, m) for o, a in zip(ox, rx)]
    Y = [crt(o, q, a, m) for o, a in zip(oy, ry)]
    return X, Y


def main():
    mode = sys.argv[1]
    if mode == 'named':
        q = 81
        x3 = [0, 27, 3, 6, 1, 2]
        x5 = [0, 1, 2, 3, 4, 4]
        X = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)]
        for y5 in ([0, 0, 0], [0, 1, 2]):
            Y = [crt(r, q, a, 5) for r, a in zip([0, 9, 18], y5) for _ in (0, 1)]
            print('the pair of the text (Y modulo 5: %s):' % y5, check(X, Y, 405, direct=True), 'X =', X, 'Y =', Y)
        X0 = [crt(r, q, 0, 5) for r in x3 for _ in (0, 1)]
        Y = [crt(r, q, 0, 5) for r in [0, 9, 18] for _ in (0, 1)]
        print('all congruent modulo 5:', check(X0, Y, 405, direct=True))
        # mine: case (C2a) with Y splitting BELOW the split level of X
        q = 243
        x3 = [0, 81, 9, 18, 3, 6]          # X in one class modulo 3, (8,2,2) at level 2... (levels shifted by one)
        x3 = [3 * r for r in [0, 27, 3, 6, 1, 2]]
        X = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)]
        for y3, y5 in (([0, 1, 2], [0, 0, 0]), ([0, 1, 2], [0, 1, 2]), ([0, 82, 164], [0, 0, 0]), ([0, 3, 6], [0, 0, 0]), ([0, 3, 6], [0, 1, 2])):
            Y = [crt(r, q, a, 5) for r, a in zip(y3, y5) for _ in (0, 1)]
            print('mine, Y three pairs at 3-adic %s, modulo 5 %s:' % (y3, y5), check(X, Y, 1215, direct=True))
        # Y three parallel pairs: a signing of sum 0 bad at 3^j 5 and not at 5
        for a, b in ((0, 1), (0, 2)):
            Y = [crt(t, q, c, 5) for t in (0, 1, 2) for c in (a, b)]
            print('mine, Y three parallel pairs (classes %d, %d modulo 5):' % (a, b), check(X, Y, 1215, direct=True))
        report()
        return
    seed = int(sys.argv[2])
    secs = float(sys.argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    mods = {}
    choices = [(2, 1), (3, 1), (4, 1), (2, 5), (3, 5), (4, 5), (3, 7), (2, 35), (3, 35), (2, 7), (5, 1), (5, 5), (2, 25), (3, 11), (2, 55)]
    weights = [1, 2, 3, 3, 6, 6, 3, 2, 2, 2, 2, 3, 1, 1, 1]
    k = 0
    while time.time() - t0 < secs:
        K, m = rng.choices(choices, weights)[0]
        n = 3 ** K * m
        M = mods.get(n) or mods.setdefault(n, L.Mod(n))
        X, Y = gen(rng, K, m)
        check(X, Y, n, M, direct=(k % 200 == 0))
        k += 1
    print('mode %s seed %d: %.0f seconds' % (mode, seed, time.time() - t0))
    report()


if __name__ == '__main__':
    main()
