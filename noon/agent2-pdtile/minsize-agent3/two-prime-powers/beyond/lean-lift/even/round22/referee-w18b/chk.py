# chk.py -- referee's clause checks, from the definitions (uses zc.py only)
import numpy as np, re
from zc import analyse, nprime, bad_at, divisors, factorize, sums_on, split3

T18 = '/home/agent3/lean/lift-check/even/round19/t18/result.final.md'

def t18_table():
    """the 37 rows of T18's table: split -> (equal sums, II other, III), second number where a row has a dagger"""
    rows = {}
    for line in open(T18, encoding='utf-8'):
        mt = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
        if not mt: continue
        split = tuple(int(x) for x in mt.group(1).split(','))
        if sum(split) != 18 or split in rows: continue
        cells = [c.strip() for c in mt.group(2).split('|')]
        def num(c):
            xs = [int(x) for x in re.findall(r'\d+', c)]
            return xs[-1] if ('†' in c and len(xs) > 1) else xs[0]
        rows[split] = (num(cells[0]), num(cells[1]), num(cells[2]))
    return rows

def crt(pairs):
    x, M = 0, 1
    for r, q in pairs:
        t = ((r - x) * pow(M, -1, q)) % q
        x += M * t; M *= q
    return x % M

def group5(U, mm):
    """the level i of 5 at which U first meets more than one class modulo 5^i, and the sorted sizes; None if never"""
    k5 = 0; t = mm
    while t % 5 == 0: t //= 5; k5 += 1
    for i in range(1, k5 + 1):
        cl = {}
        for u in U: cl[u % 5 ** i] = cl.get(u % 5 ** i, 0) + 1
        if len(cl) > 1:
            return i, tuple(sorted(cl.values(), reverse=True)), cl
    return None

def first_live5(U, mm):
    k5 = 0; t = mm
    while t % 5 == 0: t //= 5; k5 += 1
    for i in range(1, k5 + 1):
        groups = {}
        for u in U: groups.setdefault(u % 5 ** (i - 1), set()).add(u % 5 ** i)
        if any(len(s) == 5 for s in groups.values()): return i
    return None

def n5(U, mm):
    """(|N'(U)|, |N_5(U)|, N' array, per-divisor arrays): N_5 = signings outside F_0 bad at 5^(i_1), i_1 the first live level of 5"""
    nU, N, per = nprime(U, mm, sets=True)
    i1 = first_live5(U, mm)
    c5 = 0 if i1 is None else 2 * int(per[5 ** i1].sum())
    return nU, c5, N, per

def weightW(A, nD, mm):
    """R10's weight of A = C_10 u D (D = the last nD = 4 elements of A): sum over eta in N'(A) of 6, 4, 1"""
    nA, N, per = nprime(A, mm, sets=True)
    s = sums_on(len(A), set(range(len(A) - nD, len(A))))
    sN = np.abs(s[N])
    return nA, 2 * int(6 * (sN == 0).sum() + 4 * (sN == 2).sum() + 1 * (sN == 4).sum())

LISTS16 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]

