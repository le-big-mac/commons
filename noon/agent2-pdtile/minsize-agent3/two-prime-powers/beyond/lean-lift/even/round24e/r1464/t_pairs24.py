r"""R1464, test of Lemma P (the pair lemma) on the two classes alone: for a multiset X of fourteen and a multiset Y of
six elements on Z_n (n = 3^K * m), the set PP of the lemma: the pairs (eta, kappa) of signings of X and Y with
s(eta) + s(kappa) != 0 for which there is a common divisor d = 3^v e (v >= 1, 3 not | e) with both bad at d and with
NO divisor e' of e at which both are bad.  (Every signing of III° gives such a pair; the classes are taken with
j_0 = 0.)  The form of the test and the generators are those of R1264's t_pairs22.py (round22/r1264/, itself R1064's
t_pairs.py), one size up; the counting is by rl24.py.
ASSERTED for every (X, Y):
  Y: |O(Y)| <= 2 at ONE level; |Z_>=(Y)| at most Lemma K6's number of its 3-split, and <= 8 if O(Y) is not empty;
     the consequence of Fact Q6 (a signing of sum 0 bad at e prime to 3 is bad at every divisor of e).
  X: |O(X)| at most T14's last column; |II(X) minus F_0| and |III(X) minus F_0| at most T14's two columns; |N'(X)| <= 34;
     |N(X)| <= 3432 + |N'(X)|; Fact II14 (|II(X)| <= 3432 + |N'(X)|, and <= 2342 for three classes);
     W18's Lemma 1 and Lemma 3 as used: no witness below j_X; Z_II empty for two classes; |Z(X)| <= 580, <= 570 if X is
     not (10,2,2); |Z_II(X)| <= 428 for (10,2,2).
  the pairs: |PP| at most the FRAME with the actual numbers, and the frame at most the number of the case:
     (C1)  20 |Z(X)|                                      if O(Y) is empty                     (<= 11600)
     (C2a) |O(Y)| alpha_X(v_Y) + |Z_>=(Y)| |O(X)|          if O(Y) is not empty, v_Y <= j_X     (<= 11844)
     (C2b) w |Z_II(X)| + 20 |III(X) - F_0, bad at a level in (j_X, j_Y)| + |Z_>=(Y)| |the rest of III(X) - F_0|
           + |O(Y)| alpha_X(v_Y),  w = 20 if j_X < j_Y, else |Z_>=(Y)|;   at most the number of the 3-split of X, and for
           (10,2,2), (8,4,2), (6,6,2), (6,4,4), (9,5) the part of III at most the number of the sub-case of the proof;
  and |PP| <= 12016.
THIRD FORM (this file; the first and second forms are t_pairs24.first-form.py and t_pairs24.second-form.py, which made the
runs quick-*, climb-71, target-11, tree-21 (first form) and odd-51 (second form: the sub-case v_5 = v_Y of (9,5))):
in (C2b) the set L of the frame is the set of the signings of III(X) - F_0 that have a WITNESS of a level in (j_X, j_Y)
(Lemma F as stated); it is asserted to lie in the set "bad at a level in (j_X, j_Y)" of the earlier forms; for (10,2,2)
the part of III is held against 4 T_10 with the numbers of the proof (828 if v_Y <= j_10; 840 at most otherwise), W18's
Lemma 2 (b) is asserted (the part on X_10 of a signing of Z_III(X) has a witness of the same level in X_10), and
|PP| <= 11920.  A generator 'deep' is added (X of 3-split (10,2,2), X_10 five pairs in five classes modulo 5).
FOURTH FORM (this file; the third form is t_pairs24.third-form.py): in (C2b) the frame is Lemma F's as stated: the
signings of III(X) - F_0 that enter type B are those of the set M = Z_III(X) u {signings of N'(X) bad at level v_Y};
the part of III with M is asserted to be at most the part with all of III(X) - F_0 (the third form's); for (10,2,2) with
v_Y > j_10 the numbers of T_10 are 20 o* + 2 m (824 for (6,2,2)); the case (10,2,2) is 11872, and |PP| <= 11896.
The first line of the output of this form says "fourth form".
FIFTH FORM (this file, made after the two referees' reports; the fourth form is t_pairs24.fourth-form.py): everything
of the fourth form, and what referee r1464a drew (its O1 to O6), each asserted on the pairs themselves: with 'rest' the
number of the pairs of PP that have no divisor of the definition at the level j_X (in (C2b)): |PP| - rest <= w |Z_II(X)|,
rest <= the part of III of the frame;  O1, X of 3-split (10,2,2): R1064's Lemma A and Lemma A+ for the pair (X_10, Y)
(its larger set <= 828; |PP(X_10, Y)| <= 824, and <= 816 if v_Y <= j_10), rest <= 4 |PP(X_10, Y)|, |PP| <= 11856;
O2, (6,6,2): rest <= 2 * 1248 (T18's Lemma 666), |PP| <= 11496;  O3, (8,4,2): the pairs of T16's Remark P86' for
(X_8, Y) number at most 208, rest <= 12 times them, |PP| <= 11696, and the frame's part of III at most 12 * 204 if
v_Y < j_8 and 12 * 160 if v_Y >= j_8 when all levels of O(X_8) are at least j_Y (T16's Lemma S8);  O4, (6,4,4): the
pairs of T16's Statement 66+ for (X_6, Y) number at most 56 (40 if O(X_6) is empty), rest <= 36 times them;  O5: |PP| >
11856 only if X is (6,4,4), II(X) - F_0 has more than 492 signings and N'(X_6 u D), N'(X_6 u D') are not empty;
O6: Fact II14 row by row (|II(X)| <= 2178 for three classes).  Its outputs say 'fifth form' in the line of the count.
usage: t_pairs24.py SEED SECONDS [target|tree|odd|climb|deep|named] [few]"""
import sys, time, random
import numpy as np
import rl24
from rl24 import v3, part3, SG, bad_all, facts
T14 = {(14,): (0, 0, 34), (13, 1): (0, 0, 34), (12, 2): (16, 308, 342), (12, 1, 1): (330, 0, 364), (11, 3): (0, 468, 502), (11, 2, 1): (0, 0, 34),
       (10, 4): (12, 240, 274), (10, 3, 1): (276, 0, 310), (10, 2, 2): (436, 160, 614), (9, 5): (52, 570, 604), (9, 4, 1): (254, 0, 288),
       (9, 3, 2): (176, 252, 462), (8, 6): (0, 316, 350), (8, 5, 1): (260, 0, 294), (8, 4, 2): (460, 96, 590), (8, 3, 3): (276, 172, 482),
       (7, 7): (64, 462, 496), (7, 6, 1): (280, 0, 314), (7, 5, 2): (104, 256, 394), (7, 4, 3): (312, 216, 562), (6, 6, 2): (450, 120, 604),
       (6, 5, 3): (260, 232, 526), (6, 4, 4): (494, 72, 600), (5, 5, 4): (338, 192, 564)}
