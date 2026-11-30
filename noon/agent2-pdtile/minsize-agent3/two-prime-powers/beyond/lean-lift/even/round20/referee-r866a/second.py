# second.py -- second look: the trade of the row (8,6,6), from the definition (all signings, every divisor).
import numpy as np
from math import comb
import exact3 as ex


def p(k, s):
    if abs(s) > k or (k - s) % 2:
        return 0
    return comb(k, (k + s) // 2)


def FFval(kX, kY, kZ):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(len(kX)):
                s = 0
                for sig in range(-kX[c], kX[c] + 1):
                    s += p(kX[c], sig) * p(kY[c], sig - 2 * u) * p(kZ[c], sig - 2 * u2)
                prod *= s
            tot += prod
    return tot


def v5(d):
    v = 0
    while d % 5 == 0:
        d //= 5
        v += 1
    return v


def live5(A, n):
    """first live level of 5 of the multiset A (None if none), and the list of all live levels"""
    out = []
    for i in range(1, v5(n) + 1):
        groups = {}
        for b in A:
            groups.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(s) == 5 for s in groups.values()):
            out.append(i)
    return (out[0] if out else None), out


def union_data(A, n, nfirst):
    """A = first part (nfirst elements) + second part.  N'(A) from the definition at the divisors prime to 3."""
    m = len(A)
    divs = [d for d in ex.divisors(n) if d % 3]
    masks, sums, _ = ex.badmasks(A, n, divs)
    Np = (masks != 0) & (sums != 0)
    i1, lives = live5(A, n)
    N5 = np.zeros(len(masks), dtype=bool)
    if i1 is not None:
        N5 = (((masks >> divs.index(5 ** i1)) & 1) == 1) & (sums != 0)
    idx = np.nonzero(Np)[0]
    const = np.abs(sums) == m
    # the classes modulo 5^i1 (sizes) if all of A is one full group there
    sizes = None
    if i1 is not None and len(set(b % 5 ** (i1 - 1) for b in A)) == 1:
        cnt = {}
        for b in A:
            cnt[b % 5 ** i1] = cnt.get(b % 5 ** i1, 0) + 1
        sizes = tuple(sorted(cnt.values(), reverse=True))
    large = int(N5.sum()) > 20
    okK = okK1 = True
    if large:
        for s in idx:
            if not const[s]:
                for t, d in enumerate(divs):
                    if (int(masks[s]) >> t) & 1 and d > 1 and d % 5 ** i1:
                        okK1 = False
        for s in np.nonzero(const)[0]:
            for t, d in enumerate(divs):
                if (int(masks[s]) >> t) & 1 and d % 5 ** i1 == 0:
                    okK = False
    # largest number of members of N' with one given part on the first part / on the second part
    first = idx & ((1 << nfirst) - 1)
    second = idx >> nfirst
    cfirst = int(np.bincount(first).max()) if len(idx) else 0
    csecond = int(np.bincount(second).max()) if len(idx) else 0
    return dict(n=int(Np.sum()), N5=int(N5.sum()), i1=i1, lives=lives, large=large, sizes=sizes, okK=okK, okK1=okK1,
                cfirst=cfirst, csecond=csecond, nconst=int((Np & const).sum()))


def row(B, n, full=True):
    bad, tot = ex.whole20(B, n)
    j0, cls = ex.split3(B, n)
    assert tuple(len(c) for c in cls) == (8, 6, 6)
    F0 = tot == 0
    allbad = np.zeros_like(F0)
    N = np.zeros_like(F0)
    II = np.zeros_like(F0)
    III = np.zeros_like(F0)
    for d, M in bad.items():
        allbad |= M
        v = ex.v3(d)
        if v == 0:
            N |= M
        elif v == j0:
            II |= M
        elif v > j0:
            III |= M
    S = ex.signs(10)
    cs = []
    for c in cls:
        sa = sum((S[:, i] for i in c if i < 10), np.zeros(1024))
        sb = sum((S[:, i - 10] for i in c if i >= 10), np.zeros(1024))
        cs.append((sa[:, None] + sb[None, :]).astype(np.int64))
    sx, sy, sz = cs
    eq = (sx == sy) & (sy == sz)
    Sp = II & ~F0 & ~eq
    TX = Sp & (sx != sy) & (sx != sz)
    TY = Sp & (sy != sx) & (sy != sz)
    TZ = Sp & (sz != sx) & (sz != sy)
    X, Y, Z = ([B[i] for i in c] for c in cls)
    r = dict(j0=j0, total=int(allbad.sum()), outside=int((allbad & ~F0).sum()), E=int((eq & ~F0 & II).sum()), Eall=int((eq & ~F0).sum()),
             Sp=int(Sp.sum()), TX=int(TX.sum()), TY=int(TY.sum()), TZ=int(TZ.sum()), cover=bool(not (Sp & ~(TX | TY | TZ)).any()),
             III=int((III & ~F0).sum()), Np=int((N & ~F0).sum()),
             union4=int(((eq & ~F0 & II) | Sp | (III & ~F0) | (N & ~F0)).sum()))
    iB, livesB = live5(B, n)
    r['i5'] = iB
    r['one_group'] = False
    if iB is not None and len(set(b % 5 ** (iB - 1) for b in B)) == 1:
        r['one_group'] = True
        res = sorted(set(b % 5 ** iB for b in B))
        kv = lambda K: tuple(sum(1 for b in K if b % 5 ** iB == c) for c in res)
        r['kX'], r['kY'], r['kZ'] = kv(X), kv(Y), kv(Z)
        r['s'] = tuple(sorted((a + b + c for a, b, c in zip(r['kX'], r['kY'], r['kZ'])), reverse=True))
        r['FF_X'] = FFval(r['kX'], r['kY'], r['kZ'])
        r['FF_Y'] = FFval(r['kY'], r['kX'], r['kZ'])
        r['FF_Z'] = FFval(r['kZ'], r['kX'], r['kY'])
    if full:
        r['XY'] = union_data(X + Y, n, 8)
        r['XZ'] = union_data(X + Z, n, 8)
        r['YZ'] = union_data(Y + Z, n, 6)
    return r


