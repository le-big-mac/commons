# Referee RB, point 1: exact counts from the definition.  Every signing, every divisor.
# "bad at d": the signed sum of x^(b mod d) is 0 modulo Phi_d(x) (integer coefficient vectors).
# Method: one random integer linear form of the coefficient vector is summed over all signings (a superset of the
# zeros), and every candidate is then verified with the full integer vectors: exact.
import sys, time, json, random
from math import comb
from fractions import Fraction
import numpy as np
from rblib import *

T0 = time.time()
nums = Nums()
Utab = {m: U_of(m)[0] for m in range(5, 24, 2)}
Utab[1] = 0
Utab[3] = 0
hrng = random.Random(987654321)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def polydiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, dj in enumerate(den):
                num[i + j] -= c * dj
    assert not any(num)
    return q


_cyc = {}


def cyclo(d):
    if d not in _cyc:
        p = [-1] + [0] * (d - 1) + [1]
        for k in range(1, d):
            if d % k == 0:
                p = polydiv_exact(p, cyclo(k))
        _cyc[d] = p
    return _cyc[d]


_xp = {}


def xpows(d):
    if d not in _xp:
        ph = cyclo(d)
        phi = len(ph) - 1
        v = [1] + [0] * (phi - 1)
        rows = []
        for r in range(d):
            rows.append(v)
            new = [0] + v
            top = new[phi]
            new = new[:phi]
            if top:
                new = [a - top * c for a, c in zip(new, ph[:phi])]
            v = new
        # x^d = 1 check
        assert v == rows[0]
        _xp[d] = np.array(rows, dtype=np.int64)
    return _xp[d]


def all_sums(ws):
    arr = np.zeros(1, dtype=np.int64)
    for w in ws:
        arr = np.concatenate((arr + w, arr - w))
    return arr


def bad_at(A, d):
    """boolean array over the 2^len(A) signings (bit i set: element i has sign -1)"""
    m = len(A)
    V = xpows(d)[[a % d for a in A]]
    phi = V.shape[1]
    if phi == 1:
        return all_sums([int(v) for v in V[:, 0]]) == 0
    coef = np.array([hrng.randrange(-(1 << 20), (1 << 20) + 1) for _ in range(phi)], dtype=np.int64)
    w = V @ coef
    h = all_sums([int(x) for x in w])
    cand = np.flatnonzero(h == 0)
    del h
    out = np.zeros(1 << m, dtype=bool)
    ar = np.arange(m, dtype=np.int64)
    for s in range(0, len(cand), 100000):
        c = cand[s:s + 100000]
        signs = 1 - 2 * ((c[:, None] >> ar) & 1)
        S = signs @ V
        ok = ~S.any(axis=1)
        out[c[ok]] = True
    return out


def split(A, n):
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for i, b in enumerate(A):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, cl
    return None, None


class Stats:
    def __init__(self):
        self.d = {}
        self.viol = []

    def rec(self, key, count, bound, info=None):
        e = self.d.setdefault(key, [0, 0, None, 0])
        e[0] += 1
        count = int(count)
        if count > 0:
            e[1] += 1
        if count > bound:
            e[3] += 1
            self.viol.append((key, count, str(bound), info))
        if count > 0 and bound > 0:
            if e[2] is None or Fraction(count) / Fraction(bound) > Fraction(e[2][0]) / Fraction(e[2][1]):
                e[2] = (count, str(bound), Fraction(bound), info)

    def eq(self, key, ok, info=None):
        e = self.d.setdefault(key, [0, 0, None, 0])
        e[0] += 1
        e[1] += 1
        if not ok:
            e[3] += 1
            self.viol.append((key, 'FALSE', '', info))


def cnt(a):
    return int(np.count_nonzero(a))