BADN = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 0}
def zii_col(sp): return 0 if len(sp) < 3 else (428 if sp == (10, 2, 2) else T14[sp][0])
def plain3(sp):
    m = 1
    for s in sp: m *= BADN[s]
    return 20 * T14[sp][1] + 2 * m
PART3 = {sp: plain3(sp) for sp in T14 if sp != (14,)}       # the part of III in case (C2b), by the 3-split of X
PART3[(10, 2, 2)] = 4 * 828; PART3[(8, 4, 2)] = 12 * 220; PART3[(6, 6, 2)] = 2656; PART3[(6, 4, 4)] = 36 * 56; PART3[(9, 5)] = 20 * 570 + 2 * 192
CASE2B = {sp: 20 * zii_col(sp) + PART3[sp] for sp in PART3}
TOP = 11896
SUM0 = {12: 1848, 11: 0, 10: 1512, 9: 252, 8: 1400, 7: 280, 6: 1400, 5: 260}      # Fact II14: the signings of II(X) of sum 0, by the largest class
assert max(CASE2B.values()) == TOP == CASE2B[(6, 4, 4)] and CASE2B[(10, 2, 2)] == 11872
ZGE = {(2, 2, 2): 8, (4, 1, 1): 0, (3, 3): 2, (4, 2): 12, (6,): 0, (5, 1): 0, (3, 2, 1): 0}
L10 = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64), (8, 1, 1): (26, 110, 0),
       (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0), (6, 2, 2): (38, 110, 88), (5, 3, 2): (28, 110, 32),
       (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}
T10B = {sp: 20 * L10[sp][0] + 2 * L10[sp][2] for sp in L10}       # case v_Y > j_10, plain: 20 for each signing of Z(X_10) (at most o*), 2 m; the others enter no pair of type B
T10B[(7, 3)] = 720
assert max(T10B.values()) == 936 == T10B[(6, 2, 2)] and max(v for sp, v in T10B.items() if sp != (6, 2, 2)) == 784      # (6,2,2) by its sub-cases below: at most 824
def pairs(bx, by, sx, sy, jX=None):
    divs = sorted(bx); z = np.zeros((len(sx), len(sy)), dtype=bool)
    M = z.copy(); M0 = z.copy(); G = {}; MII = z.copy()
    for e in divs:
        if e % 3:
            g = z.copy()
            for e2 in divs:
                if e2 % 3 and e % e2 == 0: g |= np.outer(bx[e2], by[e2])
            G[e] = g
    for d in divs:
        if d % 3 == 0:
            e = part3(d); both = np.outer(bx[d], by[d])
            M |= both & ~G[e]                                   # the lemma's set: no divisor of e at which both are bad
            if jX is not None and v3(d) == jX: MII |= both & ~G[e]   # fifth form: the pairs with a divisor of the definition at the level j_X
            M0 |= both & ~np.outer(bx[e], by[e])                # the model's set: not both bad at e
    nz = (sx[:, None] + sy[None, :]) != 0
    M &= nz; M0 &= nz
    assert not (M & ~M0).any()
    if jX is not None: return int(M.sum()), int(M0.sum()), int((M & ~MII).sum())
    return int(M.sum()), int(M0.sum())