def check(r, FAIL, tag=""):
    """every clause of Lemma S866+ (e), (f), (g) and of Theorem R866+ on one multiset; returns the case name"""
    def need(c, name):
        if not c:
            FAIL.append((name, tag))
    xy, xz, yz = r['XY'], r['XZ'], r['YZ']
    need(r['cover'], "S' = T_X u T_Y u T_Z")
    need(r['E'] == 27232 and r['Eall'] == 27232, 'E = 27232, inside II')
    need(r['III'] <= 4544, 'III <= 4544')
    need(r['union4'] == r['outside'], 'cover of Bad minus F_0')
    need(yz['n'] <= 8 and xy['n'] <= 34 and xz['n'] <= 34, 'N12: 8; N14: 34')
    need(r['Sp'] <= 468, "S' <= 468")
    need(r['Np'] <= 2178, "N' <= 2178")
    need(r['Sp'] + r['Np'] <= 2646 and r['outside'] <= 34422, 'R866+ (i)')
    nl = int(xy['large']) + int(xz['large'])
    s = r.get('s')
    if s == (12, 2, 2, 2, 2):
        need(r['Np'] <= 1842, 'N20 (b): 1842')
    if s == (4, 4, 4, 4, 4):
        need(r['Sp'] <= r['FF_X'] + 2 + r['FF_Y'] + r['FF_Z'] and r['Sp'] <= 66, '(g): FF_X + 2 + FF_Y + FF_Z <= 66')
        need(r['TX'] <= r['FF_X'] + 2 and r['TY'] <= r['FF_Y'] and r['TZ'] <= r['FF_Z'], '(g): the three terms')
        need(r['Sp'] + r['Np'] <= 2244 and r['outside'] <= 34020, 'R866+ (iv)')
    else:
        need(r['Np'] <= 2076, 'N20 (c): 2076 outside (4,4,4,4,4)')
    need(r['Sp'] + r['Np'] <= 2626 and r['outside'] <= 34402, 'R866+ (ii)')
    need(r['Sp'] + r['Np'] <= 2524 and r['outside'] <= 34300, 'R866+ (iii)')
    for u in (xy, xz):
        if u['large']:
            need(u['okK'], 'Claim K')
            need(u['okK1'], "Claim K'")
            need(u['sizes'] in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)), 'large: one full group (4,4,2,2,2) or (6,2,2,2,2)')
    if nl == 0:
        need(r['Sp'] <= 418, '(b): 418 if neither is large')
        return 'neither'
    if nl == 1:
        need(r['Sp'] <= 448, '(e): 448 if exactly one is large')
        big, small = (xy, xz) if xy['large'] else (xz, xy)
        # with X u Y large: T_Y <= n_YZ * b, T_X <= n_XZ * c
        if xy['large']:
            need(r['TY'] <= yz['n'] * xy['csecond'] and r['TX'] <= xz['n'] * xy['cfirst'], '(e): counts by a part')
        else:
            need(r['TZ'] <= yz['n'] * xz['csecond'] and r['TX'] <= xy['n'] * xz['cfirst'], '(e): counts by a part')
        return 'one'
    need(r['one_group'], '(c): both large => B one full group')
    need(r['TX'] <= r['FF_X'] + 2, '(f): T_X <= FF + 2')
    need(r['TY'] <= min(4 * xy['n'], 8 * xy['csecond']), '(f): T_Y <= min(4 n_XY, 8 b_Y)')
    need(r['TZ'] <= min(4 * xz['n'], 8 * xz['csecond']), '(f): T_Z <= min(4 n_XZ, 8 b_Z)')
    if r['Sp'] > 306:
        need(s == (12, 2, 2, 2, 2) and sorted(r['kX']) == [0, 2, 2, 2, 2], "(f): more than 306 only for (12,2,2,2,2), X the four classes of two")
    return 'both'
