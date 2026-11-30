"""R16a: the pieces of the cover for a multiset B of twenty elements with the 3-split (16,2,2) (exact counts, lib18.bad_at).
B on Z_n; classes C (sixteen), P, P' modulo 3^(j0); A = C + P, A' = C + P'.
 T = II outside F0 with three equal sums; S1 = II outside F0 with unequal sums; S = S1 outside N; W = III outside F0 and N;
 NP = N outside F0; BAD = all bad outside F0; nA = |N'(A)|, nA2 = |N'(A')|; XW = the number of signings of C that are
 restrictions of signings of W (all signs); injS = the number of different restrictions of S to C + P (and to C + P');
 for C in its own 3-tree: splitC, XII = |II(C) outside F0(C)|, XIII = |III(C) outside F0(C)|, TC = II(C) outside F0 with
 equal sums (three classes), sC = the signings of W's restrictions to C that lie in II(C) with unequal sums.
ASSERTED for every multiset (function pieces):
 (1) T = 22880; BAD <= 22880 + S + W + NP                                   [Proposition 1]
 (2) S <= min(nA, nA2) <= 544, and the restrictions of S to C + P and to C + P' are injective   [Lemma I, Lemma N18]
 (3) W <= 4 XW; XW <= 2208 + sC, sC <= 18, where sC is counted for the 3-split (6,6,4) of C only and is 0 otherwise  [Lemma W]
 (4) NP <= 2178; NP <= 2106 unless B is one full group (4,4,4,4,4) at level 1 or 2 of 5        [Hypothesis H20]
 (5) 4 sC + S + NP <= 2722                                                                     [the trade]
 (6) BAD <= 34434                                                                              [Theorem R20]
usage as a module: pieces(B, n) -> dict"""
import sys, time, random, math
import numpy as np
from collections import Counter
import lib18
SG = {}; SM = {}
def sg(m):
    if m not in SG: SG[m] = lib18.signs(m); SM[m] = SG[m].sum(axis=1, dtype=np.int64)
    return SG[m]
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def anal(A, n, keep=False):
    m = len(A); S = sg(m); j0 = None; cl = None; j = 1
    while n % 3 ** j == 0:
        c = Counter(b % 3 ** j for b in A)
        if len(c) > 1: j0 = j; cl = c; break
        j += 1
    Nv = np.zeros(len(S), dtype=bool); II = Nv.copy(); III = Nv.copy(); per = {}
    for d in lib18.divisors(n):
        v = v3(d)
        if j0 is None and v > 0: continue
        if j0 is not None and 0 < v < j0: continue
        b = lib18.bad_at(A, d, S)
        if keep: per[d] = b
        if v == 0: Nv |= b
        elif v == j0: II |= b
        else: III |= b
    F0 = SM[m] == 0
    return dict(j0=j0, cl=cl, N=Nv, II=II, III=III, F0=F0, S=S, per=per)
def nprime(A, n):
    m = len(A); S = sg(m); Nv = np.zeros(len(S), dtype=bool)
    for d in lib18.divisors(n):
        if d % 3 and d > 1: Nv |= lib18.bad_at(A, d, S)
    return 2 * int((Nv & (SM[m] != 0)).sum())
def split_of(an): return None if an['cl'] is None else tuple(sorted(an['cl'].values(), reverse=True))
def nrows(M):
    if len(M) == 0: return 0
    w = (1 << np.arange(M.shape[1], dtype=np.int64)); return len(np.unique(((M > 0).astype(np.int64)) @ w))
def struct5(B, n):
    """(level, sizes) if B is one group at level i of 5 (i = 1, 2) meeting all five classes; else None"""
    for i in (1, 2, 3):
        if n % 5 ** i == 0 and len(set(b % 5 ** (i - 1) for b in B)) == 1:
            c5 = Counter(b % 5 ** i for b in B)
            if len(c5) == 5: return i, tuple(sorted(c5.values(), reverse=True))
            if len(c5) > 1: return None
    return None
ROWB = {(10, 4, 2): 2208, (6, 6, 4): 2208, (12, 2, 2): 2202, (8, 6, 2): 2168, (8, 4, 4): 2168, (11, 5): 2092, None: 0, (16,): 0, (15, 1): 0}
def zc(C, n):
    """|Z(C)|: the signings of C bad at some 3^j e (j >= 1, 3 not dividing e) and at no divisor of this e (1 included); every divisor counted"""
    S = sg(len(C)); divs = lib18.divisors(n); bad = {d: lib18.bad_at(C, d, S) for d in divs}; Z = np.zeros(len(S), dtype=bool)
    for d in divs:
        if d % 3: continue
        e = d
        while e % 3 == 0: e //= 3
        low = np.zeros(len(S), dtype=bool)
        for g in divs:
            if e % g == 0: low |= bad[g]
        Z |= bad[d] & ~low
    return 2 * int(Z.sum())
