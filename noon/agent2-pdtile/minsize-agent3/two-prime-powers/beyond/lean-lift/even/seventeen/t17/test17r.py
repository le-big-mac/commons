"""Tests of the statements of result.md (role T17) against exact counts over all signings, from the definition.
usage: test17.py KIND SEED SECONDS      (kinds: family near tree rows c16 a11 n7)"""
import sys, time, random, itertools
import numpy as np
from math import comb
from lib17 import badvecs, divisors, factor, vp, classes, split3, live, signs, crt, random_tree_multiset, partitions
import tables17 as T
PR = [5, 7, 11, 13, 17]
def canon5(tab): return {(tuple(sorted(gs)), R): v for (gs, R), v in tab.items()}
C5 = {17: canon5(T.T5_17), 16: canon5(T.T5_16), 11: canon5(T.T5_11), 12: canon5(T.T5_12)}
TQ = {17: {7: T.T7_17, 11: T.T11_17, 13: T.T13_17, 17: T.T17_17}, 16: {7: T.T7_16, 11: T.T11_16, 13: T.T13_16, 17: {}}}
MAXN = {17: {5: 3432, 7: 932, 11: 70, 13: 20, 17: 2}, 16: {5: 128, 7: 70, 11: 8, 13: 2, 17: 0}}
def cnt(v): return 2 * int(v.sum())
def lp(e): return max(factor(e))
class An:
    """exact analysis of a multiset B on Z_n"""
    def __init__(self, B, n, divs=None):
        self.B = B; self.n = n; self.m = m = len(B)
        self.bv = badvecs(B, n, divs)
        self.Z = np.zeros(1 << (m - 1), bool)
        self.live = {p: live(B, n, p) for p in factor(n) if p != 3}
        self.F0 = self.bv[1]
        self.bad = self.Z.copy()
        for d in self.bv: self.bad |= self.bv[d]
        self.N = self.Z.copy(); self.Nq = {q: self.Z.copy() for q in PR}
        for e in self.bv:
            if e % 3 == 0: continue
            self.N |= self.bv[e]
            if e > 1 and self.all_live(self.live, e): self.Nq[lp(e)] |= self.bv[e]
        self.j0, self.split, self.parts = split3(B, n)
    @staticmethod
    def all_live(lv, e): return all(a in lv[p] for p, a in factor(e).items())
    def heavy(self, q, big):
        for i, fulls in self.live.get(q, {}).items():
            for sizes, R, parts in fulls:
                if R == 0 and sizes == (big,) + (1,) * (q - 1): return i, parts[0], [c[0] for c in parts[1:]]
        return None
    def sums(self, v): return sorted({int(abs(t)) for t in signs(self.m)[v].sum(1)})
def one_class(B, idx, mod): return len({B[i] % mod for i in idx}) == 1
def has_struct(B, idx, n, q, sizes):
    """levels k of q at which the sub-multiset idx has the structure (sizes; 0)"""
    A = [B[i] for i in idx]
    return [i for i, fulls in live(A, n, q).items() if any(R == 0 and s == sizes for s, R, _ in fulls)]
STAT = {}
CNT = {}
ROW2 = {(13, 3, 1): 14834, (11, 3, 3): 15280, (9, 5, 3): 14880, (7, 7, 3): 15000}
def note(key, val):
    if key not in STAT or val > STAT[key]: STAT[key] = val
def check_Nq(a, tag):
    """the statements on N_q by structure (Lemma B17 for seventeen elements; Lemma C16, outside sum 0, for sixteen)"""
    m = a.m; B = a.B; n = a.n; out = (m == 16)
    un = a.F0.copy()
    for q in PR: un |= a.Nq[q]
    assert (un == a.N).all(), (tag, 'N is not F0 and the N_q', B, n)
    val = {}
    for q in PR:
        v = a.Nq[q] & ~a.F0 if out else a.Nq[q]
        val[q] = c = cnt(v); note((m, 'N_%d' % q), c)
        assert c <= MAXN[m][q], (tag, 'N_q', q, c, B, n)
    # 5: level by level
    if 5 in a.live:
        nonempty = 0
        for i, fulls in a.live[5].items():
            pv = a.bv[5 ** i] & ~a.F0 if out else a.bv[5 ** i]
            c = cnt(pv); nonempty += (c > 0)
            if any(len({r % 2 for r in s}) == 2 for s, R, _ in fulls): bound = 0
            else: bound = C5[m][(tuple(sorted(s for s, R, _ in fulls)), m - sum(sum(s) for s, R, _ in fulls))]
            assert c <= bound, (tag, 'pure 5 level', i, c, bound, B, n)
            note((m, 'pure5', tuple(sorted(s for s, R, _ in fulls))), c)
        assert nonempty <= 1, (tag, 'two levels of 5', B, n)
    for q in (7, 11, 13, 17):
        if q in a.live and a.live[q]:
            i = min(a.live[q]); bound = min(TQ[m][q][(s, R)] for s, R, _ in a.live[q][i])
            assert val[q] <= bound, (tag, 'level of', q, val[q], bound, B, n)
            for s, R, _ in a.live[q][i]:
                if len(a.live[q][i]) == 1: note((m, 'level', q, s, R), val[q])
        else: assert val.get(q, 0) == 0, (tag, 'no live level', q, B, n)
    return val
