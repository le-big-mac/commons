"""R14a: test of the statements for the row (14,2,2) on built multisets of eighteen elements (exact counts, lib18.bad_at).
B on Z_n, n = 3^k * m; 3-split (14,2,2) at level j0 (1 or 2), classes C (fourteen), P, P'; A = C + P, A' = C + P'.
For every multiset, with  T = II outside F0 with three equal sums,  S1 = II outside F0 with unequal sums,  S = S1 outside N,
W = III outside F0 and outside N,  NP = N outside F0,  BAD = all bad outside F0,  nA = |N'(A)|, nA' = |N'(A')|,
X = |(II(C) u III(C)) outside F0(C)| (C in its own 3-tree), and for C of 3-split (10,2,2) (class of ten C10, pairs Q, Q'):
sC = |S'(C)|, wC = |III(C) outside F0(C)|, nQ = |N'(C10 + Q)|, nQ' = |N'(C10 + Q')|, n10 = |N'(C10)|, t10 = |(II u III)(C10) outside F0|,
exc = 2 min(nQ, nQ') + 4 n10:
ASSERTED (Theorem R and its steps):
 (1) T = 6006;  BAD <= 6006 + S + W + NP;  BAD <= 8984                              [Proposition 1, Theorem R]
 (2) S <= min(nA, nA')                                                               [Lemma I: injectivity]
 (3) W <= 4 X;  X <= 570 unless C has 3-split (10,2,2);  then X <= 420 + sC + wC, sC <= 2 min(nQ, nQ'), wC <= 4 (38 + n10),
     t10 <= 38                                                                       [Lemma W, Statement 10+]
 (4) NP <= 544;  for C of 3-split (10,2,2): S + 4 exc + NP <= 690;  otherwise S + NP <= 698        [Theorem R, the budget]
 (5) if B is one full group of a heavy structure at level 1 or 2 of 5 (classes c_t), by the places of P and P':
     both inside classes of at least four, different classes: S <= 16; the same class c_a: S <= S55(s, a) + 16;
     S > 96 only if both are inside classes;  (4,4,4,4,2): exc = 0 if C misses a class, S <= 16 otherwise        [Lemma H]
 second version (the first, rows1422.v1.py, had (1) to (5) only), for B heavy as in (5):
 (6) if A = B less P' (or A' = B less P) meets all five classes c_t and two of its classes have 3 or 5 elements together: nA <= 10   [Lemma V]
 (7) if C misses a class c_t, has at most nine elements in each class and five or more in at most one: exc = 0       [Lemma H (b2)]
 (8) if exc = 24: C has at least two elements in each class c_t                                                         [Lemma H (b1)]
 and in (5): if P and P' are not both inside classes of at least four: min(nA, nA') <= 96                              [Remark N16']
 third version (the second is rows1422.v2.py), the FINAL statements, with exc* = min(nQ, nQ'):
 (9) for C of 3-split (10,2,2): W <= 4 (572 + exc*)                                                                    [Lemma W]
 (10) for C of 3-split (10,2,2): S + 4 exc* + NP <= 680                                                                 [Theorem R (ii)]
 (11) for B one full group (4,4,4,4,2) at level 1 or 2 of 5 and C of 3-split (10,2,2): S + 4 exc* <= 136                [Lemma H1]
 (12) BAD <= 8974                                                                                                       [Theorem R]
 and NP <= 512 for the four other heavy structures                                                                     [T18's Lemma N18 (b)]
 fourth version (the third is rows1422.v3.py), added after the three referees' reports (function check4):
 (13) eta and eta' are injective on S itself (Lemma I), by counting the different restrictions                         [Lemma I]
 (14) for every epsilon of W and every d = 3^j e at which it is bad: c = epsilon|C is bad at no g | e ((*) of Lemma W);
      j >= j_1, and j > j_1 if C has two classes                                                                        [Lemma W]
 (15) |W| <= 4 X_W with X_W counted; for C of 3-split (10,2,2) the three cases one by one: (1) <= 420, (2) |Y| <= min(nQ, nQ')
      and theta injective on Y for Q and for Q', (3) <= 152 with at most 38 signings of the class of ten; X_W <= 572 + m_Q   [Lemma W]
 (16) for the other C: X_W <= the number of its 3-split and BAD <= 6006 + 136 + 4 X + 544 by its 3-split (8966, 8950, 8934, 8910, others 8806);
      for C of 3-split (10,2,2) with a class of ten not of 3-split (6,2,2): W <= 2256 + 4 m_Q and BAD <= 8942           [Remark T]
 (17) if B is not one full group (4,4,4,4,2) at level 1 or 2 of 5: BAD <= 8966, and S + 4 m_Q + NP <= 672 for C of 3-split (10,2,2);
      S <= 80 for (6,4,4,2,2) with both pairs in the class of six                                                       [Remark R'']
 fifth version (the fourth is rows1422.v4.py), added after the second looks:
 (18) for C of 3-split (10,2,2), with t the number of signings of the class of ten that occur in case (3): BAD <= 7686 + 16 t + 680;
      if no level of 3 lies above the split of the class of ten (3^(j_2+1) does not divide n) and that class has 3-split (6,2,2):
      t <= 30, W <= 2160 + 4 m_Q and BAD <= 8846; a multiset with 8974 has 81 | n, a class of ten of 3-split (6,2,2) and t = 38   [Remark T (a)]
usage: rows1422.py SEED SECONDS [extra file or -] [usual|deep|p11|v27|v2781]   (v27: moduli 27*m; v2781: 27*m or 81*m)"""
import sys, time, random, math
import numpy as np
from collections import Counter
import lib18
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
MODE = sys.argv[4] if len(sys.argv) > 4 else 'usual'     # usual | deep (split levels 2 and 3) | p11 (11 or 13 beside 3^k, 5, 7)
SG = {m: lib18.signs(m) for m in (10, 12, 14, 16, 18)}; SM = {m: SG[m].sum(axis=1, dtype=np.int64) for m in SG}
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def anal(A, n, keep=False):
    """masks over the signings of A with first sign +: N (bad at some e prime to 3), II, III in A's own 3-tree"""
    m = len(A); S = SG[m]; j0 = None; cl = None; j = 1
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
    m = len(A); S = SG[m]; Nv = np.zeros(len(S), dtype=bool)
    for d in lib18.divisors(n):
        if d % 3 and d > 1: Nv |= lib18.bad_at(A, d, S)
    return 2 * int((Nv & (SM[m] != 0)).sum())