def sub2b(X, n, fx, fy):
    """(name, bound for the part of III) of the sub-case of the proof, for the 3-splits (10,2,2), (8,4,2), (6,6,2), (6,4,4), (9,5) of X in (C2b)"""
    sp = fx['sp']; vY = min(fy['vO']); jY = fy['j']
    big = [X[i] for i in fx['cls'][0]]
    if sp == (10, 2, 2):
        f10 = facts(big, n); sp10 = f10['sp']; j10 = f10['j']
        assert f10['O'] <= 40 and f10['Np'] <= 2, (big, n)
        for v, s in f10['lev'].items():                       # R1066's Lemma L10 as used
            a = int(s.sum())
            if v < j10: assert a <= 252 + f10['Np'], (big, n, v, a)
            elif v == j10: assert a <= L10[sp10][1], (big, n, v, a)
            else: assert a <= L10[sp10][2], (big, n, v, a)
        if j10 < 99: assert f10['Ostar'] <= L10[sp10][0], (big, n)
        # W18's Lemma 2 (b) as used: the part on X_10 of a signing with a witness of level v > j_X has a witness of level v in X_10; |Z(X_10)| <= |O*(X_10)|
        pos = fx['cls'][0]; idx = np.arange(1 << 14); proj = np.zeros(1 << 14, dtype=np.int64)
        for k, p in enumerate(pos): proj |= ((idx >> p) & 1) << k
        for v, w in fx['wit'].items():
            if v > fx['j'] and w.any():
                assert v in f10['wit'] and f10['wit'][v][proj[w]].all(), ('W18 Lemma 2 (b)', X, n, v)
        assert f10['Z'] <= f10['Ostar'] and f10['Zlow'] == 0, (big, n)
        if vY <= j10: return '(10,2,2) v_Y <= j_10', 4 * 828
        if sp10 != (6, 2, 2): return '(10,2,2) v_Y > j_10, X_10 = %s' % str(sp10), 4 * T10B[sp10]
        f6 = facts([big[i] for i in f10['cls'][0]], n)
        assert f6['O'] <= 2 and len(f6['vO']) <= 1
        if f6['O'] == 0: return '(10,2,2) v_Y > j_10, X_10 = (6,2,2), O(X_6) empty', 4 * 760
        v6 = min(f6['vO'])
        if vY < f6['j']: return '(10,2,2) v_Y > j_10, X_10 = (6,2,2), v_Y < j_6', 4 * 824
        if vY == v6: return '(10,2,2) v_Y > j_10, X_10 = (6,2,2), v_Y = v_6', 4 * 744
        return '(10,2,2) v_Y > j_10, X_10 = (6,2,2), v_Y >= j_6, not v_6', 4 * 824
    if sp == (8, 4, 2):
        f8 = facts(big, n)
        assert f8['O'] <= 8 and f8['Np'] == 0
        if f8['O'] == 0: return '(8,4,2) O(X_8) empty', 12 * 140
        levs = {}; o = f8['allbad'] & ~f8['F0']
        for v, s in f8['lev'].items():
            for i in np.nonzero(s & o)[0]: levs.setdefault(int(i), set()).add(v)
        assert all(len(t) == 1 for t in levs.values()), ('two levels for one signing of O(X_8)', X, n)
        a = [min(t) for t in levs.values()]; mC = min(a)
        assert mC >= f8['j']
        z24 = np.zeros(len(o), dtype=bool)
        for v, s in f8['lev'].items():
            if v >= mC: z24 |= s & f8['F0']
        assert int(z24.sum()) <= 24, ('more than 24 of sum 0 from the least level on', X, n)
        if mC < jY: return '(8,4,2) some level of O(X_8) below j_Y', 12 * 208
        if vY < f8['j']: return '(8,4,2) levels of O(X_8) >= j_Y, v_Y < j_8', 12 * 204          # fifth form: the model's split of this sub-case (r1464a's O3)
        Mge = np.zeros(len(o), dtype=bool)
        for v, s in f8['lev'].items():
            if v >= f8['j']: Mge |= s & f8['F0']
        assert int(Mge.sum()) <= 40, ('T16 Lemma S8: more than 40 of sum 0 from j_8 on', X, n)
        return '(8,4,2) levels of O(X_8) >= j_Y, v_Y >= j_8', 12 * 160
    if sp == (6, 6, 2):
        fk = [facts([X[i] for i in fx['cls'][t]], n) for t in (0, 1)]
        for f in fk: assert f['O'] <= 2 and len(f['vO']) <= 1
        if fk[0]['O'] == 0 and fk[1]['O'] == 0: return '(6,6,2) O empty for both classes of six', 1600
        nlow = sum(1 for f in fk if f['O'] > 0 and min(f['vO']) < jY)
        return '(6,6,2) %d classes of six with their level below j_Y' % nlow, {2: 2656, 1: 2496, 0: 2560}[nlow]
    if sp == (6, 4, 4):
        f6 = facts(big, n)
        assert f6['O'] <= 2 and len(f6['vO']) <= 1
        if f6['O'] == 0: return '(6,4,4) O(X_6) empty', 36 * 40
        return '(6,4,4) O(X_6) not empty', 36 * 56
    if sp == (9, 5):
        small = [X[i] for i in fx['cls'][1]]; f5 = facts(small, n)
        S5 = SG(5); eq5 = np.abs(S5.sum(axis=1)) == 5; ls = set()
        for v, s in f5['lev'].items():                     # Fact 5
            if (s & ~eq5).any(): ls.add(v)
            if (s & eq5).any(): assert f5['j'] == 99 or v < f5['j'], ('five equal signs bad at a level >= j_5', small, n)
        assert len(ls) <= 1 and int((f5['allbad'] & ~eq5).sum()) <= 6
        if ls and min(ls) == vY: return '(9,5) v_5 = v_Y', 576 * 10 + 192 * 22          # second form (the first form, t_pairs24.first-form.py, had 20 |III - F_0| + 384 here too)
        return '(9,5) no signing of kind (S), or v_5 != v_Y', 20 * fx['IIIout'] + 2 * 192
    return None, None