def check17(B, n, tag, divs=None):
    a = An(B, n, divs); m = 17; total = cnt(a.bad)
    assert not a.F0.any()
    val = check_Nq(a, tag)
    h5 = a.heavy(5, 13); h7 = a.heavy(7, 11); h11 = a.heavy(11, 7); h13 = a.heavy(13, 5); h17 = a.heavy(17, 1)
    cN = cnt(a.N); note('N', cN)
    assert cN <= 4448, (tag, 'N', cN, B, n)
    assert (cN == 4448) == bool(h5 and h7 and h11 and h13 and h17), (tag, 'N = 4448', cN, B, n)
    if not h5: assert cN <= 3796, (tag, 'N, not heavy at 5', cN, B, n)
    # ---- added after the reports: 3788 with its case of equality; the step; 932 exactly when
    s113 = any(R == 0 and s_ == (11, 3, 1, 1, 1) for i_, fulls in a.live.get(5, {}).items() for s_, R, _ in fulls)
    if not h5:
        assert cN <= 3788, (tag, 'N, not heavy at 5: 3788', cN, B, n)
        assert (cN == 3788) == bool(s113 and h7 and h11 and h13 and h17), (tag, 'N = 3788', cN, B, n)
        note('N, not heavy at 5', cN)
    if h7:
        l_, T7_, S7_ = h7
        i0 = next((i for i in range(1, vp(n, 5) + 1) if len({b % 5 ** i for b in B}) > 1), None)
        if i0 is not None and any(len(c) == 1 for c in classes(B, range(m), 5 ** i0).values()):
            assert val[7] == 924, (tag, 'the step', val[7], B, n); CNT['the step applied'] = CNT.get('the step applied', 0) + 1
        A_ = T7_ + [S7_[0]]; lA = live([B[i] for i in A_], n, 5); c932 = False
        if lA:
            i1 = min(lA); c932 = any(R == 0 and s_ == (4, 2, 2, 2, 2) for s_, R, _ in lA[i1]) and one_class(B, S7_, 5 ** i1)
        assert (val[7] == 932) == c932, (tag, '932 exactly when', val[7], c932, B, n)
        if c932: CNT['N_7 = 932'] = CNT.get('N_7 = 932', 0) + 1
    note('signings shared by N_7 and N_17', cnt(a.Nq[7] & a.Nq[17]))
    # (B5)
    if h5:
        assert val[5] == 3432 and a.sums(a.Nq[5]) == [5] and (a.Nq[5] == a.bv[5 ** h5[0]]).all(), (tag, 'B5 heavy', B, n)
    else: assert val[5] <= 2772, (tag, 'B5 not heavy', val[5], B, n)
    # (B7)
    if h7:
        l = h7[0]; assert cnt(a.bv[7 ** l]) == 924 and not (a.bv[7 ** l] & ~a.Nq[7]).any() and 924 <= val[7] <= 932, (tag, 'B7 heavy', val[7], B, n)
        if h5: assert val[7] == 924, (tag, 'B7 heavy at 5 and 7', val[7], B, n)
        note('N_7 heavy at 7', val[7])
    else:
        assert val[7] <= 762, (tag, 'B7 not heavy', val[7], B, n); note('N_7 not heavy at 7', val[7])
    if h5: assert val[7] <= 924, (tag, 'B7 heavy at 5', val[7], B, n)
    # (B11), (B13), (B17)
    assert (val[11] == 70) == bool(h11) and (h11 or val[11] <= 60), (tag, 'B11', val[11], B, n)
    if h11: assert a.sums(a.Nq[11]) == [11]
    assert (val[13] == 20) == bool(h13) and (h13 or val[13] <= 18), (tag, 'B13', val[13], B, n)
    if h13: assert a.sums(a.Nq[13]) == [13]
    assert (val[17] == 2) == bool(h17) and val[17] in (0, 2), (tag, 'B17', val[17], B, n)
    split = a.split; note(('total', split), total)
    assert total <= T.ROW[split] and total <= 17394, (tag, 'row', split, total, B, n)
    assert total <= ROW2.get(split, T.ROW[split]), (tag, 'sharper row', split, total, B, n)
    for p_, bound_ in ((17, 17392), (13, 17374), (11, 17318), (7, 16400)):
        if n % p_:
            assert total <= bound_, (tag, 'modulus prime to', p_, total, B, n); note(('largest count on a modulus prime to', p_), total)
    res = {'total': total, 'split': split, 'val': val}
    if a.j0 is None:
        assert (a.bad == a.N).all(); return res
    j0 = a.j0; II = a.Z.copy(); III = a.Z.copy()
    for d in a.bv:
        j = vp(d, 3)
        if j == j0: II |= a.bv[d]
        elif j > j0: III |= a.bv[d]
        elif j > 0: assert not (a.bv[d] & ~a.N).any(), (tag, 'Lemma T, j < j0', d, B, n)
    if split != (15, 1, 1):
        Nc, IIc, IIIc = T.row(split)
        assert cnt(II & ~a.N) <= IIc and cnt(III) <= IIIc, (tag, 'columns', split, cnt(II & ~a.N), cnt(III), B, n)
        if len(split) == 3:
            assert cnt(II) <= IIc, (tag, 'column II, all of II', split, cnt(II), B, n); note(('all of II', split), cnt(II))
        if split in ((16, 1), (14, 2, 1)): assert (a.bad == a.N).all()
        if len(split) == 2: assert not (II & ~a.N).any(), (tag, 'two classes: II in N', B, n)
        note(('II outside N', split), cnt(II & ~a.N)); note(('III', split), cnt(III))
        return res
    # ---- the main case (15,1,1): Lemmas D17, E17, Theorems 1, 2
    C, (u1,), (u2,) = a.parts
    assert not III.any(), (tag, 'D1', B, n)
    X = a.bv[3 ** j0]; assert cnt(X) == 12870 and a.sums(X) == [3], (tag, 'X', B, n)
    A = signs(m); assert (A[X][:, u1] == A[X][:, u2]).all()
    D = [B[i] for i in range(m) if i != u2]
    liveD = {p: live(D, n, p) for p in factor(n) if p != 3}
    Y = II & ~X; Yq = {q: a.Z.copy() for q in PR}
    for d in a.bv:
        if vp(d, 3) == j0 and d > 3 ** j0:
            e = d // 3 ** j0
            if a.bv[d].any():
                assert (B[u1] - B[u2]) % e == 0, (tag, 'D2: e | u1 - u2', B, n)
                assert (A[a.bv[d]][:, u1] == A[a.bv[d]][:, u2]).all(), (tag, 'D2: signs', B, n)
            if An.all_live(liveD, e): Yq[lp(e)] |= a.bv[d] & ~X
    un = a.Z.copy()
    for q in PR: un |= Yq[q]
    assert (un == Y).all(), (tag, 'Y is the union of the Y_q', B, n)
    assert ((X | a.N | Y) == a.bad).all(), (tag, 'D3', B, n)
    y = {q: cnt(Yq[q]) for q in PR}
    for q in PR: note('Y_%d' % q, y[q])
    assert y[5] <= 128 and y[7] <= 70 and y[11] <= 8 and y[13] <= 2 and y[17] == 0, (tag, 'Y bounds', y, B, n)
    if h5:
        assert y[5] == 0, (tag, 'E5', B, n)
        assert val[13] + y[13] <= 20 and (y[13] == 0 or val[13] == 0), (tag, 'E13', B, n)
        note('heavy at 5: N_13 + Y_13', val[13] + y[13]); note('heavy at 5: Y_13', y[13])
    c7 = None
    if h7:
        l, T7, S7 = h7
        if not (u1 in T7 and u2 in T7): assert y[7] == 0, (tag, 'E7 a', B, n)
        else:
            Ap = [i for i in T7 if i != u2] + [S7[0]]
            ks = has_struct(B, Ap, n, 5, (7, 1, 1, 1, 1))
            c7 = any(one_class(B, S7, 5 ** k) and (B[u1] - B[u2]) % 5 ** k == 0 for k in ks)
            assert (y[7] == 70) == c7 and (c7 or y[7] <= 60), (tag, 'E7 b', y[7], c7, B, n)
        assert val[11] + y[11] <= 76, (tag, 'E11 c', val[11], y[11], B, n)
        note('heavy at 7: N_11 + Y_11', val[11] + y[11])
        if h11:
            a_, T11, S11 = h11
            if not (u1 in T11 and u2 in T11): assert y[11] == 0, (tag, 'E11 b', B, n)
            else:
                App = [i for i in T11 if i != u2] + [S11[0]]
                ks = has_struct(B, App, n, 5, (3, 1, 1, 1, 1))
                c11 = any(one_class(B, S11, 5 ** k) and (B[u1] - B[u2]) % 5 ** k == 0 for k in ks)
                assert (y[11] == 6) == c11 and y[11] <= 6 and (c11 or y[11] <= 4), (tag, 'E11 equality', y[11], c11, B, n); note('Y_11 with heavy at 7, (7,1^10) at 11, u in T_11, without the conditions for 6', 0 if c11 else y[11])
    if h11 and not h7:
        a_, T11, S11 = h11
        if not (u1 in T11 and u2 in T11): assert y[11] == 0, (tag, 'E11 b', B, n)
    # Theorem 1 by cases
    if not h5: assert total <= 16866, (tag, 'not heavy at 5', total, B, n); note('total (15,1,1), not heavy at 5', total)
    elif not h7: assert total <= 17232, (tag, 'heavy at 5, not at 7', total, B, n); note('total (15,1,1), heavy at 5, not at 7', total)
    # Theorem 2
    conds = None
    if h5 and h7 and h11 and h13 and h17:
        S5 = set(h5[2]); S7 = set(h7[2]); S11 = set(h11[2]); T13 = set(h13[1]); U = {u1, u2}
        c_vii = not (U & S5 or U & S7 or S5 & S7); c_viii = not (U & S5 or U & S11 or S5 & S11); c_ix = not (U <= T13)
        conds = (c_vii, c_viii, c_ix)
        assert (total == 17394) == (c_vii and c_viii and c_ix), (tag, 'Theorem 2', total, conds, B, n)
        note(('total with (i)-(vi) and (vii),(viii),(ix) =', conds), total)
        assert total == 17318 + 70 * c_vii + 6 * c_viii - 2 * (c_viii and not c_ix), (tag, 'Proposition 4 (c)', total, conds, B, n)
        assert y[7] == 70 * c_vii and y[11] == 6 * c_viii and y[5] == 0 and y[13] == 0, (tag, 'Proposition 4 (a), (b)', y, conds, B, n)
        if c_vii and c_viii:
            assert total == 17394 - 2 * (not c_ix), (tag, 'Remark 2', total, B, n)
            assert a.sums(Yq[7]) == [1, 5, 9, 15] and a.sums(Yq[11]) == [3, 9, 13]
            ov = cnt(Yq[11] & a.Nq[13]); assert ov == 2 * (not c_ix)
    else: assert total <= 17392, (tag, 'Theorem 2, a structure missing', total, B, n)
    # ---- added after the reports
    if h11 and y[11] > 6:
        assert val[7] == 0 and any(R == 0 and s_ == (10, 2, 1, 1, 1, 1, 1) for i_, fulls in a.live.get(7, {}).items() for s_, R, _ in fulls), (tag, 'Y_11 above 6', B, n)
        CNT['Y_11 = 8 beside N_11 = 70'] = CNT.get('Y_11 = 8 beside N_11 = 70', 0) + 1
    U = {u1, u2}; c_vii = c_viii = None
    if h5 and h7:
        S5 = set(h5[2]); S7 = set(h7[2]); c_vii = not (U & S5 or U & S7 or S5 & S7)
        assert y[7] == 70 * c_vii, (tag, 'Proposition 4 (a) with (i), (ii), (iii)', y[7], c_vii, B, n)
        CNT['Proposition 4 (a) asserted'] = CNT.get('Proposition 4 (a) asserted', 0) + 1
        if h11:
            S11 = set(h11[2]); c_viii = not (U & S5 or U & S11 or S5 & S11)
            assert y[11] == 6 * c_viii, (tag, 'Proposition 4 (b) with (i) to (iv)', y[11], c_viii, B, n)
            CNT['Proposition 4 (b) asserted'] = CNT.get('Proposition 4 (b) asserted', 0) + 1
    exact = None
    if h5 and h7 and h11:
        t13 = [parts for i_, fulls in a.live.get(13, {}).items() for s_, R, parts in fulls if R == 0 and s_ == (3, 3) + (1,) * 11]
        if c_vii and c_viii:
            if h13: exact = 17394 - 2 * (U <= set(h13[1])) - 2 * (not h17)
            elif t13:
                A3, B3 = set(t13[0][0]), set(t13[0][1]); each = (u1 in A3 and u2 in B3) or (u1 in B3 and u2 in A3)
                exact = 17392 - 2 * each - 2 * (not h17)
        elif c_vii and h13 and h17: exact = 17388
    if exact is not None:
        assert total == exact, (tag, 'the lists for 17394 to 17388', total, exact, B, n); CNT[('count', exact)] = CNT.get(('count', exact), 0) + 1
    else:
        assert total <= 17386, (tag, 'at most 17386 outside the lists', total, B, n); CNT['outside the lists, at most 17386'] = CNT.get('outside the lists, at most 17386', 0) + 1
    res.update(y=y, conds=conds, h=(bool(h5), bool(h7), bool(h11), bool(h13), bool(h17)))
    return res
