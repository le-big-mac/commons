# Referee of R16b (main copy): the pieces of a multiset of twenty elements with first split (16,2,2),
# counted from the definition (all signings, every divisor, exact: integer coordinates modulo Phi_d;
# a hash filter and then exact verification of every survivor).  cyclo() is copy B's (fb/exlib.py).
import sys, os
import numpy as np
from math import gcd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fb'))
import exlib

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k

def rows_for(B, d):
    # coordinates of X^(b mod d) modulo Phi_d for the elements of B only
    if d == 1:
        return np.ones((len(B), 1), dtype=np.int64)
    phi = exlib.cyclo(d)
    k = len(phi) - 1
    low = np.array(phi[:k], dtype=np.int64)
    need = sorted(set(b % d for b in B))
    out = {}
    cur = np.zeros(k, dtype=np.int64)
    cur[0] = 1
    r = 0
    for t in need:
        while r < t:
            top = cur[k - 1]
            nxt = np.empty(k, dtype=np.int64)
            nxt[0] = 0
            nxt[1:] = cur[:-1]
            if top:
                nxt -= top * low
            cur = nxt
            r += 1
        out[t] = cur.copy()
    return np.array([out[b % d] for b in B], dtype=np.int64)

_rng = np.random.default_rng(777001)

def bad_half(B, d):
    # boolean array over the signings with element 0 positive: index h, FULL index = 2h, bit j of the full
    # index set means element j is negative.  True where the signing is bad at d (exactly).
    m = len(B)
    R = rows_for(B, d)
    w = _rng.integers(-(1 << 20), 1 << 20, size=R.shape[1], dtype=np.int64)
    h = R @ w
    vals = np.array([h[0]], dtype=np.int64)
    for j in range(1, m):
        vals = np.concatenate((vals + h[j], vals - h[j]))
    idx = np.nonzero(vals == 0)[0]
    res = np.zeros(1 << (m - 1), dtype=bool)
    if len(idx) == 0:
        return res
    step = max(1, 4000000 // (R.shape[1] * m))
    ar = np.arange(m, dtype=np.int64)
    for a in range(0, len(idx), step):
        sub = idx[a:a + step]
        full = sub << 1
        S = 1 - 2 * ((full[:, None] >> ar[None, :]) & 1)
        V = S @ R
        res[sub[~V.any(axis=1)]] = True
    return res

def bad_table(B, n):
    return {d: bad_half(B, d) for d in divisors(n)}

def split3(M, n):
    # split level j (least j with more than one class modulo 3^j) and the classes (lists of positions), largest first
    a = vp(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for pos, b in enumerate(M):
            cl.setdefault(b % 3 ** j, []).append(pos)
        if len(cl) > 1:
            cls = sorted(cl.values(), key=lambda c: (-len(c), c))
            return j, cls
    return None, [list(range(len(M)))]

def live(M, p, i):
    g = {}
    for b in M:
        g.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
    return any(len(s) == p for s in g.values())

def top_live(M, d):
    f = exlib.factor(d)
    return all(live(M, p, k) for p, k in f.items())

def one_group5(M, n, sizes):
    # is M one full group of 5 with the given sorted sizes at some level i?  returns i or None
    for i in range(1, vp(n, 5) + 1):
        if len(set(b % 5 ** (i - 1) for b in M)) != 1:
            return None
        cl = {}
        for b in M:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) == 1:
            continue
        if len(cl) == 5 and sorted(cl.values(), reverse=True) == list(sizes):
            return i
        return None
    return None

def popc(x):
    x = x.astype(np.int64)
    c = np.zeros(x.shape, dtype=np.int64)
    while x.any():
        c += x & 1
        x >>= 1
    return c

def sums(full, positions):
    # sum of the signs on the positions (bit set = negative)
    msk = 0
    for p in positions:
        msk |= 1 << p
    return len(positions) - 2 * popc(full & msk)

def orr(tab, ds, size):
    r = np.zeros(size, dtype=bool)
    for d in ds:
        r |= tab[d]
    return r

ROW = {(16,): 0, (15, 1): 0, (14, 2): 1228, (13, 3): 1886, (12, 4): 924, (11, 5): 2092, (10, 6): 1384, (9, 7): 2028,
       (8, 8): 1184, (14, 1, 1): 1202, (13, 2, 1): 0, (12, 3, 1): 990, (12, 2, 2): 2202, (11, 4, 1): 932,
       (11, 3, 2): 1630, (10, 5, 1): 920, (10, 4, 2): 2208, (10, 3, 3): 1654, (9, 6, 1): 1016, (9, 5, 2): 1508,
       (9, 4, 3): 1892, (8, 7, 1): 910, (8, 6, 2): 2168, (8, 5, 3): 1748, (8, 4, 4): 2168, (7, 7, 2): 1262,
       (7, 6, 3): 1768, (7, 5, 4): 1806, (6, 6, 4): 2208, (6, 5, 5): 1780}

def pieces(B, n, want_sub=True):
    """B: list of twenty elements of Z_n with first split (16,2,2).  Returns (info, fails)."""
    fails = []
    j0, cls = split3(B, n)
    assert [len(c) for c in cls] == [16, 2, 2], [len(c) for c in cls]
    order = cls[0] + cls[1] + cls[2]
    B = [B[i] for i in order]                       # C first, then P, then P'
    C, P, P1 = B[:16], B[16:18], B[18:20]
    divs = divisors(n)
    tab = bad_table(B, n)
    H = 1 << 19
    full = np.arange(H, dtype=np.int64) << 1
    F0 = tab[1]
    N = orr(tab, [d for d in divs if d % 3], H)
    II = orr(tab, [d for d in divs if vp(d, 3) == j0], H)
    III = orr(tab, [d for d in divs if vp(d, 3) > j0], H)
    LOW = orr(tab, [d for d in divs if 0 < vp(d, 3) < j0], H)
    ALL = orr(tab, divs, H)
    if (LOW & ~N).any():
        fails.append('LemmaT-low')
    sC = sums(full, range(16)); sP = sums(full, [16, 17]); sP1 = sums(full, [18, 19])
    eq3 = (sC == sP) & (sP == sP1)
    T = II & ~F0 & eq3
    S1 = II & ~F0 & ~eq3
    NP = N & ~F0
    S = S1 & ~NP
    W = III & ~F0 & ~NP
    info = {}
    info['j0'] = j0
    info['BAD'] = 2 * int((ALL & ~F0).sum())
    info['F0'] = 2 * int(F0.sum())
    info['T'] = 2 * int(T.sum()); info['S1'] = 2 * int(S1.sum()); info['S'] = 2 * int(S.sum())
    info['W'] = 2 * int(W.sum()); info['NP'] = 2 * int(NP.sum())
    cover = T | S | W | NP
    if ((ALL & ~F0) & ~cover).any():
        fails.append('cover')
    if info['T'] != 22880:
        fails.append('T')
    # the count by least divisor
    least = {}
    seen = F0.copy()
    for d in divs[1:]:
        new = tab[d] & ~seen
        k = 2 * int(new.sum())
        if k:
            least[d] = k
        seen |= tab[d]
    info['least'] = least
    # E(B), Pure
    E = orr(tab, [d for d in divs if d > 1 and gcd(d, 15) == 1], H) & ~F0
    info['E'] = 2 * int(E.sum())
    i5 = one_group5(B, n, (4, 4, 4, 4, 4))
    info['g44444'] = i5
    if i5:
        Pure = tab[5 ** i5] & ~F0
        info['Pure'] = 2 * int(Pure.sum())
        if info['Pure'] != 2050:
            fails.append('F3-2050')
        if (NP != (Pure | E)).any():
            fails.append('F3-union')
    if not any(live(B, 5, i) for i in range(1, vp(n, 5) + 1)):
        if (NP != E).any():
            fails.append('R20v-nolive5')
    if info['E'] > 128:
        fails.append('E20-128')
    # W: restrictions to C
    Wc = np.unique(full[W] & 0xFFFF)
    info['XW'] = 2 * len(Wc)
    if info['W'] > 4 * info['XW']:
        fails.append('W-4XW')
    j1, clsC = split3(C, n)
    splitC = tuple(len(c) for c in clsC)
    info['splitC'] = splitC
    Yn = 0
    S1C = None
    tabC = None
    if splitC == (6, 6, 4):
        tabC = bad_table(C, n)
        HC = 1 << 15
        fullC = np.arange(HC, dtype=np.int64) << 1
        IIC = orr(tabC, [d for d in divs if vp(d, 3) == j1], HC)
        a = sums(fullC, clsC[0]); b = sums(fullC, clsC[1]); c = sums(fullC, clsC[2])
        S1C = IIC & ~tabC[1] & ~((a == b) & (b == c))
        info['S1C'] = 2 * int(S1C.sum())
        Yn = 2 * int(S1C[Wc >> 1].sum())
        if info['S1C'] > 18:
            fails.append('E664-18')
        # Lemma H20 (a'): no live level of 5 in K u D, K' u D, K u K'  =>  S'(C) empty
        K = [C[i] for i in clsC[0]]; K1 = [C[i] for i in clsC[1]]; D = [C[i] for i in clsC[2]]
        lv = [any(live(M, 5, i) for i in range(1, vp(n, 5) + 1)) for M in (K + D, K1 + D, K + K1)]
        info['live5_KD'] = lv
        if not any(lv) and info['S1C']:
            fails.append("H20a'")
        info['two_of_three'] = (sum(lv) <= 1)       # the referee's wider form: two of the three without a live level
        if not lv[0] and not lv[1] and info['S1C']:
            fails.append("H20a'-wide")
    info['Y'] = Yn
    bound = ROW[splitC] + Yn
    info['XWbound'] = bound
    if info['XW'] > bound:
        fails.append('W20-row')
    if Yn > 18:
        fails.append('Y18')
    # (star): for eps in W and d = 3^j e (j > j0) at which eps is bad, eps|C is bad at no divisor g of e
    if want_sub:
        if tabC is None:
            tabC = bad_table(C, n)
        widx = np.nonzero(W)[0]
        cidx = (full[widx] & 0xFFFF) >> 1
        star_bad = 0
        for d in divs:
            if vp(d, 3) > j0:
                e = d // 3 ** vp(d, 3)
                sel = tab[d][widx]
                if sel.any():
                    for g in divisors(e):
                        if tabC[g][cidx[sel]].any():
                            star_bad += 1
        if star_bad:
            fails.append('star')
    # the eighteen-element multisets A = C u P, A' = C u P'
    sidx = np.nonzero(S)[0]
    s1idx = np.nonzero(S1)[0]
    case = None
    if i5:
        cl5 = lambda b: b % 5 ** i5
        if len(set(cl5(b) for b in P + P1)) == 1:
            case = 'a'
        elif cl5(P[0]) == cl5(P[1]) and cl5(P1[0]) == cl5(P1[1]):
            case = 'b1'
        else:
            case = 'b2'
        if case == 'a' and splitC == (6, 6, 4) and info['S1C']:
            fails.append('H20a')
        if case == 'a' and info['S'] > 544:
            fails.append('S20a-544')
        if case in ('b1', 'b2') and info['S'] > 128:
            fails.append('S20b-128')
        if case == 'b2' and info['S'] > 68:
            fails.append('S20b-68')
        if info['S'] + 4 * Yn > 544:
            fails.append('H20c')
        if info['BAD'] > 34306 + info['E']:
            fails.append('R20ii')
    info['case'] = case
    if info['BAD'] > 31712 + info['S'] + 4 * Yn + info['NP']:
        fails.append('R20i')
    if want_sub:
        for name, Am, key in (('A', C + P, ((full & 0x3FFFF) ^ 0x30000)),
                              ('A1', C + P1, ((full & 0xFFFF) | ((((full >> 18) & 3) ^ 3) << 16)))):
            tA = bad_table(Am, n)
            HA = 1 << 17
            NA = orr(tA, [d for d in divs if d % 3], HA) & ~tA[1]
            EA = orr(tA, [d for d in divs if d > 1 and gcd(d, 15) == 1], HA) & ~tA[1]
            EX = orr(tA, [d for d in divs if d > 1 and gcd(d, 15) == 1 and top_live(Am, d)
                          and max(exlib.factor(d)) >= 11], HA) & ~tA[1]
            E7 = orr(tA, [d for d in divs if d > 1 and set(exlib.factor(d)) == {7}], HA) & ~tA[1]
            info[name + '_NP'] = 2 * int(NA.sum()); info[name + '_E'] = 2 * int(EA.sum())
            info[name + '_EX'] = 2 * int(EX.sum()); info[name + '_E7'] = 2 * int(E7.sum())
            if info[name + '_NP'] > 544: fails.append(name + '-N18-544')
            if info[name + '_E'] > 32: fails.append(name + '-N18a-32')
            if info[name + '_EX'] > 8: fails.append(name + '-N18a-8')
            if info[name + '_EX'] and info[name + '_E7']: fails.append(name + '-N18a-excl')
            # Proposition 1: eta(eps) in N'(A) for eps in S', bad at every e with eps bad at 3^j0 e
            k1 = key[s1idx] >> 1
            if not NA[k1].all():
                fails.append(name + '-P1-eta')
            for d in divs:
                if vp(d, 3) == j0:
                    sel = tab[d][s1idx]
                    if sel.any() and not tA[d // 3 ** j0][k1[sel]].all():
                        fails.append(name + '-P1-eta-e')
            ks = key[sidx] >> 1
            u, cnt = np.unique(ks, return_counts=True)
            if len(cnt) and cnt.max() > 2:
                fails.append(name + '-two-to-one')
            dbl = u[cnt == 2]
            info[name + '_Simg'] = 2 * len(u)
            info[name + '_dbl'] = 2 * len(dbl)             # eta's with two preimages in S (both halves)
            i18 = one_group5(Am, n, (4, 4, 4, 4, 2))
            info[name + '_g44442'] = i18
            # (HU) on A: for every signing of N'(A), does one of its divisors prime to 3 divide all the others?
            hu = 0
            dl = [d for d in divs if d % 3]
            M = np.array([tA[d] for d in dl])
            nz = np.nonzero(NA)[0]
            pats = {}
            for col in np.unique(M[:, nz], axis=1).T:
                ds = [dl[t] for t in range(len(dl)) if col[t]]
                g = 0
                for d in ds: g = gcd(g, d)
                if g not in ds:
                    hu += 1
                    pats[tuple(ds)] = 1
            info[name + '_HUfail_patterns'] = sorted(pats)
            if len(dbl):
                # Lemma D: an eta with two preimages is bad at no common divisor of e1, e2 ... ; record its divisors
                dd = []
                for x in dbl[:6]:
                    dd.append([d for d in dl if tA[d][x]])
                info[name + '_dbl_divs'] = dd
            if i18:
                if len(dbl) and not EX[dbl].all():
                    fails.append(name + '-S20(0)-dbl-in-Ex')
                if info['S'] > info[name + '_NP'] + info[name + '_EX']:
                    fails.append(name + '-S20(0)-count')
                if info['S'] > 544:
                    fails.append(name + '-S20(0)-544')
                PureA = tA[5 ** i18] & ~tA[1]
                if 2 * int(PureA.sum()) != 512: fails.append(name + '-F3-512')
                if (NA != (PureA | EA)).any(): fails.append(name + '-F3-unionA')
            # (F.4): A meets all five classes of the group of B with sizes of both parities
            if i5:
                sz = {}
                for b in Am: sz[b % 5 ** i5] = sz.get(b % 5 ** i5, 0) + 1
                if len(sz) == 5 and len(set(v % 2 for v in sz.values())) == 2:
                    info[name + '_F4'] = 2 * int((NA & ~EA).sum())
                    if info[name + '_F4'] > 2: fails.append(name + '-F4')
    return info, fails

def total_bad(B, n):
    tab = bad_table(B, n)
    A = np.zeros(1 << (len(B) - 1), dtype=bool)
    for d in tab: A |= tab[d]
    return 2 * int(A.sum()), {d: 2 * int(tab[d].sum()) for d in tab if tab[d].any()}