def check(X, Y, n, stats):
    bx = bad_all(X, n); by = bad_all(Y, n)
    fx = facts(X, n, bx); fy = facts(Y, n, by)
    assert fy['O'] <= 2 and len(fy['vO']) <= 1 and fy['Zge'] <= ZGE[fy['sp']] and (fy['O'] == 0 or fy['Zge'] <= 8), (Y, n)
    for e in by:                                             # the consequence of Fact Q6
        if e % 3:
            for e2 in by:
                if e % e2 == 0: assert not (by[e] & by[1] & ~by[e2]).any(), ('Q6', Y, n, e, e2)
    sp = fx['sp']; t2, t3, tall = T14[sp]; jX = fx['j']
    assert fx['O'] <= tall and fx['IIout'] <= t2 and fx['IIIout'] <= t3 and fx['Np'] <= 34, (X, n, sp, fx['O'], fx['IIout'], fx['IIIout'], fx['Np'])
    assert fx['N'] <= 3432 + fx['Np']
    assert jX == 99 or fx['II'] <= 3432 + fx['Np'], (X, n)
    assert len(sp) < 3 or fx['II'] <= 2342, (X, n, fx['II'])
    assert len(sp) < 3 or fx['II'] <= SUM0[sp[0]] + T14[sp][0] <= 2178, (X, n, fx['II'])      # fifth form: Fact II14 row by row (r1464a's O6)
    assert fx['Zlow'] == 0 and (len(sp) == 3 or fx['ZII'] == 0), (X, n)
    assert fx['Z'] <= (580 if sp == (10, 2, 2) else 570) and fx['ZII'] <= zii_col(sp), (X, n, sp, fx['Z'], fx['ZII'])
    assert not (fx['Zset'] & fx['F0']).any()
    c, c0, rest = pairs(bx, by, SG(14).sum(axis=1), SG(6).sum(axis=1), jX)
    numO = TOP
    if fy['O'] == 0:
        case = 'C1'; frame = 20 * fx['Z']; num = 11600
    else:
        vY = min(fy['vO']); jY = fy['j']; z = np.zeros(1 << 14, dtype=bool)
        alpha = int(fx['lev'].get(vY, z).sum())
        if vY <= jX:
            case = 'C2a Y=' + str(fy['sp']); assert alpha <= 3432 + fx['Np']
            frame = fy['O'] * alpha + fy['Zge'] * fx['O']; num = 11844
        else:
            low = z.copy()
            for v, s in fx['lev'].items():
                if jX < v < jY: low |= s
            IIIout = fx['IIIset'] & ~fx['F0']
            Lw = z.copy()                                    # third form: the signings with a WITNESS of a level in (j_X, j_Y)
            for v, s in fx['wit'].items():
                if jX < v < jY: Lw |= s
            assert not (Lw & ~low).any() and not (Lw & ~IIIout).any(), (X, n)
            p3third = 20 * int((IIIout & Lw).sum()) + fy['Zge'] * int((IIIout & ~Lw).sum()) + fy['O'] * alpha
            ZIII = z.copy()
            for v, s in fx['wit'].items():
                if v > jX: ZIII |= s
            Mset = (ZIII | (fx['Nset'] & ~fx['F0'] & fx['lev'].get(vY, z))) & IIIout      # fourth form: the set M of Lemma F (the signings of Z_III(X), and those of N'(X) that are bad at level v_Y)
            assert not (Lw & ~Mset).any()
            p3 = 20 * int((Mset & Lw).sum()) + fy['Zge'] * int((Mset & ~Lw).sum()) + fy['O'] * alpha
            assert p3 <= p3third
            w = 20 if jX < jY else fy['Zge']
            frame = w * fx['ZII'] + p3
            name, b3 = sub2b(X, n, fx, fy)
            if name is None: name, b3 = 'X=' + str(sp), PART3[sp]
            assert p3 <= b3 <= PART3[sp], (X, Y, n, sp, name, p3, b3)
            case = 'C2b ' + name; num = 20 * zii_col(sp) + b3
            assert num <= CASE2B[sp]
            # ---- fifth form: what referee r1464a drew, on the pairs themselves ----
            assert c - rest <= w * fx['ZII'] and rest <= p3, (X, Y, n, c, rest, p3)
            big = [X[i] for i in fx['cls'][0]]
            if sp == (10, 2, 2):
                bb = bad_all(big, n); f10 = facts(big, n, bb)
                c10, c10m = pairs(bb, by, SG(10).sum(axis=1), SG(6).sum(axis=1))
                assert c10m <= 828 and c10 <= 824 and (vY > f10['j'] or c10 <= 816) and rest <= 4 * c10, (X, Y, n, c10m, c10, rest)
                numO = 20 * 428 + 4 * 824
                if c10 > stats.get('PP(X_10, Y)', (-1,))[0]: stats['PP(X_10, Y)'] = (c10, 0, 824, n, sorted(big), sorted(Y), c10m)
            elif sp == (6, 6, 2):
                assert rest <= 2 * 1248, (X, Y, n, rest)
                numO = 20 * 450 + 2 * 1248
            elif sp in ((8, 4, 2), (6, 4, 4)):
                bb = bad_all(big, n); PPm = np.zeros((1 << len(big), 64), dtype=bool)
                for d in bb: PPm |= np.outer(bb[d], by[d])
                PPm &= ~np.outer(bb[1], by[1]); pp = int(PPm.sum())      # bad at one common divisor, not both of sum 0
                fb = facts(big, n, bb)
                cap, mult = (208, 12) if sp == (8, 4, 2) else ((56 if fb['O'] > 0 else 40), 36)
                assert pp <= cap and rest <= mult * pp, (X, Y, n, sp, pp, rest)
                if sp == (8, 4, 2): numO = 20 * 460 + 12 * 208
                key = 'pairs of (X_%d, Y) bad at one common divisor, not both of sum 0' % len(big)
                if pp > stats.get(key, (-1,))[0]: stats[key] = (pp, 0, cap, n, sorted(big), sorted(Y), 0)
            assert c <= numO <= TOP, (X, Y, n, sp, c, numO)
            if c > 11856:
                assert sp == (6, 4, 4) and fx['IIout'] > 492, (X, Y, n, c)
                for t in (1, 2):
                    U = big + [X[i] for i in fx['cls'][t]]
                    assert facts(U, n)['Np'] > 0, ('more than 11856 pairs with N\'(X_6 u D) empty', X, n)
    assert c <= frame <= num <= TOP, (X, Y, n, c, case, frame, num)
    if c > stats.get(case, (-1,))[0]: stats[case] = (c, frame, num, n, sorted(X), sorted(Y), c0)
    stats['n'] = stats.get('n', 0) + 1
    stats['cases'] = stats.get('cases', {}); stats['cases'][case] = stats['cases'].get(case, 0) + 1
    if c0 > stats.get('model', (-1,))[0]: stats['model'] = (c0, c, n, sorted(X), sorted(Y), case)
    return c, case