# ---------------- generators
def residues(rng, p, m, single, big_res=None):
    """residues modulo p: the indices of `single` get distinct residues other than that of the rest"""
    rs = rng.sample(range(p), len(single) + 1)
    out = [rs[0]] * m
    for i, r in zip(single, rs[1:]): out[i] = r
    return out
def shape_res(rng, p, m, sizes, order=None):
    """residues modulo p with the given class sizes, over a random order of the indices (or the given order)"""
    idx = list(range(m)) if order is None else list(order)
    if order is None: rng.shuffle(idx)
    rs = rng.sample(range(p), len(sizes)); out = [0] * m; pos = 0
    for s, r in zip(sizes, rs):
        for i in idx[pos:pos + s]: out[i] = r
        pos += s
    return out
def gen_family(rng):
    """(i) to (vi) hold on Z_255255; (vii), (viii), (ix) each forced with probability about 1/2"""
    m = 17; idx = list(range(m)); rng.shuffle(idx)
    u = idx[:2]; rest = idx[2:]
    f7 = rng.random() < 0.6; f8 = rng.random() < 0.6
    if f7 or f8: S5 = rest[:4]
    else: S5 = rng.sample(range(m), 4)
    others = rest[4:]   # eleven
    S7 = rng.sample(others, 6) if f7 else rng.sample(range(m), 6)
    S11 = others[:10] if f8 else rng.sample(range(m), 10)
    r = rng.random()
    if r < 0.4: T13 = set(u) | set(rng.sample([i for i in range(m) if i not in u], 3))
    elif r < 0.7: T13 = {u[0]} | set(rng.sample([i for i in range(m) if i not in u], 4))
    else: T13 = set(rng.sample(range(m), 5))
    S13 = [i for i in range(m) if i not in T13]
    cols = [residues(rng, 3, m, u), residues(rng, 5, m, S5), residues(rng, 7, m, S7), residues(rng, 11, m, S11),
            residues(rng, 13, m, S13), rng.sample(range(17), 17)]
    mods = [3, 5, 7, 11, 13, 17]
    return [crt([c[i] for c in cols], mods) for i in range(m)], 255255