def analyze(n, B, st, tag=''):
    m = len(B)
    j0, cl = split(B, n)
    divs = divisors(n)
    par = 'odd m' if m % 2 else 'even m'
    if j0 is None:
        groups = [list(range(m))]
    else:
        groups = sorted(cl.values(), key=len, reverse=True)
    B = [B[i] for g in groups for i in g]
    c = [len(g) for g in groups]
    sizes = tuple(c)
    info = (n, tuple(B), sizes, tag)
    bad = {d: bad_at(B, d) for d in divs}
    tot = all_sums([1] * m)
    F0 = bad[1]
    assert np.array_equal(F0, tot == 0)
    Nset = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    Bad = np.zeros(1 << m, dtype=bool)
    for d in divs:
        Bad |= bad[d]
        if d % 3:
            Nset |= bad[d]
        if j0 is not None:
            if v3(d) == j0:
                II |= bad[d]
            elif v3(d) > j0:
                III |= bad[d]
    st.eq('(T) Bad = N u II u III', np.array_equal(Bad, Nset | II | III), info)
    live_checks(n, B, bad, st, info, Nset, F0)
    for d in divs:
        v = v3(d)
        if v >= 1 and (j0 is None or v < j0):
            st.eq('(T<) bad at d iff bad at e, per divisor', np.array_equal(bad[d], bad[d // 3 ** v]), info)
    nbad = cnt(Bad)
    nN = cnt(Nset)
    not3 = (tot != 3) & (tot != -3)
    nos = cnt(Bad & not3)
    if m % 2:
        st.rec('odd m: |N(B)| against NU(m) of the Given', nN, NUo[m], info)
        st.rec('odd m: |N(B)| against U(m) (Statement 3)', nN, Utab[m], info)
        st.rec('odd m = %2d: |N(B)| against U(m)' % m, nN, Utab[m], info)
        if n % 3:
            st.rec('odd m, modulus prime to 3: |N(B)| against U(m)', nN, Utab[m], info)
    else:
        st.rec("even m: |N'(B)| against NP(m) of the Given", cnt(Nset & ~F0), NPv[m], info)
        st.rec("even m = %2d: |N'(B)| against the same sum at even m (Remark to Statement 3)" % m, cnt(Nset & ~F0), U_even(m), info)
        st.rec("even m: |N'(B)| against the sum U of Statement 3's Remark (odd-m formula at even m)", cnt(Nset & ~F0), U_even(m), info)
    if j0 is None:
        st.eq('no split: Bad = N', np.array_equal(Bad, Nset), info)
        if m % 2:
            st.rec('odd m, row (m): bad against NU(m)', nbad, NUo[m], info)
            st.rec('(O6) os, row (m)', nos, odd_os_row(sizes, nums, NUo[m]), info)
        return
    k = len(c)
    off = [0]
    for x in c:
        off.append(off[-1] + x)
    parts = [B[off[t]:off[t + 1]] for t in range(k)]
    idx = np.arange(1 << m, dtype=np.int64)
    sub = [(idx >> off[t]) & ((1 << c[t]) - 1) for t in range(k)]
    del idx
    cs = [all_sums([1 if off[t] <= i < off[t + 1] else 0 for i in range(m)]) for t in range(k)]
    # the classes by themselves
    cbad = []
    cbadd = []
    for t in range(k):
        bd = {d: bad_at(parts[t], d) for d in divs}
        cbadd.append(bd)
        allb = np.zeros(1 << c[t], dtype=bool)
        for d in divs:
            allb |= bd[d]
        cbad.append(allb)
        st.rec('a class by itself: bad against b(c) of the Given', cnt(allb), Bv[c[t]], info)
    for d in divs:
        if v3(d) > j0:
            comb_ = np.ones(1 << m, dtype=bool)
            for t in range(k):
                comb_ &= cbadd[t][d][sub[t]]
            st.eq('(T>) bad at d iff every part bad at d, per divisor', np.array_equal(bad[d], comb_), info)
    nIII = cnt(III)
    prodb = 1
    prodown = 1
    for t in range(k):
        prodb *= Bv[c[t]]
        prodown *= cnt(cbad[t])
    st.rec('III against prod b(c_t) (Given numbers), ' + par, nIII, prodb, info)
    st.rec('III against the product of the classes own numbers, ' + par, nIII, prodown, info)
    nII = cnt(II)
    if k == 2:
        a, cc = c
        if cc == 1:
            st.eq('(O1)/(R1) (m-1,1): II = III = empty, ' + par, nII == 0 and nIII == 0, info)
            if m % 2:
                st.rec('odd m, row (m-1,1): bad against NU(m)', nbad, NUo[m], info)
                st.rec('(O6) os, row (m-1,1)', nos, odd_os_row(sizes, nums, NUo[m]), info)
            return
        st.eq('(O2)/(R1) two classes: II in N(B), ' + par, not (II & ~Nset).any(), info)
        if m % 2:
            st.rec('(O2) odd m, two classes: bad against NU(m) + b(a) b(c)', nbad, odd_row(sizes, nums, NUo[m]), info)
            st.rec('(O6) os, two classes', nos, odd_os_row(sizes, nums, NUo[m]), info)
            for (ia, ic) in ((0, 1), (1, 0)):
                if c[ic] in (2, 4) and c[ia] % 2 == 1:
                    # Remark O7
                    csum = all_sums([1] * c[ic])
                    st.eq('O7: a bad signing of a class of 2 or 4 has sum 0 (c=%d)' % c[ic], not (cbad[ic] & (csum != 0)).any(), info)
                    asum = all_sums([1] * c[ia])
                    aos = cnt(cbad[ia] & (asum != 3) & (asum != -3))
                    nIIIos = cnt(III & not3)
                    st.rec('O7: III with a sum other than +-3 against (own numbers) |Bad(C_c)| * os-count of C_a, c=%d' % c[ic], nIIIos, cnt(cbad[ic]) * aos, info)
                    st.rec('O7: III with a sum other than +-3 against b(c) os(a), os(a) of the Given, c=%d' % c[ic], nIIIos, Bv[c[ic]] * OSv[c[ia]], info)
                    st.rec('O7: os of the row against NU(m) + b(c) os(a), os(a) of the Given, c=%d' % c[ic], nos, NUo[m] + Bv[c[ic]] * OSv[c[ia]], info)
        return
    # ---- three classes ----
    x, y, z = c
    pairs = [(0, 1), (0, 2), (1, 2)]
    PN = {}
    PNp = {}
    nPN = {}
    nPNp = {}
    for (i, j) in pairs:
        A = parts[i] + parts[j]
        Na = np.zeros(1 << len(A), dtype=bool)
        for d in divs:
            if d % 3:
                Na |= bad_at(A, d)
        f0 = all_sums([1] * len(A)) == 0
        PN[(i, j)] = Na
        PNp[(i, j)] = Na & ~f0
        nPN[(i, j)] = cnt(Na)
        nPNp[(i, j)] = cnt(PNp[(i, j)])
        st.rec("a pair of classes: |N'| against P(size) of the Given", nPNp[(i, j)], nums.P(len(A)), info)

    def pidx(i, j, sel):
        return (sub[i][sel] | (sub[j][sel] << c[i])) ^ (((1 << c[j]) - 1) << c[i])

    selII = np.flatnonzero(II)
    sII = [cs[t][selII] for t in range(3)]
    okN = True
    okNp = True
    for (i, j) in pairs:
        pi = pidx(i, j, selII)
        okN &= bool(PN[(i, j)][pi].all())
        df = sII[i] != sII[j]
        okNp &= bool(PNp[(i, j)][pi[df]].all())
        okNp &= not bool(PNp[(i, j)][pi[~df]].any())
    st.eq('(P4) the pair signing lies in N, all of II, three pairs', okN, info)
    st.eq("(P4) in N' exactly when the two sums differ", okNp, info)
    Dm = II & (cs[0] != cs[1]) & (cs[0] != cs[2]) & (cs[1] != cs[2])
    nD = cnt(Dm)
    selD = np.flatnonzero(Dm)
    okD1 = True
    for (i, j) in pairs:
        okD1 &= bool(PNp[(i, j)][pidx(i, j, selD)].all())
    kind = ''.join('o' if t % 2 else 'e' for t in c)
    nodd = kind.count('o')
    one = ', a class of one element' if 1 in c else ''
    rowkind = {0: 'three even classes', 3: 'three odd classes', 1: 'one odd and two even classes', 2: 'one even and two odd classes'}[nodd] + one
    own_delta = min(nPNp[(0, 1)] * 2 ** z, nPNp[(0, 2)] * 2 ** y, nPNp[(1, 2)] * 2 ** x)
    pt = ptab(sizes, nums)
    tt, uu, delta = sprime_terms(sizes, pt)
    for kk in ('all rows of three classes', rowkind):
        st.eq('(D1) every pair signing of a signing of D lies in N\', ' + kk, okD1, info)
        st.rec('(D2) rule D, own numbers of the pairs, ' + kk, nD, own_delta, info)
        st.rec('(D2) rule D, delta with the Given numbers, ' + kk, nD, delta, info)
    if nD:
        st.rec('rule D where D is not empty: delta < min(t_X,t_Y,t_Z) (Given numbers)? count = 1 if yes, ' + rowkind, 1 if delta < min(tt) else 0, 1, info)
    if 1 in c:
        s_ = c.index(1) if c.count(1) == 1 else 2
        oth = [t for t in range(3) if t != s_]
        a_, c_ = c[oth[0]], c[oth[1]]
        own5 = 2 * (nPN[tuple(sorted((oth[0], s_)))] // 2) * (nPN[tuple(sorted((oth[1], s_)))] // 2)
        tab5 = r5(a_, c_, nums)
        st.rec('(O5)/(R5) |II| against 2 (NU(a+1)/2)(NU(c+1)/2), Given numbers, ' + par, nII, tab5, info)
        st.rec('(O5)/(R5) |II|, own numbers, ' + par, nII, own5, info)
        st.eq('(O5)/(R5) III = empty, ' + par, nIII == 0, info)
    if nodd in (0, 3):
        eqs = (cs[0] == cs[1]) & (cs[1] == cs[2])
        st.eq('(T=) at e = 1: bad at 3^(j0) iff the three sums are equal, ' + rowkind, np.array_equal(bad[3 ** j0], eqs), info)
        E = eqs & ~F0
        st.eq('|E| equals the sum of the products, ' + rowkind, cnt(E) == Ecount(sizes), info)
        Sp = II & ~F0 & ~eqs
        Sfull = II & ~eqs
        nSp = cnt(Sp)
        S = []
        Sf = []
        for t in range(3):
            o1, o2 = [q for q in range(3) if q != t]
            S.append(Sp & (cs[o1] == cs[o2]))
            Sf.append(Sfull & (cs[o1] == cs[o2]))
        st.eq("S' is the disjoint union of S_X, S_Y, S_Z, D outside F_0, " + rowkind, nSp == sum(cnt(s) for s in S) + cnt(Dm & ~F0), info)
        town, uown, _ = sprime_terms(sizes, nPNp)
        for t in range(3):
            st.rec('S_C against u_C, own numbers, ' + rowkind, cnt(S[t]), uown[t], info)
            st.rec('S_C against u_C, Given numbers, ' + rowkind, cnt(S[t]), uu[t], info)
            st.rec('S_C with its signings of sum 0 against u_C, own numbers, ' + rowkind, cnt(Sf[t]), uown[t], info)
            st.rec('S_C u D (sum 0 included) against t_C, own numbers, ' + rowkind, cnt(Sf[t] | Dm), town[t], info)
            st.rec('S_C u D (sum 0 included) against t_C, Given numbers, ' + rowkind, cnt(Sf[t] | Dm), tt[t], info)
        st.rec("S' against the bound of (D3), own numbers, " + rowkind, nSp, sprime_bound(sizes, nPNp), info)
        st.rec("S' against the bound of (D3), Given numbers, " + rowkind, nSp, sprime_bound(sizes, pt), info)
        st.rec("II outside 'equal sums' (sum 0 included) against the bound of (D3), own numbers, " + rowkind, cnt(Sfull), sprime_bound(sizes, nPNp), info)
        if nodd == 3:
            st.eq('(O3) II is the disjoint union of E and S\'', nII == cnt(E) + nSp and not (E & ~II).any(), info)
            st.rec('(O3) the whole row: bad against the row number (Given numbers)', nbad, odd_row(sizes, nums, NUo[m]), info)
            if 1 in c:
                st.rec('(O6) os, (a,c,1) with a, c odd', nos, odd_os_row(sizes, nums, NUo[m]), info)
                IIos = cnt(II & not3)
                st.rec('(O6) II with a sum other than +-3 against (R5) without E, Given numbers', IIos, tab5 - 2 * comb(a_, (a_ + 1) // 2) * comb(c_, (c_ + 1) // 2), info)
                st.rec('(O6) II with a sum other than +-3 against (R5) without E, own numbers', IIos, own5 - 2 * comb(a_, (a_ + 1) // 2) * comb(c_, (c_ + 1) // 2), info)
                st.rec("(O6) II with a sum other than +-3 against the S' bound, (a,c,1), a, c odd", IIos, sprime_bound(sizes, pt), info)
            else:
                st.rec('(O6) os, three odd classes, each at least 3', nos, odd_os_row(sizes, nums, NUo[m]), info)
    else:
        o = [t for t in range(3) if (c[t] % 2) != (c[(t + 1) % 3] % 2) and (c[t] % 2) != (c[(t + 2) % 3] % 2)][0]
        p, q = [t for t in range(3) if t != o]
        st.eq('(a) no signing of II is bad at 3^(j0), ' + rowkind, not bad[3 ** j0].any(), info)
        IIeq = II & (cs[p] == cs[q])
        IIne = II & (cs[p] != cs[q])
        st.eq('(D4) D = II_ne, ' + rowkind, np.array_equal(Dm, IIne), info)
        kop = tuple(sorted((o, p)))
        koq = tuple(sorted((o, q)))
        kpq = tuple(sorted((p, q)))
        xo, yp, zq = c[o], c[p], c[q]
        st.rec('(b) II_= , own numbers, ' + rowkind, cnt(IIeq), min(nPN[kop] * M(zq), nPN[koq] * M(yp)), info)
        st.rec('(b) II_= , Given numbers, ' + rowkind, cnt(IIeq), min(nums.NU(xo + yp) * M(zq), nums.NU(xo + zq) * M(yp)), info)
        st.rec('(c) II_ne , own numbers, ' + rowkind, cnt(IIne), nPNp[kpq] * 2 ** xo, info)
        st.rec('(c) II_ne , Given numbers, ' + rowkind, cnt(IIne), nums.NP(yp + zq) * 2 ** xo, info)
        R6, R6pp = r6pair(xo, yp, zq, nums)
        st.rec("(R6'') |II|, Given numbers, " + rowkind, nII, R6pp, info)
        st.rec('(R6) |II|, Given numbers, ' + rowkind, nII, R6, info)

        def one6(nA, nB, yy, zz):
            return nA * min(nB // 2, M(zz) + nPNp[kpq] // 2, 2 ** zz)
        own6 = min(one6(nPN[kop], nPN[koq], yp, zq), one6(nPN[koq], nPN[kop], zq, yp))
        st.rec('(R6) |II|, own numbers, ' + rowkind, nII, own6, info)
        if m % 2:
            st.rec('(O4)/(O5) the whole row: bad against the row number (Given numbers), ' + rowkind, nbad, odd_row(sizes, nums, NUo[m]), info)
            st.rec('(O6) os, ' + rowkind, nos, odd_os_row(sizes, nums, NUo[m]), info)
    if m % 2:
        st.rec('odd m, any row of three classes: bad signings with a sum other than +-3 against the largest os row of the rule', nos, OSRULE[m], info)


def prime_factors(d):
    out = []
    p = 2
    while d > 1:
        if d % p == 0:
            out.append(p)
            while d % p == 0:
                d //= p
        p += 1
    return out


def vp(d, p):
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    return v


def live_checks(n, B, bad, st, info, Nset, F0):
    """Statement 3 from its definitions (part 1 of the text, from Q2 and R3): cells, p-full, fully live, live levels,
    rank, pattern; (i), (ii), (iii)."""
    m = len(B)
    live = {}
    for p in prime_factors(n):
        lv = []
        for i in range(1, vp(n, p) + 1):
            cl = {}
            for b in B:
                cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
            if any(len(v) == p for v in cl.values()):
                lv.append(i)
        live[p] = lv
    fl = []
    pats = {}
    for d in bad:
        if d == 1:
            continue
        ps = prime_factors(d)
        g = 1
        for p in ps:
            g *= p
        d0 = d // g
        cells = {}
        for b in B:
            c = b % d0
            cells.setdefault(c, []).append(((b - c) // d0) % g)
        full = all(any(len({k % p for k in ks}) == p for ks in cells.values()) for p in ps)
        if not full:
            continue
        fl.append(d)
        ok = all(vp(d, p) in live[p] for p in ps)
        st.eq('St.3 (ii): for a fully live d the level v_p(d) is live for every prime of d', ok, info)
        if not ok:
            continue
        pat = tuple((p, live[p].index(vp(d, p)) + 1) for p in ps)
        pats[d] = pat
        q = max(p for p, j in pat)
        sv = max((j - 1) * (p - 1) for p, j in pat)
        need = q + 2 * sv
        if len(pat) >= 2 and sv == 0:
            need = q + 1
        kap = sv + q - 1 + (1 if len(pat) >= 2 else 0)
        T3 = Fraction(2, 2 ** kap) * cstar(m - 2 * kap + 2)
        nb = cnt(bad[d])
        kind = ('prime to 3' if d % 3 else 'divisible by 3') + (', one prime' if len(pat) == 1 else ', two or more primes')
        st.rec('St.3 (iii): signings bad at a fully live d against 2^m T3, ' + kind, nb, 2 ** m * T3 if m >= need else 0, info)
        if m < need:
            st.rec('St.3 (iii): m < need(e): signings bad at d (must be 0), ' + kind, nb, 0, info)
    st.eq('St.3 (ii): different fully live divisors have different patterns', len(set(pats.values())) == len(pats), info)
    cover = np.zeros(1 << m, dtype=bool)
    for d in fl:
        if d % 3:
            cover |= bad[d]
    target = Nset if m % 2 else (Nset & ~F0)
    st.eq("St.3 (i): every signing of N(B) (odd m; of N'(B), even m) is bad at a fully live d prime to 3, " + ('odd m' if m % 2 else 'even m'),
          not (target & ~cover).any(), info)
    st.rec("St.3 (i): number of signings of N(B) resp. N'(B) (cases with one), " + ('odd m' if m % 2 else 'even m'), cnt(target), 2 ** m, info)


_ue = {}


def U_even(m):
    # the same sum with the same terms at an even m (the text's Remark to Statement 3)
    if m not in _ue:
        _ue[m] = U_of(m)[0]
    return _ue[m]


OSRULE = {}
for mm in range(3, 24, 2):
    OSRULE[mm] = max(odd_os_row(s, nums, NUo[mm]) for s in splits(mm))


# ---------------- families ----------------
def cands(n, lvl, t, e, r):
    q = 3 ** (lvl - 1)
    return [b for b in range(n) if b % q == 0 and (b // q) % 3 == t and b % e == r]


def planted(rnd, n, e, lvl, cX, k, l, heavy, npairs, nextra):
    B = []
    for t, cv in enumerate([cX, [a - k for a in cX], [a - l for a in cX]]):
        for r, a in enumerate(cv):
            if a == 0:
                continue
            cd = cands(n, lvl, t, e, r)
            if heavy:
                B += [rnd.choice(cd)] * abs(a)
            else:
                B += [rnd.choice(cd) for _ in range(abs(a))]
    for _ in range(npairs):
        b = rnd.choice(cands(n, lvl, rnd.randrange(3), e, rnd.randrange(e)))
        B += [b, b]
    q = 3 ** (lvl - 1)
    for _ in range(nextra):
        B.append(q * rnd.randrange(n // q))
    return B


def hand():
    L = []
    six = [3, 9, 21, 27, 57, 75]
    for (a, b) in ((5, 5), (6, 7), (7, 7), (7, 8), (5, 7), (6, 6), (4, 7)):
        L.append((105, six + [32] * a + [67] * b, 'like T24 Remark L996\' on Z_105'))
    for mm in (13, 15, 17, 19, 21):
        L.append((15, [0] * (mm - 6) + [3, 6, 9, 12] + [1] + [2], '(m-2,1,1), heavy class on Z_15'))
        L.append((105, [0] * (mm - 8) + [3, 6, 9, 12] + [15, 30] + [1] + [2], '(m-2,1,1) on Z_105'))
        L.append((45, [0] * (mm - 6) + [9, 18, 27, 36] + [3] + [6], '(m-2,1,1) at split level 2 on Z_45'))
    for mm in (12, 14, 16, 18, 20):
        L.append((15, [0] * (mm - 6) + [3, 6, 9, 12] + [1] + [2], '(m-2,1,1) even m, heavy class on Z_15'))
    # three odd classes with three different sums: (1,9,11) on Z_15
    X = [0]
    Y = [10, 1, 1, 7, 7, 13, 13, 4, 4]
    Zc = [5, 5, 5, 11, 11, 2, 2, 8, 8, 14, 14]
    L.append((15, X + Y + Zc, '(11,9,1) three odd classes with D on Z_15'))
    L.append((45, [0] + [10, 1, 16, 7, 22, 13, 28, 4, 19] + [5, 20, 35, 11, 26, 2, 17, 8, 23, 14, 29], '(11,9,1) with D, lifts on Z_45'))
    L.append((105, [0] + [10, 1, 1, 7, 7, 13, 13, 4, 4] + [5, 5, 40, 11, 11, 2, 2, 8, 8, 14, 14], '(11,9,1) with D on Z_105'))
    # S' in small rows of one parity
    L.append((15, [0, 3] + [10, 13] + [5, 8, 11, 11, 2, 2, 14, 14], "(8,2,2) S' on Z_15"))
    L.append((15, [0] + [10] + [5, 11, 11, 2, 2, 8, 8, 14, 14], "(9,1,1) S' on Z_15"))
    L.append((15, [0, 0, 3] + [10, 10, 13] + [5, 8, 11, 11, 2, 2, 14, 14, 5], "(9,3,3) S' on Z_15"))
    return L


def hand22():
    L = []
    L.append((15, [0, 0] + [10, 10, 1, 1, 7, 7, 13, 13, 4, 4] + [5, 5, 11, 11, 2, 2, 8, 8, 14, 14], '(10,10,2) three even classes with D on Z_15'))
    L.append((15, [0, 3] + [10, 13, 13, 13, 1, 1, 7, 7, 4, 4] + [5, 5, 5, 8, 11, 11, 2, 2, 14, 14], '(10,10,2) with D, second on Z_15'))
    return L


def main():
    tag = sys.argv[1]
    seed = int(sys.argv[2])
    mlo, mhi = int(sys.argv[3]), int(sys.argv[4])
    quota = int(sys.argv[5])
    tlimit = float(sys.argv[6])
    rnd = random.Random(seed)
    st = Stats()
    done = 0
    bym = {}
    if tag.startswith('dsame'):
        # rows of three classes of one parity with a signing of three different class sums (differences 10)
        seen = {}
        while time.time() - T0 < tlimit and done < quota:
            n = rnd.choice([15, 15, 45, 105, 75])
            lvl = rnd.randint(1, v3(n))
            cX = [0] * 5
            r0 = rnd.randrange(5)
            typ = rnd.random()
            if mlo % 2 == 1:
                cX[r0] = rnd.choice([-1, 1])
            else:
                if typ < 0.5:
                    r1 = rnd.choice([r for r in range(5) if r != r0])
                    cX[r0] = rnd.choice([-1, 1]); cX[r1] = rnd.choice([-1, 1])
            k, l = rnd.choice([(2, -2), (-2, 2), (2, 4), (-2, -4), (4, 2), (-4, -2)])
            npairs = 1 if (mlo % 2 == 0 and typ >= 0.5) else 0
            B = planted(rnd, n, 5, lvl, cX, k, l, rnd.random() < 0.5, 0, 0)
            if npairs:
                b = rnd.choice(cands(n, lvl, 0, 5, rnd.randrange(5)))
                B += [b, b]
            if mlo == 23:
                b = rnd.choice(cands(n, lvl, rnd.choice([0, 0, 0, 1, 2]), 5, rnd.randrange(5)))
                B += [b, b]
            mm = len(B)
            if not (mlo <= mm <= mhi):
                continue
            j0, cl = split(B, n)
            if j0 is None or len(cl) != 3:
                continue
            analyze(n, B, st, 'dsame n=%d lvl=%d k=%d l=%d' % (n, lvl, k, l))
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
            print('... %d multisets, elapsed %.0f s' % (done, time.time() - T0), flush=True)
    elif tag.startswith('heavy'):
        # heavy structures at the primes other than 3; rows (m) and (m-1,1); moduli prime to 3 as well
        while time.time() - T0 < tlimit and done < quota:
            n = rnd.choice([5, 7, 25, 35, 35, 55, 175, 385, 385, 15, 45, 105, 105])
            mm = rnd.randint(mlo, mhi)
            ps = [p for p in (5, 7, 11) if n % p == 0]
            res = {p: [0] * mm for p in ps}
            for p in ps:
                if rnd.random() < 0.85 and mm >= p:
                    idxs = rnd.sample(range(mm), p - 1)
                    for r, i in enumerate(idxs):
                        res[p][i] = r + 1
                    for _ in range(rnd.choice([0, 0, 1, 2])):
                        res[p][rnd.randrange(mm)] = rnd.randrange(p)
                else:
                    for i in range(mm):
                        res[p][i] = rnd.randrange(p)
            three = [0] * mm
            if n % 3 == 0 and rnd.random() < 0.5:
                three[rnd.randrange(mm)] = 1
            B = []
            for i in range(mm):
                cd = [b for b in range(n) if all(b % p == res[p][i] for p in ps) and (n % 3 != 0 or b % 3 == three[i])]
                B.append(rnd.choice(cd))
            analyze(n, B, st, 'heavy n=%d' % n)
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
    elif tag.startswith('two'):
        while time.time() - T0 < tlimit and done < quota:
            n = rnd.choice([35, 35, 55, 77, 385, 105, 175, 245, 25, 125, 49])
            ps = [p for p in (5, 7, 11) if n % p == 0]
            B = []
            for _ in range(rnd.choice([1, 2, 2, 3])):
                p = rnd.choice(ps)
                a0 = rnd.randrange(n)
                B += [(a0 + (n // p) * k) % n for k in range(p)]
            for _ in range(rnd.choice([0, 0, 1, 2, 3])):
                B.append(rnd.choice(B) if rnd.random() < 0.5 else rnd.randrange(n))
            mm = len(B)
            if not (mlo <= mm <= mhi):
                continue
            analyze(n, B, st, 'two n=%d' % n)
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
    elif tag.startswith('o7'):
        while time.time() - T0 < tlimit and done < quota:
            p = rnd.choice([5, 5, 7])
            n = 9 * p
            A = []
            if rnd.random() < 0.3:
                # three sub-classes with equal sums: bad at 9
                kk = rnd.choice([1, 3, 3])
                for t in (0, 3, 6):
                    cd = [b for b in range(n) if b % 9 == t]
                    A += [rnd.choice(cd) for _ in range(kk)]
            for _ in range(rnd.choice([1, 1, 2, 3])):
                t = rnd.choice([0, 3, 6])
                A += [[b for b in range(n) if b % 9 == t and b % p == r][0] for r in range(p)]
            for _ in range(rnd.choice([0, 0, 1])):
                b = 3 * rnd.randrange(n // 3)
                A += [b, b]
            for _ in range(rnd.choice([0, 0, 1, 2])):
                A.append(3 * rnd.randrange(n // 3))
            if len(A) % 2 == 0:
                A.append(3 * rnd.randrange(n // 3))
            c1 = 1 + 3 * rnd.randrange(n // 3)
            C = [c1, c1]
            if rnd.random() < 0.5:
                c2 = rnd.choice([c1, 1 + 3 * rnd.randrange(n // 3), c1 + 9 if c1 + 9 < n else c1])
                C += [c2, c2]
            B = A + C
            mm = len(B)
            if not (mlo <= mm <= mhi):
                continue
            analyze(n, B, st, 'o7 n=%d' % n)
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
    elif tag.startswith('hand22'):
        todo = hand22()
        for (n, B, name) in todo:
            analyze(n, B, st, name)
            done += 1
            bym[len(B)] = bym.get(len(B), 0) + 1
            print('done', name, len(B), 'elapsed %.0f s' % (time.time() - T0), flush=True)
    elif tag.startswith('hand'):
        for (n, B, name) in hand():
            if mlo <= len(B) <= mhi:
                analyze(n, B, st, name)
                done += 1
                bym[len(B)] = bym.get(len(B), 0) + 1
        print('hand-made done: %d, elapsed %.0f s' % (done, time.time() - T0), flush=True)
    else:
        seen = {}
        KL = [(0, 1), (0, 2), (1, 0), (2, 0), (1, 1), (2, 2), (1, -1), (1, 2), (2, 1), (2, -2), (1, 3), (2, 4), (1, -2), (3, 1)]
        tries = 0
        while time.time() - T0 < tlimit and tries < 400000:
            tries += 1
            fam = rnd.random()
            if fam < 0.12:
                # random multiset on few residues
                n = rnd.choice([9, 15, 27, 45, 75, 105, 135, 5, 7, 25, 35, 55, 175, 385, 315])
                res = [rnd.randrange(n) for _ in range(rnd.randint(3, 8))]
                mm = rnd.randint(mlo, mhi)
                B = [rnd.choice(res) for _ in range(mm)]
                key = ('random', mm, n % 3 == 0)
                name = 'random'
            else:
                n = rnd.choice([15, 15, 15, 45, 45, 105, 105, 75, 135, 21, 63, 315])
                e = rnd.choice([p for p in (5, 7) if n % p == 0])
                lvl = rnd.randint(1, v3(n))
                wide = rnd.random() < 0.3
                cX = [rnd.choice([-2, -1, -1, 0, 0, 0, 1, 1, 2]) if wide else rnd.choice([-1, 0, 0, 0, 1]) for _ in range(e)]
                k, l = rnd.choice(KL)
                if rnd.random() < 0.5:
                    k, l = -k, -l
                B = planted(rnd, n, e, lvl, cX, k, l, rnd.random() < 0.5, rnd.choice([0, 0, 0, 1, 1, 2]), rnd.choice([0, 0, 0, 0, 1, 2]))
                mm = len(B)
                if not (mlo <= mm <= mhi):
                    continue
                j0, cl = split(B, n)
                if j0 is None:
                    continue
                szs = sorted((len(g) for g in cl.values()), reverse=True)
                kind = ''.join('o' if t % 2 else 'e' for t in szs) + ('1' if 1 in szs else '')
                dposs = (k != 0 and l != 0 and k != l)
                key = ('planted', mm, kind, dposs, abs(k) + abs(l) > 0 and (k == 0 or l == 0 or k == l), e)
                name = 'planted n=%d e=%d lvl=%d k=%d l=%d' % (n, e, lvl, k, l)
            if seen.get(key, 0) >= quota:
                continue
            seen[key] = seen.get(key, 0) + 1
            analyze(n, B, st, name)
            done += 1
            bym[len(B)] = bym.get(len(B), 0) + 1
            if done % 200 == 0:
                print('... %d multisets, elapsed %.0f s' % (done, time.time() - T0), flush=True)
    print('RUN %s seed %d sizes %d..%d: multisets analysed: %d ; by number of elements: %s ; elapsed %.0f s'
          % (tag, seed, mlo, mhi, done, sorted(bym.items()), time.time() - T0))
    print('%-110s %7s %7s  %s' % ('check', 'cases', 'nonempty', 'largest count / bound'))
    for key in sorted(st.d):
        e = st.d[key]
        best = '-' if e[2] is None else '%d / %s  (%.4f)' % (e[2][0], e[2][1], e[2][0] / float(e[2][2]))
        print('%-110s %7d %7d  %s  viol=%d' % (key, e[0], e[1], best, e[3]))
    print('VIOLATIONS: %d' % len(st.viol))
    for v in st.viol[:40]:
        print('  VIOLATION', v)
    js = {key: [e[0], e[1], None if e[2] is None else [e[2][0], e[2][1], list(map(str, e[2][3]))], e[3]] for key, e in st.d.items()}
    json.dump({'tag': tag, 'done': done, 'bym': bym, 'stats': js, 'nviol': len(st.viol)}, open('rbcount-%s.json' % tag, 'w'))


if __name__ == '__main__':
    main()