def crt(r3, q3, rm, m):
    if m == 1: return r3
    return (r3 * m * pow(m, -1, q3) + rm * q3 * pow(q3, -1, m)) % (q3 * m)
def digits(rng, size, K, pairs_):
    def rec(sz, l):
        if sz == 1 or l > K or rng.random() < 0.10: return [0] * sz
        ll = l
        while ll < K and rng.random() < 0.3: ll += 1
        unit = 2 if (pairs_ and sz % 2 == 0 and rng.random() < 0.8) else 1
        k = sz // unit
        if k == 1: return [0] * sz
        nparts = rng.choice([2, 3, 3]) if k >= 3 else 2
        cuts = sorted(rng.sample(range(1, k), nparts - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [k])]
        dg = rng.sample(range(3), nparts); out = []
        for part, g in zip(parts, dg):
            out += [g * 3 ** (ll - 1) + t for t in rec(part * unit, ll + 1)]
        return out
    return rec(size, 1)
def lift(rng, res, K, m):
    if m == 1: return res
    q3 = 3 ** K; kind = rng.random()
    if kind < 0.4: rm = [0] * len(res)
    elif kind < 0.75:
        pal = rng.sample(range(m), min(m, rng.choice([2, 3, 5]))); mp = {}
        rm = [mp.setdefault(r, rng.choice(pal)) for r in res]
    else: rm = [rng.randrange(m) for _ in res]
    return [crt(r, q3, x, m) for r, x in zip(res, rm)]