TOP5 = [(13, 1, 1, 1, 1), (13, 1, 1, 1, 1), (11, 3, 1, 1, 1), (9, 5, 1, 1, 1), (7, 7, 1, 1, 1), (12, 2, 1, 1, 1), (9, 2, 2, 2, 2), (7, 4, 2, 2, 2), (5, 4, 4, 2, 2), (6, 5, 2, 2, 2), (17,), (16, 1)]
TOP7 = [(11, 1, 1, 1, 1, 1, 1), (11, 1, 1, 1, 1, 1, 1), (9, 3, 1, 1, 1, 1, 1), (7, 5, 1, 1, 1, 1, 1), (10, 2, 1, 1, 1, 1, 1), (8, 4, 1, 1, 1, 1, 1), (7, 3, 3, 1, 1, 1, 1), (5, 2, 2, 2, 2, 2, 2), (4, 3, 2, 2, 2, 2, 2), (17,), (9, 2, 2, 1, 1, 1, 1)]
TOP11 = [(7,) + (1,) * 10, (7,) + (1,) * 10, (5, 3) + (1,) * 9, (6, 2) + (1,) * 9, (3, 3, 3) + (1,) * 8, (17,), (7,) + (1,) * 9 + (1,)]
TOP13 = [(5,) + (1,) * 12, (5,) + (1,) * 12, (3, 3) + (1,) * 11, (4, 2) + (1,) * 11, (17,)]
def gen_near(rng):
    """3-split (15,1,1) (mostly); at each prime a structure from a short list; the single elements often nested"""
    m = 17; mods = [3, 5, 7, 11, 13, 17]
    order = list(range(m)); rng.shuffle(order)
    cols = []
    s3 = (15, 1, 1) if rng.random() < 0.85 else rng.choice([(13, 3, 1), (11, 3, 3), (13, 2, 2), (15, 2), (16, 1), (17,), (7, 5, 5)])
    for p, top in ((3, [s3]), (5, TOP5), (7, TOP7), (11, TOP11), (13, TOP13)):
        sizes = rng.choice(top)
        mode = rng.random()
        if mode < 0.45:      # big class first along the common order, with a random rotation of the tail
            k = sizes[0]; o = order[:]
            if rng.random() < 0.7:
                tail = o[2:]; rng.shuffle(tail); o = o[:2] + tail      # keep u1, u2 in the big class
            cols.append(shape_res(rng, p, m, sizes, o))
        elif mode < 0.7:     # singles first along the common order
            o = order[::-1]; cols.append(shape_res(rng, p, m, sizes, o))
        else: cols.append(shape_res(rng, p, m, sizes))
        if p == 3:
            # put the single elements of 3 at the head of the common order
            c = cols[0]; big = max(set(c), key=c.count); sing = [i for i in range(m) if c[i] != big]
            order = sing + [i for i in order if i not in sing]
    cols.append(rng.sample(range(17), 17) if rng.random() < 0.8 else [rng.randrange(17) for _ in range(m)])
    return [crt([c[i] for c in cols], mods) for i in range(m)], 255255