def check18(C, n, table, stats, tag=''):
    """assert the clauses of Lemma 2, 3, Propositions 4, 5, 6, 12 and Theorem 8's row on one multiset; returns the record"""
    r = analyse(C, n)
    C = [c % n for c in C]
    split = r['split']; mm = n
    while mm % 3 == 0: mm //= 3
    fails = []
    def need(cond, what):
        if not cond: fails.append(what)
    need(r['Zlow'] == 0, 'Lemma 1: a witness below the split level')
    if len(split) == 3:
        need(r['Z_not_cover'] == 0 and r['ZII_not_E_Sp'] == 0, 'Lemma 1 cover')
        need(r['E_in_Z'] == r['E'], 'E not inside Z')
    cls = [[C[i] for i in idx] for idx in r['classes']]
    # Theorem 8 row
    big = {(6, 6, 6): 8468, (8, 6, 4): 8468, (10, 4, 4): 8458, (14, 2, 2): 8430}
    if split in big: bound = big[split]
    elif len(split) <= 1 or split == (17, 1): bound = 0
    elif len(split) == 2: bound = table[split][2]
    else: bound = sum(table[split])
    need(r['Z'] <= bound, 'THEOREM 8 row %s: |Z| = %d > %d' % (split, r['Z'], bound))
    key = ('maxZ', split)
    if r['Z'] > stats.get(key, (-1,))[0]: stats[key] = (r['Z'], bound, n, sorted(C))
    stats[('count', split)] = stats.get(('count', split), 0) + 1
    rec = dict(r); rec.pop('classes')
    if split == (14, 2, 2):
        C14, P, Pp = cls
        A, Ap = C14 + P, C14 + Pp
        nA, n5A, _, _ = n5(A, mm); nAp, n5Ap, _, _ = n5(Ap, mm)
        r14 = analyse(C14, n)
        rec.update(nA=nA, nAp=nAp, Z14=r14['Z'], split14=r14['split'])
        need(r['E'] <= 6006, '4(a) E'); need(r['sC'] <= min(nA, nAp), '4(a) s_C <= min n')
        need(nA <= 136 and nAp <= 136, 'N16 (e) 136')
        need(r['ZIII'] <= 4 * r14['Z'], 'Lemma 2 (b): Z_III <= 4 Z(C_14)')
        if r14['split'] == (10, 2, 2):
            D10, Q, Qp = [[C14[i] for i in idx] for idx in r14['classes']]
            nU, nUp = nprime(D10 + Q, mm), nprime(D10 + Qp, mm)
            Y = r14['sC']
            r10 = analyse(D10, n)
            need(r14['E'] <= 420, 'Lemma 3 E'); need(r14['ZIII'] <= 4 * r10['Z'] and r10['Z'] <= 38, 'Lemma 3 Z_III / 38')
            need(Y <= min(nU, nUp) <= 8, 'Lemma 3 Y'); need(r14['Z'] <= 572 + Y, 'Lemma 3 572 + Y')
            rec.update(Y14=Y, nU=nU, nUp=nUp)
        else:
            need(r14['Z'] <= 570, 'Lemma 3 570')
        if r['ZIII'] > 2288:
            gA, gAp = group5(A, mm), group5(Ap, mm)
            both = gA is not None and gAp is not None and gA[1] in LISTS16 and gAp[1] in LISTS16
            lim = 72 if both else 96
            need(r['sC'] <= lim, '4(b): Z_III > 2288 and s_C = %d > %d (both groups: %s)' % (r['sC'], lim, both))
            k = ('4b', both)
            if r['sC'] > stats.get(k, (-1,))[0]: stats[k] = (r['sC'], r['ZIII'], n, sorted(C))
        k = ('14: max s_C',)
        if r['sC'] > stats.get(k, (-1,))[0]: stats[k] = (r['sC'], r['ZIII'], r['Z'], n, sorted(C))
    if split == (10, 4, 4):
        C10, D, Dp = cls
        A, Ap = C10 + D, C10 + Dp
        nA, WA = weightW(A, 4, mm); nAp, WAp = weightW(Ap, 4, mm)
        _, n5A, _, _ = n5(A, mm); _, n5Ap, _, _ = n5(Ap, mm)
        r10 = analyse(C10, n)
        rec.update(nA=nA, nAp=nAp, WA=WA, WAp=WAp, n5A=n5A, n5Ap=n5Ap, Z10=r10['Z'])
        need(r['E'] == 6960, '5 E'); need(r10['Z'] <= 38, '5: Z(C_10) <= 38'); need(r['ZIII'] <= 36 * r10['Z'], 'Lemma 2 (b): 36 Z(C_10)')
        need(r['sC'] <= r['Sp'] <= min(WA, WAp), '5: S\' <= min W'); need(r['sC'] <= 130, '5(d): s_C = %d > 130' % r['sC'])
        need(nA <= 34 and nAp <= 34, 'N14 34')
        if n5A == 0: need(r['Sp'] <= 124, '5(b): N_5(A) empty and |S\'| = %d > 124' % r['Sp'])
        if n5Ap == 0: need(r['Sp'] <= 124, '5(b): N_5(A\') empty and |S\'| = %d > 124' % r['Sp'])
        if n5A == 0 or n5Ap == 0:
            k = ('10: max S\' with an N_5 empty',)
            if r['Sp'] > stats.get(k, (-1,))[0]: stats[k] = (r['Sp'], n, sorted(C))
        if r['Sp'] > 130:
            g = group5(C, mm)
            ok = g is not None and g[1] == (10, 2, 2, 2, 2) and len(set(x % 5 ** g[0] for x in D + Dp)) == 1 and g[2][(D[0]) % 5 ** g[0]] == 10
            need(ok, '5(c): |S\'| > 130 without the structure (10,2,2,2,2)'); need(r['sC'] <= 68, '5(c): s_C > 68')
        for k, v in ((('10: max s_C',), r['sC']), (('10: max S\'',), r['Sp'])):
            if v > stats.get(k, (-1,))[0]: stats[k] = (v, r['Z'], n, sorted(C))
    if split == (8, 6, 4):
        X, Y, Zo = cls
        nX, nY, nZ = nprime(Y + Zo, mm), nprime(X + Zo, mm), nprime(X + Y, mm)
        rec.update(nX=nX, nY=nY, nZ=nZ)
        need(r['E'] == 7056, '6 E'); need(r['ZIII'] <= 1248, '6: Z_III <= 1248')
        need(nX in (0, 2) and nY in (0, 4, 6, 8) and nZ <= 34 and nZ % 2 == 0, '6: values of n')
        need(r['Sp'] <= nY * nZ // 2 + nX * (nZ + nY) // 2, '6: product bound')
        need(r['Sp'] <= 164, '6: |S\'| = %d > 164' % r['Sp'])
        if nX == 0: need(r['Sp'] <= 128, '6: n_X = 0 and |S\'| = %d > 128' % r['Sp'])
        for k, v in ((('8: max s_C',), r['sC']), (('8: max S\'',), r['Sp'])):
            if v > stats.get(k, (-1,))[0]: stats[k] = (v, (nX, nY, nZ), r['Z'], n, sorted(C))
        k = ('8: max S\' by (nX,nY,nZ)', nX, nY, nZ)
        if r['Sp'] > stats.get(k, (-1,))[0]: stats[k] = (r['Sp'], r['sC'])
    # Proposition 12
    g = group5(C, mm)
    if g is not None and len(g[1]) == 5 and all(s % 2 == 0 for s in g[1]):
        b12 = {(4, 4, 4, 4, 2): 8440, (6, 4, 4, 2, 2): 8464}.get(g[1], 8468)
        need(r['Z'] <= b12, 'PROPOSITION 12 %s: |Z| = %d > %d' % (g[1], r['Z'], b12))
        k = ('12', g[1])
        if r['Z'] > stats.get(k, (-1,))[0]: stats[k] = (r['Z'], b12, split, n, sorted(C))
        k = ('12 by split', g[1], split)
        if r['Z'] > stats.get(k, (-1,))[0]: stats[k] = (r['Z'], r.get('sC'))
    if fails:
        print('FAILURE', tag, n, sorted(C), fails, rec, flush=True)
        stats['failures'] = stats.get('failures', 0) + 1
    return rec

def check14(D, n, t14, stats):
    """Lemma 3 on fourteen elements alone"""
    r = analyse(D, n)
    D = [d % n for d in D]
    split = r['split']; mm = n
    while mm % 3 == 0: mm //= 3
    fails = []
    stats[('count', split)] = stats.get(('count', split), 0) + 1
    if r['Zlow'] != 0: fails.append('Lemma 1')
    if split == (10, 2, 2):
        D10, Q, Qp = [[D[i] for i in idx] for idx in r['classes']]
        nU, nUp = nprime(D10 + Q, mm), nprime(D10 + Qp, mm)
        r10 = analyse(D10, n)
        Y = r['sC']
        if not (r['E'] <= 420): fails.append('E')
        if not (r['ZIII'] <= 4 * r10['Z'] and r10['Z'] <= 38 and r['ZIII'] <= 152): fails.append('Z_III')
        if not (Y <= min(nU, nUp) <= 8): fails.append('Y <= min n <= 8: %d %d %d' % (Y, nU, nUp))
        if not (r['Z'] <= 572 + Y): fails.append('572 + Y')
        bound = 580
        k = ('max Y',)
        if Y > stats.get(k, (-1,))[0]: stats[k] = (Y, r['Z'], n, sorted(D))
    else:
        bound = 570
        if not (r['Z'] <= 570): fails.append('570: %d' % r['Z'])
    # T14's columns read as bounds for II \ F_0 and III \ F_0
    if split in t14:
        c2, c3 = t14[split]
        if len(split) == 3 and r['II_noF0'] > c2: fails.append('T14 column II \\ F_0: %d > %d' % (r['II_noF0'], c2))
        if r['III_noF0'] > c3: fails.append('T14 column III \\ F_0: %d > %d' % (r['III_noF0'], c3))
    k = ('maxZ', split)
    if r['Z'] > stats.get(k, (-1,))[0]: stats[k] = (r['Z'], bound, n, sorted(D))
    if fails:
        print('FAILURE14', n, sorted(D), split, fails, {k: v for k, v in r.items() if k != 'classes'}, flush=True)
        stats['failures'] = stats.get('failures', 0) + 1
    return r

# T14's two columns, typed from its table (the bracketed numbers of (10,2,2): II \ F_0 and III \ F_0 themselves)
T14COL = {(14,): (0, 0), (13, 1): (0, 0), (12, 2): (16, 308), (12, 1, 1): (330, 0), (11, 3): (0, 468), (11, 2, 1): (0, 0),
          (10, 4): (12, 240), (10, 3, 1): (276, 0), (10, 2, 2): (436, 160), (9, 5): (52, 570), (9, 4, 1): (254, 0),
          (9, 3, 2): (176, 252), (8, 6): (0, 316), (8, 5, 1): (260, 0), (8, 4, 2): (460, 96), (8, 3, 3): (276, 172),
          (7, 7): (64, 462), (7, 6, 1): (280, 0), (7, 5, 2): (104, 256), (7, 4, 3): (312, 216), (6, 6, 2): (450, 120),
          (6, 5, 3): (260, 232), (6, 4, 4): (494, 72), (5, 5, 4): (338, 192)}