SPLITS = [(10, 2, 2)] * 5 + [(6, 4, 4)] * 3 + [(8, 4, 2)] * 2 + [(6, 6, 2)] * 2 + [(9, 5), (9, 5), (12, 2), (10, 4), (8, 6), (7, 7), (11, 3), (12, 1, 1), (10, 3, 1),
          (9, 4, 1), (9, 3, 2), (8, 5, 1), (8, 3, 3), (7, 6, 1), (7, 5, 2), (7, 4, 3), (6, 5, 3), (5, 5, 4), (13, 1), (11, 2, 1)]
def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); stats = {}; t0 = time.time()
    MODS = [(4, 1), (5, 1), (6, 1), (4, 5), (3, 35), (4, 7), (5, 5), (3, 5), (3, 7), (5, 7), (4, 35), (3, 25), (3, 11)]
    mode = sys.argv[3] if len(sys.argv) > 3 else 'random'
    TARGET = mode == 'target'; CLIMB = mode == 'climb'; TREE = CLIMB or mode == 'tree'; ODD = mode == 'odd'; DEEP = mode == 'deep'
    if DEEP: MODS = [(4, 5), (5, 5), (4, 35), (5, 35), (3, 35), (4, 5), (5, 35)]
    if ODD: MODS = [(4, 1), (5, 1), (4, 5), (4, 7), (3, 35), (5, 5), (4, 1)]
    OSPL = [(9, 5), (9, 5), (9, 5), (7, 7), (11, 3), (9, 3, 2), (7, 5, 2), (7, 4, 3), (5, 5, 4), (6, 5, 3), (8, 3, 3), (12, 1, 1), (10, 3, 1), (9, 4, 1), (8, 5, 1),
            (7, 6, 1), (12, 2), (10, 4), (8, 6), (6, 4, 4), (10, 2, 2), (8, 4, 2), (6, 6, 2)]
    def blocks(sz, l, K):
        if sz == 1 or l > K or rng.random() < 0.3: return [0] * sz
        ll = l
        while ll < K and rng.random() < 0.3: ll += 1
        npart = rng.choice([2, 3, 3]) if sz >= 3 else 2
        if sz == 3 and rng.random() < 0.6: parts = [1, 1, 1]
        elif sz == 5 and rng.random() < 0.6: parts = rng.choice([[3, 1, 1], [3, 2]])
        elif sz == 7 and rng.random() < 0.6: parts = rng.choice([[5, 1, 1], [3, 3, 1], [3, 2, 2], [4, 3], [5, 2]])
        elif sz == 9 and rng.random() < 0.6: parts = rng.choice([[7, 1, 1], [3, 3, 3], [5, 2, 2], [6, 3], [5, 4], [4, 4, 1]])
        else:
            cuts = sorted(rng.sample(range(1, sz), npart - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
        out = []
        for part, g in zip(parts, rng.sample(range(3), len(parts))):
            out += [g * 3 ** (ll - 1) + t for t in blocks(part, ll + 1, K)]
        return out
    if TREE: MODS = [(6, 1), (6, 1), (5, 1), (5, 5), (6, 5), (5, 7), (4, 35)]
    if len(sys.argv) > 4 and sys.argv[4] == 'few': MODS = [(1, 1), (2, 1), (1, 5), (2, 5), (1, 35), (2, 35), (2, 7), (1, 7), (2, 25), (2, 5), (2, 35), (3, 1), (3, 5)]
    def sub(sz, K):
        if sz == 1: return [0]
        if sz == 3 and rng.random() < 0.7: return [0, 3, 6]
        if rng.random() < 0.35:
            npart = rng.choice([2, 3, 3]) if sz >= 3 else 2
            cuts = sorted(rng.sample(range(1, sz), npart - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
            out = []
            for part, g in zip(parts, rng.sample(range(3), npart)):
                if part == 3 and rng.random() < 0.5: out += [3 * g + 9 * h for h in range(3)]
                elif part >= 2 and rng.random() < 0.3: out += [3 * g + 9 * rng.randrange(3) for _ in range(part)]
                else: out += [3 * g] * part
            return out
        return [3 * t for t in digits(rng, sz, K - 1, rng.random() < 0.7)]
    def yrand(K):
        c0 = rng.randint(1, K); base = 3 ** (c0 - 1); yk = rng.random()
        if yk < 0.7: return [g * base for g in rng.sample(range(3), 3) for h in (0, 0)]
        if yk < 0.82 and c0 < K:
            b2 = 3 ** rng.randint(c0, K - 1); return [0, b2, 2 * b2, base, base + b2, base + 2 * b2]
        if yk < 0.9: return [0] * 4 + [base, 2 * base]
        if yk < 0.95: return [0, 0, 3 * base, 3 * base, base, base]
        return blocks(6, 1, K)
    def target_pair(K, m):
        sp = rng.choice(SPLITS); dg = rng.sample(range(3), len(sp)); res = []
        for part, g in zip(sp, dg): res += [g + x for x in sub(part, K)]
        return lift(rng, res, K, m), lift(rng, yrand(K), K, m)
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m
        if DEEP:
            # X of 3-split (10,2,2) at level 1; X_10 five pairs on a random 3-tree from level 2 on; modulo 5 the five pairs of X_10 mostly in the
            # five classes (then X_10 u P is one full group (4,2,2,2,2) at 5: eight signings in N'(X_10 u P), two in N'(X_10)); Y three pairs or
            # another shape, sometimes with its "pairs" split modulo 5 or 7; then a short climb by moves of whole pairs of X_10 and of elements of Y
            while True:
                u = digits(rng, 5, K - 1, False)
                if len(set(u)) > 1 or rng.random() < 0.1: break
            res = [3 * t for t in u] + [1, 2]
            r5 = list(range(5)); rng.shuffle(r5); r5 += [rng.randrange(5), rng.randrange(5)]
            if rng.random() < 0.25: r5[rng.randrange(5)] = rng.randrange(5)
            if m == 5: rmx = r5
            else:
                pal = rng.sample(range(7), rng.choice([1, 1, 2, 3])); r7 = [rng.choice(pal) for _ in range(7)]
                rmx = [(21 * a + 15 * b) % 35 for a, b in zip(r5, r7)]
            X = [crt(r, 3 ** K, x, m) for r, x in zip(res, rmx) for _ in (0, 1)]
            yres = yrand(K); yk = rng.random()
            if yk < 0.5: ym = [0] * 6
            elif yk < 0.75: t = [rng.randrange(m) for _ in range(3)]; ym = [t[i // 2] for i in range(6)]
            else: a, b = rng.randrange(m), rng.randrange(m); ym = [a, b] * 3            # each "pair" split the same way modulo m
            Y = [crt(r, 3 ** K, x, m) for r, x in zip(yres, ym)]
            c, case = check(X, Y, n, stats)
            for step in range(16):
                if time.time() - t0 > secs: break
                X2, Y2 = X[:], Y[:]; r = rng.random()
                if r < 0.6:
                    i = 2 * rng.randrange(5); new = (X[i] + (n // 3 ** rng.randint(1, K - 1)) * rng.choice([1, 2])) % n       # keeps the residue modulo 3 and modulo m
                    X2[i] = X2[i + 1] = new
                elif r < 0.8:
                    i = rng.randrange(6); Y2[i] = (Y[i] + 3 ** K * rng.randrange(1, m)) % n
                else:
                    i = rng.randrange(6); Y2[i] = (Y[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
                c2, case2 = check(X2, Y2, n, stats)
                if c2 >= c: X, Y, c = X2, Y2, c2
            continue
        if ODD:
            sp = rng.choice(OSPL); res = []
            for part, g in zip(sp, rng.sample(range(3), len(sp))): res += [g + t for t in blocks(part, 2, K)]
            yres = yrand(K)
            if m > 1 and rng.random() < 0.5:
                key = sorted(set(res)); pal = rng.sample(range(m), min(m, rng.choice([2, 5, 7]))); mp = {k: rng.choice(pal) for k in key}
                if rng.random() < 0.4: mp = {k: i % m for i, k in enumerate(key)}
                X = [crt(r, 3 ** K, mp[r], m) for r in res]
            else: X = [crt(r, 3 ** K, 0, m) for r in res]
            Y = [crt(r, 3 ** K, 0, m) for r in yres]
            check(X, Y, n, stats); continue
        if TREE:
            while True:
                u = digits(rng, 7, K, False)
                if len(set(t % 3 for t in u)) > 1 or rng.random() < 0.15: break
            if m > 1:
                pal = rng.sample(range(m), min(m, rng.choice([1, 2, 5, 5, 7]))); um = [rng.choice(pal) for _ in u]
                if rng.random() < 0.3: um = [(i % 5) % m for i in range(7)]; rng.shuffle(um)
            else: um = [0] * 7
            X = [crt(r, 3 ** K, x, m) for r, x in zip(u, um) for _ in (0, 1)]
            yres = yrand(K)
            ym = [rng.randrange(m) for _ in range(3)] if m > 1 and rng.random() < 0.5 else [0] * 3
            Y = [crt(r, 3 ** K, ym[i // 2], m) for i, r in enumerate(yres)]
            c, case = check(X, Y, n, stats)
            if CLIMB:
                for step in range(40):
                    if time.time() - t0 > secs: break
                    X2 = X[:]; i = 2 * rng.randrange(7); r = rng.random()
                    if r < 0.5: new = (X[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
                    elif r < 0.75 and m > 1: new = (X[i] + 3 ** K * rng.randrange(1, m)) % n
                    else: new = (X[2 * rng.randrange(7)] + (n // 3 ** rng.randint(1, K)) * rng.choice([0, 1, 2])) % n
                    X2[i] = X2[i + 1] = new
                    c2, case2 = check(X2, Y, n, stats)
                    if c2 >= c: X, c = X2, c2
            continue
        if TARGET: X, Y = target_pair(K, m)
        else:
            X = lift(rng, digits(rng, 14, K, rng.random() < 0.6), K, m); Y = lift(rng, digits(rng, 6, K, rng.random() < 0.6), K, m)
        c, case = check(X, Y, n, stats)
        for step in range(25):
            if time.time() - t0 > secs: break
            X2, Y2 = X[:], Y[:]; T = X2 if rng.random() < 0.65 else Y2; i = rng.randrange(len(T)); r = rng.random()
            if r < 0.45: T[i] = (T[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            elif r < 0.7: T[i] = T[rng.randrange(len(T))]
            elif r < 0.85 and m > 1: T[i] = (T[i] + 3 ** K * rng.randrange(1, m)) % n
            else:
                j = rng.randrange(len(T)); T[i] = (T[j] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            if TARGET and (T is X2) and rl24.split(X2, n)[1] != rl24.split(X, n)[1]: continue
            c2, case2 = check(X2, Y2, n, stats)
            if c2 >= c: X, Y, c = X2, Y2, c2
    report(stats, time.time() - t0)
def report(stats, secs):
    print('pairs (X, Y) checked (all assertions held): %d in %.0f s (fifth form)' % (stats.get('n', 0), secs))
    extra = [k for k in stats if k.startswith('PP(X_10') or k.startswith('pairs of (X_')]
    for k in sorted(extra):
        v = stats[k]; print('  fifth form: %-72s largest met %4d (the number of the texts %4d) on Z_%d %s with Y = %s%s' % (k, v[0], v[2], v[3], v[4], v[5], ('; the larger set of R1064\'s Lemma A there: %d' % v[6]) if v[6] else ''))
    for k in sorted(k for k in stats if k not in ('n', 'cases', 'model') and k not in extra):
        v = stats[k]; print('  case %-66s checked %6d  largest |PP| met %5d (the model\'s larger set there %5d)  frame there %5d  number of the case %5d  on Z_%d X = %s Y = %s' % (k, stats['cases'][k], v[0], v[6], v[1], v[2], v[3], v[4], v[5]))
    v = stats['model']; print('  the largest number of pairs of the MODEL\'S larger set (not both bad at e) met: %d (|PP| there %d) on Z_%d X = %s Y = %s, case %s' % v)
def named():
    stats = {}; t0 = time.time()
    B = [x for x in [492, 756, 783, 1950, 2189, 3888, 4394, 5106, 6319, 6319, 7050, 7544] for _ in (0, 1)]; n = 8505
    cl = {}
    for b in B: cl.setdefault(b % 3, []).append(b)
    X = [c for c in cl.values() if len(c) == 14][0]; Y = [c for c in cl.values() if len(c) == 6][0]
    c, case = check(X, Y, n, stats)
    print('the best multiset known of the row (Z_8505): X = %s, Y = %s: |PP| = %d, case %s' % (X, Y, c, case))
    X = [0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2]; Y = [0, 0, 9, 9, 18, 18]
    c, case = check(X, Y, 27, stats); print('the tree of 11856 on Z_27: X = %s, Y = %s: |PP| = %d, case %s' % (X, Y, c, case))
    X = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 2, 2]; Y = [0, 0, 27, 27, 54, 54]
    c, case = check(X, Y, 81, stats); print('the tree with X of 3-split (10,2,2) on Z_81: X = %s, Y = %s: |PP| = %d, case %s' % (X, Y, c, case))
    X = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 2, 2]; Y = [0, 0, 9, 9, 18, 18]
    c, case = check(X, Y, 81, stats); print('the same X with Y split at the level of X_6 on Z_81: |PP| = %d, case %s' % (c, case))
    X = [0, 0, 27, 27, 54, 54, 3, 3, 6, 6, 1, 1, 2, 2]; Y = [0, 0, 9, 9, 18, 18]
    c, case = check(X, Y, 81, stats); print('the same with Y split between X_10 and X_6 on Z_81: |PP| = %d, case %s' % (c, case))
    X = [0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2]; Y = [0, 0, 1, 1, 2, 2]
    c, case = check(X, Y, 27, stats); print('X of 3-split (6,4,4) with Y split at the level of X on Z_27: |PP| = %d, case %s' % (c, case))
    report(stats, time.time() - t0)
if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[3] == 'named': named()
    else: main()