MODS_TREE = [255255, 255255, 15015, 45045, 75075, 105105, 3465, 10395, 17325, 24255, 1155, 5775, 8085, 1365, 315, 945, 1575, 2205, 4725, 105, 525, 735, 85085, 5005, 35 * 35, 385, 2695, 1925]
def gen_tree(rng):
    n = rng.choice(MODS_TREE)
    return random_tree_multiset(rng, 17, n, heavy_bias=rng.choice([0.2, 0.4, 0.7, 0.9])), n
SPL = [s for s in T.SPLITS]
def gen_rows(rng):
    """a prescribed 3-split at a random level; random trees at the other primes; repeated elements inside classes often"""
    split = rng.choice(SPL)
    n3 = rng.choice([3, 9, 9, 27, 27, 81]); rest = rng.choice([5, 7, 35, 35, 25, 49, 55, 175, 245, 385, 5005, 85085, 1])
    n = n3 * rest; m = 17
    a3 = vp(n3, 3)
    base = random_tree_multiset(rng, m, rest * 3, heavy_bias=rng.choice([0.2, 0.5, 0.9])) if rest > 1 else [0] * m
    if rest > 1 and rng.random() < 0.5:
        # make elements coincide modulo `rest` in pairs or in blocks
        k = rng.choice([2, 3, 4, 6]); pool = rng.sample(base, k); base = [rng.choice(pool) for _ in range(m)]
    idx = list(range(m)); rng.shuffle(idx)
    j0 = rng.randint(1, a3)
    digs = rng.sample(range(3), len(split)); r3 = [0] * m; pos = 0
    for s, dg in zip(split, digs):
        part = idx[pos:pos + s]; pos += s
        for i in part:
            r3[i] = dg * 3 ** (j0 - 1)
            # deeper digits: a random sub-tree, biased to splits of the kind (r-2,1,1)
        if j0 < a3 and len(part) >= 2:
            sub = part[:]; rng.shuffle(sub)
            for lev in range(j0, a3):
                mode = rng.random()
                if mode < 0.5 and len(sub) >= 3:
                    r3[sub[0]] += 1 * 3 ** lev; r3[sub[1]] += 2 * 3 ** lev; sub = sub[2:]
                elif mode < 0.8:
                    for i in sub: r3[i] += rng.randrange(3) * 3 ** lev
                    break
    B = [crt([r3[i], base[i] % rest], [n3, rest]) for i in range(m)] if rest > 1 else r3
    return B, n
def run17(gen, seed, secs, tag):
    rng = random.Random(seed); t0 = time.time(); k = 0; hist = {}
    while time.time() - t0 < secs:
        B, n = gen(rng); r = check17(B, n, tag); k += 1
        key = (r['split'] == (15, 1, 1), r.get('h'), r.get('conds'))
        hist.setdefault(key, {}); hist[key][r['total']] = hist[key].get(r['total'], 0) + 1
    print(tag, 'seed', seed, ':', k, 'multisets of seventeen elements, no failure')
    for key in sorted(hist, key=str):
        tot = hist[key]; print('  main split, structures (5,7,11,13,17), (vii,viii,ix):', key, ' multisets:', sum(tot.values()), ' largest count:', max(tot), ' counts met:', len(tot))
    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
    for key in sorted(CNT, key=str): print('  how often:', key, CNT[key])