def class_sums(A, an):
    j0 = an['j0']; return {c: an['S'][:, [k for k in range(len(A)) if A[k] % 3 ** j0 == c]].sum(axis=1, dtype=np.int64) for c in an['cl']}
HEAVY = {(4, 4, 4, 4, 2): 146, (6, 4, 4, 2, 2): 178, (6, 6, 2, 2, 2): 208, (8, 4, 2, 2, 2): 210, (10, 2, 2, 2, 2): 206}
def S55(sizes_other, m):
    """the count of Lemma H for P, P' in one class c_a: m = |c_a| - 4, sizes_other the four other sizes"""
    pr = 1
    for s in sizes_other: pr *= math.comb(s, (s + 2) // 2)
    return 2 * (math.comb(m, (m + 4) // 2) + math.comb(m, m // 2)) * pr
def check(B, n):
    an = anal(B, n, keep=True); j0 = an['j0']; cl = an['cl']
    if cl is None or tuple(sorted(cl.values(), reverse=True)) != (14, 2, 2): return None
    F0 = an['F0']; sums = class_sums(B, an); keys = sorted(cl, key=lambda c: -cl[c]); kc, kp, kq = keys
    eq = (sums[kc] == sums[kp]) & (sums[kp] == sums[kq])
    C = [b for b in B if b % 3 ** j0 == kc]; P = [b for b in B if b % 3 ** j0 == kp]; Q = [b for b in B if b % 3 ** j0 == kq]
    o = dict(j0=j0)
    o['T'] = 2 * int((an['II'] & ~F0 & eq).sum()); o['S1'] = 2 * int((an['II'] & ~F0 & ~eq).sum()); o['S'] = 2 * int((an['II'] & ~F0 & ~eq & ~an['N']).sum())
    o['W1'] = 2 * int((an['III'] & ~F0).sum()); o['W'] = 2 * int((an['III'] & ~F0 & ~an['N']).sum())
    o['NP'] = 2 * int((an['N'] & ~F0).sum()); o['BAD'] = 2 * int(((an['N'] | an['II'] | an['III']) & ~F0).sum())
    o['nA'] = nprime(C + P, n); o['nA2'] = nprime(C + Q, n)
    assert o['T'] == 6006 and o['BAD'] <= 6006 + o['S'] + o['W'] + o['NP'] and o['BAD'] <= 8984, ('(1)', B, n, o)
    assert o['S'] <= min(o['nA'], o['nA2']), ('(2) injectivity', B, n, o)
    assert o['BAD'] <= 8974, ('(12) Theorem R, final form', B, n, o)
    ac = anal(C, n); o['splitC'] = None if ac['cl'] is None else tuple(sorted(ac['cl'].values(), reverse=True))
    if ac['cl'] is None: o['X'] = 0
    else: o['X'] = 2 * int(((ac['II'] | ac['III']) & ~ac['F0']).sum())
    assert o['W'] <= 4 * o['X'], ('(3) W', B, n, o)
    assert o['NP'] <= 544, ('(4) N18', B, n, o)
    o['exc'] = 0
    if o['splitC'] == (10, 2, 2):
        j1 = ac['j0']; ck = sorted(ac['cl'], key=lambda c: -ac['cl'][c]); C10 = [b for b in C if b % 3 ** j1 == ck[0]]
        Q1 = [b for b in C if b % 3 ** j1 == ck[1]]; Q2 = [b for b in C if b % 3 ** j1 == ck[2]]
        cs = class_sums(C, ac); eqc = (cs[ck[0]] == cs[ck[1]]) & (cs[ck[1]] == cs[ck[2]])
        o['TC'] = 2 * int((ac['II'] & ~ac['F0'] & eqc).sum()); o['sC'] = 2 * int((ac['II'] & ~ac['F0'] & ~eqc).sum()); o['wC'] = 2 * int((ac['III'] & ~ac['F0']).sum())
        o['nQ'] = nprime(C10 + Q1, n); o['nQ2'] = nprime(C10 + Q2, n); o['n10'] = nprime(C10, n)
        a10 = anal(C10, n); o['t10'] = 0 if a10['cl'] is None else 2 * int(((a10['II'] | a10['III']) & ~a10['F0']).sum())
        assert o['TC'] == 420 and o['X'] <= 420 + o['sC'] + o['wC'] and o['sC'] <= 2 * min(o['nQ'], o['nQ2']) and o['wC'] <= 4 * (38 + o['n10']) and o['t10'] <= 38, ('(3) C', B, n, o)
        o['exc'] = 2 * min(o['nQ'], o['nQ2']) + 4 * o['n10']
        assert o['S'] + 4 * o['exc'] + o['NP'] <= 690, ('(4) budget', B, n, o)
        # third version: Lemma W in its final form and the budget of Theorem R in its final form
        o['excs'] = min(o['nQ'], o['nQ2'])
        assert o['W'] <= 4 * (572 + o['excs']), ('(9) Lemma W, final form', B, n, o)
        assert o['S'] + 4 * o['excs'] + o['NP'] <= 680, ('(10) budget, final form', B, n, o)
        NV['(9) W <= 4 (572 + exc*): multisets with C of 3-split (10,2,2)'] += 1
        if o['W'] == 4 * (572 + o['excs']): NV['(9) met with equality'] += 1; NV['(9) largest exc* at equality'] = max(NV['(9) largest exc* at equality'], o['excs'])
        NV['(10) largest S + 4 exc* + NP met'] = max(NV['(10) largest S + 4 exc* + NP met'], o['S'] + 4 * o['excs'] + o['NP'])
    else:
        assert o['X'] <= 570 and o['S'] + o['NP'] <= 698, ('(3)/(4) other splits of C', B, n, o)
    check4(B, n, an, ac, o, kc, kp, kq, eq)
    o['heavy'] = None
    for i in (1, 2):
        if n % 5 ** i == 0 and len(set(b % 5 ** (i - 1) for b in B)) == 1:
            c5 = Counter(b % 5 ** i for b in B); g = tuple(sorted(c5.values(), reverse=True))
            if g in HEAVY:
                o['heavy'] = g; pa = sorted(set(b % 5 ** i for b in P)); pb = sorted(set(b % 5 ** i for b in Q))
                inside = len(pa) == 1 and len(pb) == 1 and c5[pa[0]] >= 4 and c5[pb[0]] >= 4
                o['place'] = ('in' if inside else 'other', tuple(c5[x] for x in pa), tuple(c5[x] for x in pb), pa == pb)
                assert o['S'] + 4 * o['exc'] <= HEAVY[g], ('(5) heavy budget', B, n, o)
                if not inside: assert o['S'] <= 96, ('(5) S > 96 outside', B, n, o)
                elif pa != pb: assert o['S'] <= 16, ('(5) different classes', B, n, o)
                else:
                    others = [c5[x] for x in c5 if x != pa[0]]; bound = S55(others, c5[pa[0]] - 4) + 16
                    o['S55'] = bound; assert o['S'] <= bound, ('(5) same class', B, n, o)
                if g == (4, 4, 4, 4, 2) and o['splitC'] == (10, 2, 2):
                    NV['(11) Lemma H1: S + 4 exc* <= 136 under (4,4,4,4,2)'] += 1; NV['(11) largest met'] = max(NV['(11) largest met'], o['S'] + 4 * o['excs'])
                    assert o['S'] + 4 * o['excs'] <= 136, ('(11) Lemma H1', B, n, o)
                if g != (4, 4, 4, 4, 2): assert o['NP'] <= 512, ('N18 (b)', B, n, o)
                if g == (4, 4, 4, 4, 2):
                    cm = len(set(b % 5 ** i for b in C))
                    if cm < 5: assert o['exc'] == 0, ('(5) H1 exc', B, n, o)
                    else: assert o['S'] <= 16, ('(5) H1 S', B, n, o)
                # added for the second version of this program: (6) Lemma V in place, (7) Lemma H (b2), (8) Lemma H (b1)
                cC = Counter(b % 5 ** i for b in C); szC = sorted(cC.values(), reverse=True)
                if len(cC) < 5 and szC[0] <= 9 and sum(1 for x in szC if x >= 5) <= 1:
                    NV['(7) C misses a class, at most one class of five or more: exc = 0'] += 1; assert o['exc'] == 0, ('(7) b2', B, n, o)
                if o['exc'] == 24:
                    NV['(8) exc = 24: C has at least two elements in each class'] += 1; assert len(cC) == 5 and min(cC.values()) >= 2, ('(8) b1', B, n, o)
                for nm, rem in (('nA', Q), ('nA2', P)):
                    AA = list(B)
                    for x in rem: AA.remove(x)
                    ca = Counter(b % 5 ** i for b in AA); v = sorted(ca.values())
                    if len(ca) == 5 and any(v[x] + v[y] in (3, 5) for x in range(5) for y in range(x + 1, 5)):
                        NV['(6) Lemma V for A or A\': at most 10'] += 1; NV['(6) largest met'] = max(NV['(6) largest met'], o[nm]); assert o[nm] <= 8, ('(6) Lemma V', B, n, o)
                    if len(ca) == 5 and v == [2, 2, 2, 5, 5]:
                        NV['(6) Lemma V\' for A or A\' = (5,5,2,2,2): at most 28'] += 1; NV['(6\') largest met'] = max(NV['(6\') largest met'], o[nm]); assert o[nm] <= 28, ('(6) Lemma V prime', B, n, o)
                    if len(ca) == 4:
                        NV['(a2\'\') A or A\' misses a class: at most 102'] += 1; NV['(a2\'\') largest met'] = max(NV['(a2\'\') largest met'], o[nm]); assert o[nm] <= 102, ('(a2) class of two', B, n, o)
                if not inside: NV['(5) not both inside: min(nA, nA\') <= 96; largest met'] = max(NV['(5) not both inside: min(nA, nA\') <= 96; largest met'], min(o['nA'], o['nA2'])); assert min(o['nA'], o['nA2']) <= 96, ('(5) a2', B, n, o)
    r2check(B, n, o)
    if o['heavy'] != (4, 4, 4, 4, 2):
        NV['NP <= 512 outside (4,4,4,4,2): largest met'] = max(NV['NP <= 512 outside (4,4,4,4,2): largest met'], o['NP']); assert o['NP'] <= 512, ('N18: 512 outside (4,4,4,4,2)', B, n, o)
    return o
NV = Counter()

XT14 = {(14,): 0, (13, 1): 0, (12, 2): 308, (12, 1, 1): 330, (11, 3): 468, (11, 2, 1): 0, (10, 4): 240, (10, 3, 1): 276, (9, 5): 570, (9, 4, 1): 254, (9, 3, 2): 428,
        (8, 6): 316, (8, 5, 1): 260, (8, 4, 2): 556, (8, 3, 3): 448, (7, 7): 462, (7, 6, 1): 280, (7, 5, 2): 360, (7, 4, 3): 528, (6, 6, 2): 562, (6, 5, 3): 492, (6, 4, 4): 566, (5, 5, 4): 530}
def uniq(rows):
    return 0 if len(rows) == 0 else np.unique(rows, axis=0).shape[0]
def check4(B, n, an, ac, o, kc, kp, kq, eq):
    """fourth version: (13) the injectivity of eta and eta' on S itself; (14) (*) of Lemma W for every epsilon of W, every d at which it is
    bad and every g | e; no epsilon of W bad at d with v_3(d) < j_1, nor = j_1 for a C of two classes; (15) the three cases of Lemma W one by one;
    (16) case (i) by the 3-split of C (the second referee's section 5) and the class of ten; (17) Remark R'' (672 and 8966 outside (4,4,4,4,2))"""
    j0 = an['j0']; F0 = an['F0']; A18 = an['S']
    iC = [k for k in range(18) if B[k] % 3 ** j0 == kc]; iP = [k for k in range(18) if B[k] % 3 ** j0 == kp]; iQ = [k for k in range(18) if B[k] % 3 ** j0 == kq]
    Sm = an['II'] & ~F0 & ~eq & ~an['N']
    if Sm.any():
        rows = A18[Sm]; full = np.vstack([rows, -rows])
        NV['(13) injectivity itself: multisets with S not empty'] += 1
        assert uniq(full[:, iC + iP]) == len(full) and uniq(full[:, iC + iQ]) == len(full), ('(13) injectivity itself', B, n, o)
    S1m = an['II'] & ~F0 & ~eq
    if S1m.any():
        rows = A18[S1m]; full = np.vstack([rows, -rows])
        if uniq(full[:, iC + iP]) < len(full): NV['(13) eta is NOT injective on S\' (T18\'s S\'): multisets'] += 1
    Wm = an['III'] & ~F0 & ~an['N']
    Cl = [B[k] for k in iC]; j1 = ac['j0']; sp = o['splitC']
    c1 = []; c2 = []; c3 = []; call = []
    if Wm.any():
        NV['(14) (*): multisets with W not empty'] += 1
        assert j1 is not None, ('(14) W not empty and C without a split', B, n, o)
        if sp == (10, 2, 2):
            ck = sorted(ac['cl'], key=lambda c: -ac['cl'][c]); pos = {k: t for t, k in enumerate(iC)}
            i10 = [pos[k] for k in iC if B[k] % 3 ** j1 == ck[0]]; iq1 = [pos[k] for k in iC if B[k] % 3 ** j1 == ck[1]]; iq2 = [pos[k] for k in iC if B[k] % 3 ** j1 == ck[2]]
        for d, bd in an['per'].items():
            v = v3(d)
            if v <= j0: continue
            m = Wm & bd
            if not m.any(): continue
            assert v >= j1 and (v > j1 or len(sp) == 3), ('(14) too low', B, n, o, d)
            e = d // 3 ** v; cr = A18[m][:, iC].astype(np.int64); call.append(cr)
            for g in lib18.divisors(e):
                if g == 1: assert (cr.sum(axis=1) != 0).all(), ('(14) (*) at 1', B, n, o, d)
                else:
                    V = lib18.elem_vecs(Cl, g); assert np.any(cr @ V != 0, axis=1).all(), ('(14) (*)', B, n, o, d, g)
            NV['(14) (*): pairs (multiset, d) checked'] += 1
            if sp == (10, 2, 2):
                if v == j1:
                    s10 = cr[:, i10].sum(axis=1); s1 = cr[:, iq1].sum(axis=1); s2 = cr[:, iq2].sum(axis=1); e3 = (s10 == s1) & (s1 == s2)
                    c1.append(cr[e3]); c2.append(cr[~e3])
                else: c3.append(cr)
        allc = np.vstack(call); allc = np.vstack([allc, -allc]); xw = uniq(allc); o['XW'] = xw
        assert o['W'] <= 4 * xw, ('(15) W <= 4 X_W', B, n, o)
        if sp == (10, 2, 2):
            def full(lst):
                if not lst: return np.zeros((0, 14), dtype=np.int64)
                a = np.vstack(lst); return np.unique(np.vstack([a, -a]), axis=0)
            f1 = full(c1); f2 = full(c2); f3 = full(c3); o['case1'] = len(f1); o['caseY'] = len(f2); o['case3'] = len(f3)
            NV['(15) the three cases: multisets'] += 1
            assert len(f1) <= 420 and len(f3) <= 152, ('(15) cases 1, 3', B, n, o)
            assert len(f2) <= min(o['nQ'], o['nQ2']), ('(15) case 2', B, n, o)
            if len(f2):
                assert uniq(f2[:, i10 + iq1]) == len(f2) and uniq(f2[:, i10 + iq2]) == len(f2), ('(15) theta injective on Y', B, n, o)
                NV['(15) case (2): multisets with Y not empty'] += 1; NV['(15) largest |Y| met'] = max(NV['(15) largest |Y| met'], len(f2))
                if len(f2) == min(o['nQ'], o['nQ2']): NV['(15) case (2) met: |Y| = m_Q > 0'] += 1
            o['t3'] = uniq(f3[:, i10]) if len(f3) else 0
            assert o['t3'] <= 38, ('(15) case 3, the class of ten', B, n, o)
            NV['(15) largest case (1) met'] = max(NV['(15) largest case (1) met'], len(f1)); NV['(15) largest case (3) met'] = max(NV['(15) largest case (3) met'], len(f3))
            assert xw <= 572 + o['excs'], ('(15) X_W', B, n, o)
        else:
            assert xw <= XT14[sp], ('(16) X_W by the 3-split of C', B, n, o); NV['(16) X_W <= the number of its 3-split: multisets'] += 1
    # (16) case (i) by the 3-split of C, and the class of ten
    if sp != (10, 2, 2):
        xb = XT14.get(sp, 0) if sp is not None else 0
        assert o['BAD'] <= 6006 + 136 + 4 * xb + 544, ('(16) case (i) by split', B, n, o)
        key = sp if sp in ((9, 5), (6, 4, 4), (6, 6, 2), (8, 4, 2)) else 'other'
        NV['(16) largest BAD met, C of 3-split %s' % (key,)] = max(NV['(16) largest BAD met, C of 3-split %s' % (key,)], o['BAD'])
        assert key != 'other' or o['BAD'] <= 8806, ('(16) other splits', B, n, o)
    else:
        ck = sorted(ac['cl'], key=lambda c: -ac['cl'][c]); C10 = [b for b in Cl if b % 3 ** j1 == ck[0]]; j2 = None; jj = j1 + 1
        while n % 3 ** jj == 0:
            cc = Counter(b % 3 ** jj for b in C10)
            if len(cc) > 1: j2 = jj; break
            jj += 1
        s10 = None if j2 is None else tuple(sorted(cc.values(), reverse=True)); o['split10'] = s10
        # fifth version, (18): the count by t, the number of signings of the class of ten in case (3); and no level of 3 above the split of C10
        t3 = o.get('t3', 0)
        assert o['BAD'] <= 7686 + 16 * t3 + 680, ('(18) 7686 + 16 t + 680', B, n, o); NV['(18) BAD <= 7686 + 16 t + 680: multisets'] += 1
        low = j2 is None or n % 3 ** (j2 + 1) != 0
        if low:
            NV['(18) no level of 3 above the split of C10: multisets'] += 1
            if s10 == (6, 2, 2):
                assert t3 <= 30 and o['W'] <= 2160 + 4 * o['excs'] and o['BAD'] <= 8846, ('(18) 8846', B, n, o)
                NV['(18) ... with C10 of 3-split (6,2,2): multisets'] += 1; NV['(18) ... largest t met (at most 30)'] = max(NV['(18) ... largest t met (at most 30)'], t3)
                NV['(18) ... largest BAD met (at most 8846)'] = max(NV['(18) ... largest BAD met (at most 8846)'], o['BAD'])
            else: NV['(18) ... with another C10: largest BAD met (at most 8942)'] = max(NV['(18) ... with another C10: largest BAD met (at most 8942)'], o['BAD'])
            assert o['BAD'] < 8974, ('(18) 8974 without a level above', B, n, o)
        elif s10 == (6, 2, 2): NV['(18) a level of 3 above the split of C10 (6,2,2): largest BAD met'] = max(NV['(18) a level of 3 above the split of C10 (6,2,2): largest BAD met'], o['BAD']); NV['(18) a level above: largest t met'] = max(NV['(18) a level above: largest t met'], t3)
        if o['BAD'] == 8974: assert n % 81 == 0 and s10 == (6, 2, 2) and t3 == 38, ('(18) 8974 needs 81', B, n, o)
        if s10 != (6, 2, 2):
            NV['(16) C10 not of 3-split (6,2,2): multisets'] += 1; NV['(16) largest BAD met, C10 not (6,2,2)'] = max(NV['(16) largest BAD met, C10 not (6,2,2)'], o['BAD'])
            assert o['W'] <= 2256 + 4 * o['excs'] and o['BAD'] <= 8942, ('(16) the class of ten', B, n, o)
    o['lev'] = j0; NV['split level %d: multisets' % j0] += 1
def r2check(B, n, o):
    """(17) Remark R'': called when the heavy structure is known"""
    if o['heavy'] != (4, 4, 4, 4, 2):
        assert o['BAD'] <= 8966, ('(17) 8966 outside (4,4,4,4,2)', B, n, o); NV['(17) largest BAD met outside (4,4,4,4,2)'] = max(NV['(17) largest BAD met outside (4,4,4,4,2)'], o['BAD'])
        if o['splitC'] == (10, 2, 2):
            t = o['S'] + 4 * o['excs'] + o['NP']; assert t <= 672, ('(17) 672', B, n, o); NV['(17) largest S + 4 m_Q + NP met outside (4,4,4,4,2)'] = max(NV['(17) largest S + 4 m_Q + NP met outside (4,4,4,4,2)'], t)
    if o['heavy'] == (6, 4, 4, 2, 2) and o['splitC'] == (10, 2, 2) and o.get('place', ('',))[0] == 'in' and o['place'][3] and o['place'][1] == (6,):
        NV['(17) (6,4,4,2,2), both pairs in the class of six: multisets'] += 1; NV['(17) largest S met there (at most 80)'] = max(NV['(17) largest S met there (at most 80)'], o['S'])
        assert o['S'] <= 80, ('(17) 80', B, n, o)
# ---------- builders
def tree3(size, depth, maxdepth, pairs):
    """residues (digits from position depth on) of a class of `size` elements: a random 3-tree, mostly (10,2,2), (6,2,2), (2,2,2)"""
    if size <= 1 or depth >= maxdepth: return [0] * size
    if pairs and size == 2: return [0, 0]
    r = rng.random()
    if r < 0.12: return [x * 3 for x in tree3(size, depth + 1, maxdepth, pairs)] if depth + 1 < maxdepth else [0] * size
    if size >= 6 and size % 2 == 0 and r < 0.75: parts = [size - 4, 2, 2]
    else:
        opts = [p for p in ([(a, b, size - a - b) for a in range(size + 1) for b in range(size - a + 1)]) if (not pairs or all(x % 2 == 0 for x in p)) and max(p) < size]
        parts = list(rng.choice(opts)) if opts else [size]
    digs = [0, 1, 2]; rng.shuffle(digs); out = []
    for p, dg in zip(parts, digs):
        out += [dg + 3 * x for x in tree3(p, depth + 1, maxdepth, pairs)]
    return out
STRUCT5 = list(HEAVY) + [(4, 4, 4, 2, 2, 2), (6, 4, 2, 2, 2, 2), (4, 4, 2, 2, 2, 4), (8, 2, 2, 2, 2, 2), (9, 1, 1, 1, 1, 5), (7, 3, 1, 1, 1, 5), (5, 5, 2, 2, 2, 2), (6, 6, 6), (18,), (14, 4), (4, 4, 4, 4, 1, 1), (5, 4, 4, 3, 2), (6, 5, 3, 2, 2), (7, 5, 2, 2, 2)]
STRUCT7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (18,), (4, 2, 2, 2, 2, 2, 2, 2), (9, 4, 1, 1, 1, 1, 1), (12, 1, 1, 1, 1, 1, 1), (2, 2, 2, 2, 2, 2, 2, 4), (10, 3, 1, 1, 1, 1, 1), (14, 4), (16, 2), (8, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2, 2)]
def place(sizes, p, units, forced=None):
    """residues modulo p for the units (lists of element indices that stay together), classes of the given sizes where possible"""
    res = {}; cap = list(sizes[:p]) + [0] * (p - len(sizes[:p])); extra = sum(sizes[p:])
    order = units[:]; rng.shuffle(order)
    if forced:
        for u, c in forced:
            for b in u: res[b] = c
            cap[c] -= len(u); order.remove(u)
    for u in order:
        cands = [c for c in range(p) if cap[c] >= len(u)]
        if not cands:
            if len(u) == 2 and rng.random() < 0.9:
                c1 = [c for c in range(p) if cap[c] >= 1]
                if len(c1) >= 2:
                    a, b_ = rng.sample(c1, 2); res[u[0]] = a; res[u[1]] = b_; cap[a] -= 1; cap[b_] -= 1; continue
            c = rng.randrange(p)
        else: c = rng.choice(cands)
        for b in u: res[b] = c
        cap[c] -= len(u)
    return res
def build():
    pairs = rng.random() < 0.6
    k3 = rng.choice([2, 3, 4, 4, 5]); j0 = 1 if rng.random() < 0.8 or k3 < 3 else 2
    if MODE == 'deep': k3 = rng.choice([4, 5, 5, 6]); j0 = rng.choice([2, 3, 3])
    if MODE == 'p11': k3 = rng.choice([3, 4, 4]); j0 = 1
    if MODE == 'v27': k3 = 3; j0 = 1
    if MODE == 'v2781': k3 = rng.choice([3, 3, 4]); j0 = 1
    n3 = 3 ** k3
    # indices 0..13 = C, 14, 15 = P, 16, 17 = P'
    base = 3 ** (j0 - 1)
    tc = tree3(14, j0, k3, pairs)
    r3 = [base * 3 * x % n3 for x in tc]
    for t in (1, 2):
        if pairs or rng.random() < 0.6: lo = rng.randrange(n3); r3 += [(base * t + base * 3 * lo) % n3] * 2
        else: r3 += [(base * t + base * 3 * rng.randrange(n3)) % n3 for _ in range(2)]
    # units for the other primes
    if pairs:
        srt = sorted(range(14), key=lambda b: r3[b]); units = [srt[i:i + 2] for i in range(0, 14, 2)]
        if any(r3[u[0]] != r3[u[1]] for u in units): units = [[b] for b in range(14)]
        units += [[14, 15], [16, 17]]
    else:
        units = [[b] for b in range(18)]
        if rng.random() < 0.5: units = [[b] for b in range(14)] + [[14, 15], [16, 17]]
    mods = [n3]; res = [r3]
    # 5
    r = rng.random(); lev5 = 1 if rng.random() < 0.75 else 2; q5 = 5 ** lev5
    if r < 0.93:
        s = rng.choice(STRUCT5[:5]) if rng.random() < 0.7 else rng.choice(STRUCT5)
        forced = None; how = rng.random(); UP = [u for u in units if 14 in u or 15 in u]; UQ = [u for u in units if 16 in u or 17 in u]
        if len(UP) == 1 and len(UQ) == 1 and len(s) <= 5:
            big = [c for c in range(len(s)) if s[c] >= 4]; two = [c for c in range(len(s)) if s[c] == 2]
            if how < 0.3: c = rng.choice(big); forced = [(UP[0], c), (UQ[0], c)]
            elif how < 0.55 and len(big) >= 2: a, b_ = rng.sample(big, 2); forced = [(UP[0], a), (UQ[0], b_)]
            elif how < 0.65 and two: forced = [(UP[0], rng.choice(two)), (UQ[0], rng.choice(big))]
        d = place(list(s), 5, units, forced)
        if forced is None and rng.random() < 0.5 and 2 <= len(s) <= 5:      # split P and P' over the same two classes, or over others
            cc = rng.sample(range(len(s)), 2)
            if rng.random() < 0.7: d[14], d[15], d[16], d[17] = cc[0], cc[1], cc[0], cc[1]
            else: d[14], d[15] = cc[0], cc[1]
            # repair the sizes: move elements of C so that the class sizes are s again where possible
            cnt = Counter(d.values()); want = {c: s[c] for c in range(len(s))}
            for _ in range(8):
                over = [c for c in want if cnt[c] > want[c]]; under = [c for c in want if cnt[c] < want[c]]
                if not over or not under: break
                mv = [b for b in range(14) if d[b] == over[0]]
                if not mv: break
                b = rng.choice(mv); d[b] = under[0]; cnt = Counter(d.values())
        r5 = [d[b] for b in range(18)]
        if lev5 == 2:
            if rng.random() < 0.5: r5 = [5 * x + 1 for x in r5]                                   # the structure at level 2
            else:                                                                                # the structure at level 1, random second digits by class
                dig = {}
                for c in set(r5):
                    mem = [b for b in range(18) if r5[b] == c]; h = rng.random()
                    for t, b in enumerate(mem): dig[b] = 0 if h < 0.4 else (t % 5 if h < 0.7 else (t // 2) % 5)
                r5 = [r5[b] + 5 * dig[b] for b in range(18)]
        mods.append(q5); res.append(r5)
    # 7
    r = rng.random()
    if r < 0.8:
        s = rng.choice(STRUCT7[:2]) if rng.random() < 0.6 else rng.choice(STRUCT7)
        d = place(list(s), 7, units); mods.append(7); res.append([d[b] for b in range(18)])
    if MODE == 'p11':
        q = rng.choice([11, 13]); h = rng.random(); idx = list(range(16)) if rng.random() < 0.7 else rng.sample(range(18), 16); rq = [rng.randrange(q) for _ in range(18)]
        if rng.random() < 0.5 and all(len(u) == 2 for u in units): idx = [b for u in rng.sample(units, 8) for b in u]
        if h < 0.6:                       # the structure of the proofs on sixteen of the elements: (6,1^10) of 11 or (4,1^12) of 13
            big = 6 if q == 11 else 4
            for t, b in enumerate(idx): rq[b] = 0 if t < big else t - big + 1
            if q == 11 and rng.random() < 0.7 and 7 in mods:
                r7 = res[mods.index(7)]
                for t, b in enumerate(idx): r7[b] = t + 1 if t < 6 else 0
            if q == 13 and 5 in mods:
                r5 = res[mods.index(5)]
                for t, b in enumerate(idx): r5[b] = t + 1 if t < 4 else 0
        elif h < 0.85: rq = [rng.randrange(3) for _ in range(18)]
        mods.append(q); res.append(rq)
    elif rng.random() < 0.06 and len(mods) < 3:
        q = rng.choice([11, 13]); mods.append(q); res.append([rng.randrange(3) if rng.random() < 0.7 else rng.randrange(q) for _ in range(18)])
    for i in range(1, len(mods)):
        if rng.random() < 0.12: res[i][rng.randrange(18)] = rng.randrange(mods[i])
    n = 1
    for q in mods: n *= q
    B = []
    for b in range(18):
        x = 0
        for rr, q in zip(res, mods):
            m = n // q; x += rr[b] * m * pow(m, -1, q)
        B.append(x % n)
    return n, B
if __name__ == '__main__':
    t0 = time.time(); cnt = 0; best = Counter(); bestB = {}; mx = Counter(); tight = []; mods = Counter(); hv = {}
    named = []
    if len(sys.argv) > 3 and sys.argv[3] != '-':
        for line in open(sys.argv[3]):
            line = line.strip()
            if line and line[0] != '#': n, bs = line.split(':'); named.append((int(n), [int(x) for x in bs.split(',')]))
    def note(n, B, o):
        global cnt
        cnt += 1; mods[n] += 1
        key = (o['splitC'], o['heavy'])
        if o['BAD'] > best[key]: best[key] = o['BAD']; bestB[key] = (n, sorted(B), {k: v for k, v in o.items()})
        for k in ('S', 'W', 'NP', 'X', 'exc', 'BAD', 'nA', 'S1'): mx[k] = max(mx[k], o[k])
        if o['splitC'] == (10, 2, 2): mx['budget'] = max(mx['budget'], o['S'] + 4 * o['exc'] + o['NP']); mx['S+W+NP'] = max(mx['S+W+NP'], o['S'] + o['W'] + o['NP'])
        if o['heavy']:
            h = hv.setdefault(o['heavy'], Counter()); h['n'] += 1; h['S+4exc'] = max(h['S+4exc'], o['S'] + 4 * o['exc']); h['S'] = max(h['S'], o['S']); h['exc'] = max(h['exc'], o['exc']); h['BAD'] = max(h['BAD'], o['BAD'])
            h['place ' + str(o['place'][0]) + (' same' if o['place'][3] else ' diff')] += 1
    for n, B in named:
        o = check(B, n)
        if o is not None: note(n, B, o); print('named', n, B, o, flush=True)
    while time.time() - t0 < secs:
        n, B = build(); o = check(B, n)
        if o is None: continue
        note(n, B, o)
    print('seed %d: %d multisets with the 3-split (14,2,2) (%d named), %.0f seconds; all assertions passed' % (seed, cnt, len(named), time.time() - t0))
    print('mode %s; largest values met: %s' % (MODE, dict(mx)))
    print('assertions (5) to (17), numbers of multisets to which each applied and largest values met: %s' % dict(sorted(NV.items())))
    for g in sorted(hv): print('heavy %s (allowed S + 4 exc: %d): %s' % (g, HEAVY[g], dict(hv[g])))
    for key in sorted(best, key=lambda k: -best[k])[:12]: print('best for (3-split of C, heavy structure) = %s: BAD %d: %s' % (key, best[key], bestB[key]))
    print('moduli: %s' % sorted(mods.items()))