def live5(A, n):
    i = 1
    while n % 5 ** i == 0:
        g = {}
        for b in A: g.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(x) == 5 for x in g.values()): return True
        i += 1
    return False
def split_level(K, n):
    j = 1
    while n % 3 ** j == 0:
        if len(set(b % 3 ** j for b in K)) > 1: return j
        j += 1
    return None
def pieces(B, n, check=True, full=True):
    j = 1
    while n % 3 ** j == 0 and len(set(b % 3 ** j for b in B)) == 1: j += 1
    if n % 3 ** j: return None
    cl = Counter(b % 3 ** j for b in B)
    if tuple(sorted(cl.values(), reverse=True)) != (16, 2, 2): return None
    keys = sorted(cl, key=lambda c: -cl[c]); kc, kp, kq = keys; q3 = 3 ** j
    C = [b for b in B if b % q3 == kc]; P = [b for b in B if b % q3 == kp]; Q = [b for b in B if b % q3 == kq]
    B = C + P + Q                                    # C first: the first sign + is a sign of C
    an = anal(B, n, keep=True); j0 = an['j0']; assert j0 == j
    # after the second referee's report (its change 1): anal leaves out the divisors 3^j e with 0 < j < j0; here they are counted
    # too, and it is asserted that a signing bad at one of them is bad at a divisor prime to 3 (1 included): Lemma T, first case.
    # So BAD below is the count over ALL divisors.
    nskip = 0
    for d_ in lib18.divisors(n):
        if 0 < v3(d_) < j0:
            nskip += 1; b_ = lib18.bad_at(B, d_, an['S']); assert not (b_ & ~an['N']).any(), ('Lemma T, first case', B, n, d_)
    F0 = an['F0']; S20 = an['S']
    sc = S20[:, :16].sum(axis=1, dtype=np.int64); sp = S20[:, 16:18].sum(axis=1, dtype=np.int64); sq = S20[:, 18:].sum(axis=1, dtype=np.int64)
    eq = (sc == sp) & (sp == sq)
    o = dict(j0=j0)
    mT = an['II'] & ~F0 & eq; mS1 = an['II'] & ~F0 & ~eq; mS = mS1 & ~an['N']; mW = an['III'] & ~F0 & ~an['N']; mN = an['N'] & ~F0
    o['T'] = 2 * int(mT.sum()); o['S1'] = 2 * int(mS1.sum()); o['S'] = 2 * int(mS.sum()); o['W1'] = 2 * int((an['III'] & ~F0).sum())
    o['W'] = 2 * int(mW.sum()); o['NP'] = 2 * int(mN.sum()); o['BAD'] = 2 * int(((an['N'] | an['II'] | an['III']) & ~F0).sum())
    o['nA'] = nprime(C + P, n); o['nA2'] = nprime(C + Q, n)
    o['injS'] = (2 * nrows(S20[mS][:, :18]), 2 * nrows(S20[mS][:, list(range(16)) + [18, 19]]))
    RW = S20[mW][:, :16]; o['XW'] = 2 * nrows(RW)
    ac = anal(C, n); o['splitC'] = split_of(ac); o['sC'] = 0; o['sCfull'] = 0; o['skipped divisors counted'] = nskip
    if ac['cl'] is not None:
        FC = ac['F0']; o['XII'] = 2 * int((ac['II'] & ~FC).sum()); o['XIII'] = 2 * int((ac['III'] & ~FC).sum())
        o['X'] = 2 * int(((ac['II'] | ac['III']) & ~FC).sum()); o['NC'] = 2 * int((ac['N'] & ~FC).sum())
        if len(ac['cl']) == 3:
            j1 = ac['j0']; ck = sorted(ac['cl'], key=lambda c: -ac['cl'][c]); S16 = ac['S']
            cs = [S16[:, [k for k in range(16) if C[k] % 3 ** j1 == c]].sum(axis=1, dtype=np.int64) for c in ck]
            eqc = (cs[0] == cs[1]) & (cs[1] == cs[2])
            o['TC'] = 2 * int((ac['II'] & ~FC & eqc).sum()); o['S1C'] = 2 * int((ac['II'] & ~FC & ~eqc).sum())
            # the signings of W's restrictions that lie in II(C), unequal sums, and NOT in III(C)
            if len(RW):
                w = (1 << np.arange(16, dtype=np.int64)); codes = np.unique(((RW > 0).astype(np.int64)) @ w)
                allc = ((S16 > 0).astype(np.int64)) @ w; pos = {int(c): k for k, c in enumerate(allc.tolist())} if False else None
                srt = np.argsort(allc); ix = srt[np.searchsorted(allc[srt], codes)]
                o['sC'] = 2 * int((ac['II'][ix] & ~eqc[ix] & ~ac['III'][ix]).sum())
                o['sCfull'] = 2 * int((ac['II'][ix] & ~eqc[ix]).sum())      # the text's s_C: all signings of S'(C) counted in X_W
                o['XW_T'] = 2 * int((ac['II'][ix] & eqc[ix]).sum()); o['XW_III'] = 2 * int((ac['III'][ix] & ~(ac['II'][ix] & eqc[ix])).sum())
    else: o['X'] = 0
    if o['splitC'] != (6, 6, 4): o['sC_other'] = o['sC']; o['sC'] = 0; o['sCfull'] = 0      # s_C is defined for the 3-split (6,6,4) of C only
    o['ZC'] = zc(C, n); o['live5C'] = live5(C, n)
    o['BC'] = 0 if ac['cl'] is None else 2 * int(((ac['II'] | ac['III']) & ~ac['N']).sum())      # |Bad(C) outside F0(C) and N'(C)|
    o['s5'] = struct5(B, n); o['c5'] = tuple(sorted(Counter(b % 5 for b in B).values(), reverse=True)); o['c7'] = tuple(sorted(Counter(b % 7 for b in B).values(), reverse=True))
    if check:
        assert o['T'] == 22880 and o['BAD'] <= 22880 + o['S'] + o['W'] + o['NP'], ('(1)', B, n, o)
        assert o['S'] <= min(o['nA'], o['nA2']) <= 544 and o['injS'] == (o['S'], o['S']), ('(2)', B, n, o)
        assert o['W'] <= 4 * o['XW'] and o['XW'] <= 2208 + o['sC'] and o['sC'] <= 18 and (o['sC'] == 0 or o['splitC'] == (6, 6, 4)), ('(3)', B, n, o)
        assert o['NP'] <= 2178 and (o['NP'] <= 2106 or (o['s5'] is not None and o['s5'][1] == (4, 4, 4, 4, 4))), ('(4)', B, n, o)
        assert 4 * o['sC'] + o['S'] + o['NP'] <= 2722, ('(5)', B, n, o)
        assert o['BAD'] <= 34434, ('(6)', B, n, o)
        # after the reports: Remark W20' (the second referee's E2): X_W <= |Z(C)| <= the number of the 3-split of C
        assert o['XW'] <= o['ZC'] <= ROWB.get(o['splitC'], 2028) + (18 if o['splitC'] == (6, 6, 4) else 0), ('Remark W20\'', B, n, o)
        assert o['sC'] <= o['sCfull'] <= 18 and o['XW'] <= 2208 + o['sCfull'], ('s_C as the text has it', B, n, o)
        if P[0] == P[1] and Q[0] == Q[1]: assert o['XW'] == o['BC'], ("Remark W20' (iii)", B, n, o)
        # Remark W20'' (the third referee's E3): C of 3-split (10,4,2) without a live level of 5: at most 2160
        if o['splitC'] == (10, 4, 2) and not o['live5C']: assert o['ZC'] <= 2160, ('Remark W20\'\'', B, n, o)
        # Remark W20''' (the second referee's E5): (6,6,4), X_W = 2208, s_C = 0: the two classes of six split at different levels
        if o['splitC'] == (6, 6, 4) and o['XW'] == 2208 and o['sCfull'] == 0:
            j1 = ac['j0']; six = [[b for b in C if b % 3 ** j1 == c] for c in ac['cl'] if ac['cl'][c] == 6]
            lv = [split_level(K, n) for K in six]; o['levels of the sixes'] = tuple(lv)
            assert None not in lv and lv[0] != lv[1], ('Remark W20\'\'\'', B, n, o)
    return o
if __name__ == '__main__':
    t0 = time.time()
    recs = [(2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598])]
    for n, B in recs:
        print(n, B, pieces(B, n), '%.1f s' % (time.time() - t0), flush=True)