# ---------------- sixteen elements (Lemma C16)
P5_16 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]
P7_16 = [(10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (5, 4, 3, 1, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (2,) * 7, (5, 4, 1, 1, 1, 1, 1), (8, 1, 1, 1, 1, 1, 1), (1,) * 7]
P11_16 = [(6,) + (1,) * 10, (4, 3) + (1,) * 9, (4,) + (1,) * 10, (1,) * 11]
def two_level(rng, p, m, sizes, order):
    """residues modulo p^2: `sizes` laid at level 2 inside one class; the left-over elements in other classes modulo p"""
    k = sum(sizes); o = list(order); out = [0] * m
    inner = shape_res(rng, p, k, sizes, range(k))
    c0 = rng.randrange(p)
    for t, i in enumerate(o[:k]): out[i] = c0 + p * inner[t]
    left = o[k:]
    if left:
        mode = rng.random()
        if mode < 0.5:   # all left-over elements in one other class, one subclass
            c1 = rng.choice([c for c in range(p) if c != c0]); d1 = rng.randrange(p)
            for i in left: out[i] = c1 + p * d1
        elif mode < 0.8:   # one other class, random subclasses in pairs
            c1 = rng.choice([c for c in range(p) if c != c0])
            ds = [rng.randrange(p) for _ in range((len(left) + 1) // 2)]
            for t, i in enumerate(left): out[i] = c1 + p * ds[t // 2]
        else:
            for i in left: out[i] = rng.choice([c for c in range(p) if c != c0]) + p * rng.randrange(p)
    return out
def gen16(rng):
    m = 16; r = rng.random()
    if r < 0.3:
        n = rng.choice([25, 125, 175, 35, 55, 385, 1225, 245, 275, 65, 455, 5005, 715, 1001, 5 * 7 * 13 * 11])
        return random_tree_multiset(rng, m, n, heavy_bias=rng.choice([0.2, 0.5, 0.9])), n
    order = list(range(m)); rng.shuffle(order)
    if r < 0.5:       # structures of 5 with sum not 0
        sizes = rng.choice(P5_16); n = rng.choice([25, 125, 175])
        if sum(sizes) == m and rng.random() < 0.5: c5 = shape_res(rng, 5, m, sizes, order); p5 = 5
        else: c5 = two_level(rng, 5, m, sizes, order); p5 = 25
        if n == 125: p5 = 125; c5 = [c + 25 * rng.choice([0, 0, 1, 2]) for c in c5] if p5 == 125 and max(c5) < 25 else c5
        if n == 175:
            if p5 == 5: c5 = [c + 5 * rng.randrange(5) * (rng.random() < 0.3) for c in c5]
            c7 = [rng.randrange(7) for _ in range(m)] if rng.random() < 0.5 else shape_res(rng, 7, m, rng.choice(P7_16), order)
            return [crt([c5[i], c7[i]], [25, 7]) for i in range(m)], 175
        return [c % n for c in c5], n
    if r < 0.85:      # structures of 7, with a matching structure of 5 on T + b0 half of the time
        sizes = rng.choice(P7_16); k = sum(sizes)
        two = (k < m) or rng.random() < 0.3
        c7 = two_level(rng, 7, m, sizes, order) if two else shape_res(rng, 7, m, sizes, order)
        p7 = 49 if two else 7
        mode = rng.random()
        if mode < 0.6 and sizes[-1] == 1:
            # the single elements of the group of 7 into one class of 5; the largest subclass + b0 gets a structure of 5
            big = order[:sizes[0]]; nsing = sum(1 for s in sizes if s == 1)
            sing = order[k - nsing:k]; mid = order[sizes[0]:k - nsing]; left = order[k:]
            A = big + [sing[0]]; r_ = len(A)
            cand = {11: [(7, 1, 1, 1, 1), (5, 3, 1, 1, 1), (3, 3, 3, 1, 1)], 9: [(5, 1, 1, 1, 1), (3, 3, 1, 1, 1)], 8: [(8,), (4, 4), (2, 2, 2, 2)], 7: [(3, 1, 1, 1, 1)],
                    6: [(6,), (2, 2, 2), (4, 2)], 5: [(1, 1, 1, 1, 1)], 4: [(4,), (2, 2)], 2: [(2,)], 3: [(3,)], 1: [(1,)]}[r_]
            sh = rng.choice(cand); oA = A[:]; rng.shuffle(oA)
            cA = shape_res(rng, 5, r_, sh, range(r_)); c5 = [0] * m
            for t, i in enumerate(oA): c5[i] = cA[t]
            for i in sing: c5[i] = c5[sing[0]]
            for i in mid + left: c5[i] = rng.choice([c5[sing[0]], rng.randrange(5)])
            if mid and rng.random() < 0.6:
                # the second subclass + b0: five equal residues, or the structure (1^5) for four elements + b0
                if len(mid) == 4 and sizes[1] == 4:
                    rs = [x for x in range(5) if x != c5[sing[0]]]; rng.shuffle(rs)
                    for i, x in zip(mid, rs): c5[i] = x
                else:
                    for i in mid: c5[i] = c5[sing[0]]
        else: c5 = [rng.randrange(5) for _ in range(m)]
        return [crt([c5[i], c7[i]], [5, p7]) for i in range(m)], 5 * p7
    # structures of 11 with primes 5, 7 below
    sizes = rng.choice(P11_16); k = sum(sizes)
    c11 = shape_res(rng, 11, m, sizes, order) if k == m else two_level(rng, 11, m, sizes, order)
    p11 = 11 if k == m else 121
    big = order[:sizes[0]]; nsing = sum(1 for s in sizes if s == 1); sing = order[k - nsing:k]; mid = order[sizes[0]:k - nsing]; left = order[k:]
    c5 = [0] * m; c7 = [0] * m
    A = big + [sing[0]]
    if len(A) == 7:
        cA = shape_res(rng, 5, 7, rng.choice([(3, 1, 1, 1, 1), (7,), (2, 2, 1, 1, 1)]), range(7)); dA = shape_res(rng, 7, 7, rng.choice([(1,) * 7, (7,), (2, 1, 1, 1, 1, 1)]), range(7))
    elif len(A) == 5:
        cA = shape_res(rng, 5, 5, (1, 1, 1, 1, 1), range(5)); dA = [0] * 5
    else:
        cA = [0] * len(A); dA = [0] * len(A)
    oA = A[:]; rng.shuffle(oA)
    for t, i in enumerate(oA): c5[i] = cA[t]; c7[i] = dA[t]
    for i in sing: c5[i] = c5[sing[0]]; c7[i] = c7[sing[0]]
    for i in mid + left:
        c5[i] = rng.choice([c5[sing[0]], rng.randrange(5)]); c7[i] = rng.choice([c7[sing[0]], rng.randrange(7)])
    if rng.random() < 0.5:
        return [crt([c5[i], c11[i]], [5, p11]) for i in range(m)], 5 * p11
    return [crt([c5[i], c7[i], c11[i]], [5, 7, p11]) for i in range(m)], 35 * p11
def run16(seed, secs):
    rng = random.Random(seed); t0 = time.time(); k = 0
    while time.time() - t0 < secs:
        B, n = gen16(rng); a = An(B, n); k += 1
        val = check_Nq(a, 'c16')
        note((16, "N' (outside sum 0)"), cnt(a.N & ~a.F0))
    print('c16 seed', seed, ':', k, 'multisets of sixteen elements on moduli prime to 3, no failure')
    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
# ---------------- eleven elements at powers of 5 (Lemma A11); twelve for the 8
def run11(seed, secs):
    rng = random.Random(seed); t0 = time.time(); k = 0; k70 = 0
    shapes = [(7, 1, 1, 1, 1), (5, 3, 1, 1, 1), (3, 3, 3, 1, 1), (5, 1, 1, 1, 1), (3, 3, 1, 1, 1), (3, 1, 1, 1, 1), (1, 1, 1, 1, 1)]
    while time.time() - t0 < secs:
        n = rng.choice([25, 125, 625]); m = 11
        if rng.random() < 0.5: B = random_tree_multiset(rng, m, n, heavy_bias=rng.choice([0.2, 0.5, 0.9]))
        else:
            order = list(range(m)); rng.shuffle(order); sizes = rng.choice(shapes)
            c5 = shape_res(rng, 5, m, sizes, order) if sum(sizes) == m and rng.random() < 0.5 else two_level(rng, 5, m, sizes, order)
            B = [(c + 25 * rng.randrange(n // 25) * (rng.random() < 0.3)) % n for c in c5]
        a = An(B, n); k += 1
        P5 = a.Z.copy(); nonempty = 0
        for d in a.bv:
            P5 |= a.bv[d]; nonempty += bool(a.bv[d].any())
        c = cnt(P5); h = a.heavy(5, 7)
        assert c <= 70 and (c == 70) == bool(h) and (h or c <= 60) and nonempty <= 1, ('A11', c, B, n)
        if h: assert (P5 == a.bv[5 ** h[0]]).all(); k70 += 1
        check_Nq(a, 'a11') if False else None
        for i, fulls in a.live.get(5, {}).items():
            if not any(len({r % 2 for r in s}) == 2 for s, R, _ in fulls):
                key = (tuple(sorted(s for s, R, _ in fulls)), m - sum(sum(s) for s, R, _ in fulls))
                assert cnt(a.bv[5 ** i]) <= C5[11][key]; note((11, key), cnt(a.bv[5 ** i]))
            else: assert not a.bv[5 ** i].any()
    print('a11 seed', seed, ':', k, 'multisets of eleven elements on Z_25, Z_125, Z_625, no failure;', k70, 'with the structure ((7,1,1,1,1); 0)')
    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
# ================= added after the three referees' reports =================
def lay_ns(rng, m, sizes):
    order = list(range(m)); rng.shuffle(order); k = sum(sizes)
    if k == m: c7 = shape_res(rng, 7, m, sizes, order); p7 = 7
    else: c7 = two_level(rng, 7, m, sizes, order); p7 = 49
    subs = []; pos = 0
    for s_ in sizes: subs.append(order[pos:pos + s_]); pos += s_
    return c7, p7, subs, order[k:]
def res5_ns(rng, m, sizes, subs, left, same):
    a, b, c, d, e = rng.sample(range(5), 5); c5 = [rng.randrange(5)] * m
    for t in subs:
        if len(t) == 2:
            if same: c5[t[0]] = c5[t[1]] = rng.randrange(5)
            else: c5[t[0]], c5[t[1]] = d, e
        elif len(t) == 3:
            for i, r in zip(t, (a, b, c)): c5[i] = r
        elif len(t) == 4:
            r = rng.choice([a, b, c])
            for i, x in zip(t, (d, e, r, r)): c5[i] = x
        elif len(t) == 5:
            for i, x in zip(t, (a, b, c, d, e) if same else (a, b, c, c, c)): c5[i] = x
    if left:
        r = rng.randrange(5)
        for i in left: c5[i] = r
    if rng.random() < 0.15: c5[rng.randrange(m)] = rng.randrange(5)
    return c5
NS17 = [(3, 3, 3, 2, 2, 2, 2), (3, 2, 2, 2, 2, 2, 2), (4, 3, 2, 2, 2, 2, 2), (5, 2, 2, 2, 2, 2, 2), (5, 2, 2, 2, 2, 2, 2), (2,) * 7, (4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2)]
def gen_g7(rng):
    """seventeen elements on Z_35 or Z_245: a group of 7 without a single element, residues of 5 as the hand counts need"""
    m = 17; sizes = rng.choice(NS17); c7, p7, subs, left = lay_ns(rng, m, sizes)
    c5 = res5_ns(rng, m, sizes, subs, left, same=(sizes[0] == 5 and rng.random() < 0.5))
    return [crt([c5[i], c7[i]], [5, p7]) for i in range(m)], 5 * p7
NS16 = [(2,) * 7, (4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (3, 2, 2, 2, 2, 2, 2)]
def gen_g7x16(rng):
    m = 16; sizes = rng.choice(NS16); c7, p7, subs, left = lay_ns(rng, m, sizes)
    c5 = res5_ns(rng, m, sizes, subs, left, same=(rng.random() < 0.3))
    if sizes[0] != 3 and rng.random() < 0.5: c5 = [rng.randrange(5) for _ in range(m)] if rng.random() < 0.5 else [0] * m
    return [crt([c5[i], c7[i]], [5, p7]) for i in range(m)], 5 * p7
def gen_e11(rng):
    """aimed at |Y_11| = 4: heavy at 7, (7,1^10) at 11, u_1, u_2 in T_11, the seven elements A'' with ((1^5); 2) at level 2 of 5"""
    m = 17; idx = list(range(m)); rng.shuffle(idx); u1, u2 = idx[0], idx[1]
    S11 = idx[7:]; b0 = S11[0]; App = [u1] + idx[2:7] + [b0]
    out2 = rng.sample(App, 2); five = [x for x in App if x not in out2]
    c0, c1 = rng.sample(range(5), 2); digs = rng.sample(range(5), 5); c25 = [0] * m
    for x, dg in zip(five, digs): c25[x] = c0 + 5 * dg
    r2 = c1 + 5 * rng.randrange(5)
    for x in out2: c25[x] = r2
    for x in S11: c25[x] = c25[b0]
    c25[u2] = c25[u1]
    if rng.random() < 0.2: c25[rng.randrange(m)] = rng.randrange(25)
    c11 = residues(rng, 11, m, S11)
    S7 = rng.sample([i for i in range(m) if i not in (u1, u2)], 6) if rng.random() < 0.7 else rng.sample(range(m), 6)
    c7 = residues(rng, 7, m, S7); c3 = [0] * m; c3[u1] = 1; c3[u2] = 2
    return [crt([c3[i], c25[i], c7[i], c11[i]], [3, 25, 7, 11]) for i in range(m)], 5775
def gen_famred(rng):
    """the family of Theorem 2 reduced modulo 255255/p, p = 17, 13, 11 or 7 (the largest counts by modulus)"""
    B, n = gen_family(rng); p = rng.choice([17, 13, 11, 7]); n2 = n // p
    return [b % n2 for b in B], n2
MODS2 = [15015, 19635, 23205, 36465, 2145, 2805, 3315, 45045, 58905, 69615, 109395, 6435, 8415, 9945]
def gen_tree2(rng):
    n = rng.choice(MODS2)
    return random_tree_multiset(rng, 17, n, heavy_bias=rng.choice([0.4, 0.7, 0.9])), n
def gen_near2(rng):
    """`near` reduced modulo 255255/p half of the time"""
    B, n = gen_near(rng)
    if rng.random() < 0.5: return B, n
    p = rng.choice([17, 13, 11, 7]); return [b % (n // p) for b in B], n // p
def run16r(gen, seed, secs, tag):
    rng = random.Random(seed); t0 = time.time(); k = 0
    while time.time() - t0 < secs:
        B, n = gen(rng); a = An(B, n); k += 1
        check_Nq(a, tag); note((16, "N' (outside sum 0)"), cnt(a.N & ~a.F0))
    print(tag, 'seed', seed, ':', k, 'multisets of sixteen elements on moduli prime to 3, no failure')
    for key in sorted(STAT, key=str): print('  largest met:', key, STAT[key])
if __name__ == '__main__':
    kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    import test17b
    G = {'family': gen_family, 'near': gen_near, 'tree': gen_tree, 'rows': gen_rows, 'g7': gen_g7, 'e11': gen_e11, 'famred': gen_famred,
         'tree2': gen_tree2, 'near2': gen_near2, 'y2': test17b.gen_y2, 'n7': test17b.gen_n7, 'deep2': test17b.gen_deep2}
    if kind in G: run17(G[kind], seed, secs, kind + ' (r)')
    elif kind == 'g7x16': run16r(gen_g7x16, seed, secs, 'g7x16 (r)')
    elif kind == 'c5':
        rng = random.Random(seed); t0 = time.time(); k = 0; hist = {}
        while time.time() - t0 < secs:
            B, n, expected = test17b.gen_c5(rng); r = check17(B, n, 'c5 (r)'); k += 1
            assert r['total'] == expected, ('Corollary 5', r['total'], expected, B, n)
            hist[expected] = hist.get(expected, 0) + 1
        print('c5 (r) seed', seed, ':', k, 'multisets of seventeen elements with (i) to (iv), (vii), (viii), no failure; counts and how often:', sorted(hist.items(), reverse=True))
        for key in sorted(CNT, key=str): print('  how often:', key, CNT[key])
