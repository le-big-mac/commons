"""Role R888.  EXACT pieces of a multiset B of twenty-four elements with first split (8,8,8), over all 16777216 signings
(the sets "bad at d" by exactn.Signings.bad_at, the exact counter by integer forms that the coordinator's counters use),
with every clause of Statement C, Lemma III888 and Lemma S888 ASSERTED on it:
  the cover and |E| = 396162;  (R0): bad at a d with v_3(d) < j_0 and not of sum 0 => bad at some e prime to 3;
  bad at 3^(j_0) = three equal class sums;  for d with v_3(d) > j_0: bad at d = the three parts bad at d;
  for eps in S' and two classes of different sums: (eps|K_a, -eps|K_b) in N'(K_a u K_b);
  per class of eight (R866's Lemma L8 as the proof uses it): |O| <= 8, every signing of O has ONE level >= the split level,
      at most 24 signings of sum 0 are bad at some d with v_3(d) >= the least level;
  triples (three parts bad at one common divisor, not all of sum 0) <= F (the proof's sum) <= 57248;  |III \\ F_0| <= triples;
  per union of sixteen: |N'| <= 96 unless large, and <= 80 unless large or one full group (5,5,2,2,2) at its first live level;
      if large: N_5 = five equal sums +-2 inside N', at most 8 others;
  |T_k| <= P_k (pairs with one part);  P_k <= the table's bound of s888.py when B lies in five classes at one level of 5
      (kinds asserted to be the true ones) and Q = the pairs inside N_5 x N_5 exactly;
  |S'| <= 13824, and <= 11712 if a union is large; without a large union <= 9600, 10880, 12288, 13824 with no, one, two, three fives (g);
  with two unions large at one level: W is 11712, 9680 or at most 7572 (h); |T_j| >= Q_j when B is one full group at a level of 5 (i);
  two unions that are fives are fives at one level, B is one full group there, with the restrictions of Statement O1 on its sizes;
  when B lies in five classes modulo 5^i of one class modulo 5^(i-1): the signings of S' bad at 3^(j_0) 5^i = the formula S5 of s5max.py
      = Q_1 + Q_2 + Q_3, and 0 unless TWO unions are large at level i.
Bits: element i of the ordered list X_1 + X_2 + X_3; bit set = sign -1."""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
from s888 import LARGE, Pbound, kind, Q as Qform
from s5max import S5 as S5form
POP = np.array([bin(x).count('1') for x in range(256)], dtype=np.int8)
SUM8 = (8 - 2 * POP).astype(np.int8)
AR = np.arange(1 << 24, dtype=np.int32)
S1 = SUM8[AR & 255]; S2 = SUM8[(AR >> 8) & 255]; S3 = SUM8[AR >> 16]
SUM0 = (S1 + S2 + S3) == 0
EQ3 = (S1 == S2) & (S2 == S3)
E = EQ3 & (S1 != 0)
assert int(E.sum()) == 396162 and int(SUM0.sum()) == 2704156
A16 = np.arange(65536); SA = SUM8[A16 & 255].astype(np.int16) + SUM8[A16 >> 8]
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split_level(K, n):
    j = 1
    while 3 ** j <= n and n % 3 ** j == 0:
        if len({b % 3 ** j for b in K}) > 1: return j
        j += 1
    return None
def group_at(A, p, n):
    """(i, sizes) if A is one full group at a level i of p (one class modulo p^(i-1), p classes modulo p^i), else None"""
    i = 1
    while n % p ** i == 0:
        if len({a % p ** (i - 1) for a in A}) == 1:
            cl = {}
            for a in A: cl[a % p ** i] = cl.get(a % p ** i, 0) + 1
            if len(cl) == p: return i, cl
        i += 1
    return None
def sizes_at(A, p):
    cl = {}
    for a in A: cl[a % p] = cl.get(a % p, 0) + 1
    return sorted(cl.values(), reverse=True)
def analyse(n, B, label='', quiet=False):
    t0 = time.time(); B = [b % n for b in B]; assert len(B) == 24 and n % 2 == 1
    j0 = split_level(B, n); assert j0 is not None
    cls = {}
    for b in B: cls.setdefault(b % 3 ** j0, []).append(b)
    assert sorted(len(v) for v in cls.values()) == [8, 8, 8], 'not the row (8,8,8)'
    X = [sorted(v) for k, v in sorted(cls.items())]; Bo = X[0] + X[1] + X[2]
    DIV = exactn.divisors(n); S = exactn.Signings(24); S8 = exactn.Signings(8); S16 = exactn.Signings(16)
    flag = np.zeros(1 << 24, dtype=np.uint8); first = {}; gB = group_at(B, 5, n); s5 = None
    cbad = [{d: np.zeros(256, dtype=bool) for d in DIV} for t in range(3)]
    for t in range(3):
        for d in DIV: cbad[t][d][S8.bad_at(X[t], d)] = True
    for d in DIV:
        idx = S.bad_at(Bo, d); v = v3(d)
        if d == 3 ** j0: assert len(idx) == int(EQ3.sum()) and EQ3[idx].all()            # (F1): bad at 3^(j_0) = three equal sums
        if gB is not None and d == 3 ** j0 * 5 ** gB[0]: s5 = int((~SUM0[idx] & ~EQ3[idx]).sum())   # the part of S' at 3^(j_0) 5^i
        if v > j0:                                                                        # Lemma T: bad at d = three parts bad at d
            prod = np.multiply.outer(cbad[2][d], np.multiply.outer(cbad[1][d], cbad[0][d])).ravel()
            assert len(idx) == int(prod.sum()) and prod[idx].all()
        new = int((flag[idx] == 0).sum())
        if new: first[d] = new
        flag[idx] |= (1 if v < j0 else 0) | (2 if v == 0 else 0) | (4 if v == j0 else 0) | (8 if v > j0 else 0)
    low = (flag & 1) > 0; N = (flag & 2) > 0; II = (flag & 4) > 0; III = (flag & 8) > 0
    assert not (low & ~SUM0 & ~N).any()                                                   # (R0)
    assert not (E & ~II).any()
    Np = N & ~SUM0; Sp = II & ~SUM0 & ~E; IIIo = III & ~SUM0
    out = (flag > 0) & ~SUM0; assert (out == (E | Sp | IIIo | Np)).all()
    T = [Sp & (S1 != S2) & (S1 != S3), Sp & (S2 != S1) & (S2 != S3), Sp & (S3 != S1) & (S3 != S2)]
    assert ((T[0] | T[1] | T[2]) == Sp).all()
    res = dict(n=n, j0=j0, total=int(SUM0.sum()) + int(out.sum()), out=int(out.sum()), E=int(E.sum()), S=int(Sp.sum()), III=int(IIIo.sum()), Np=int(Np.sum()),
               T=[int(x.sum()) for x in T], at5=(sizes_at(B, 5) if n % 5 == 0 else None), at7=(sizes_at(B, 7) if n % 7 == 0 else None))
    # the classes: Lemma L8 as used, the triples
    F_levels = []; o = []; m = []
    for t in range(3):
        s = SUM8.astype(int); anyb = np.zeros(256, dtype=bool)
        for d in DIV: anyb |= cbad[t][d]
        O = np.flatnonzero(anyb & (s != 0)); assert len(O) <= 8
        jC = split_level(X[t], n); lev = {}
        for eta in O:
            L = {v3(d) for d in DIV if cbad[t][d][eta]}; assert len(L) == 1, ('a signing of O with two levels', X[t], eta, L)
            a = L.pop(); assert jC is not None and a >= jC; lev[a] = lev.get(a, 0) + 1
        mt = min(lev) if lev else 10 ** 6
        if lev:
            z = np.zeros(256, dtype=bool)
            for d in DIV:
                if v3(d) >= mt: z |= cbad[t][d]
            zc = int((z & (s == 0)).sum()); assert zc <= 24, ('more than 24 of sum 0 from the least level on', X[t], zc)
        o.append(lev); m.append(mt)
    Fsum = 0
    for v in range(0, v3(n) + 1):
        zeta = [70 if v < m[t] else 24 for t in range(3)]
        Fsum += (o[0].get(v, 0) + zeta[0]) * (o[1].get(v, 0) + zeta[1]) * (o[2].get(v, 0) + zeta[2]) - zeta[0] * zeta[1] * zeta[2]
    Tr = np.zeros(1 << 24, dtype=bool)
    for d in DIV: Tr |= np.multiply.outer(cbad[2][d], np.multiply.outer(cbad[1][d], cbad[0][d])).ravel()
    Tr &= ~((S1 == 0) & (S2 == 0) & (S3 == 0)); trip = int(Tr.sum())
    assert trip <= Fsum <= 57248, (trip, Fsum)
    assert not (IIIo & ~Tr).any() and res['III'] <= trip
    res.update(triples=trip, F=Fsum, levels=[sorted(x.items()) for x in o])
    # the unions
    pairs = [(0, 1), (0, 2), (1, 2)]; M = {}; info = {}; anylarge = False
    for (j, l) in pairs:
        A = X[j] + X[l]; Nm = np.zeros(65536, dtype=bool)
        for e in DIV:
            if e % 3: Nm[S16.bad_at(A, e)] = True
        Npr = Nm & (SA != 0); nA = int(Npr.sum()); g = group_at(A, 5, n); large = False; n5 = None
        if g is not None:
            i, cl = g; sz = tuple(sorted(cl.values(), reverse=True))
            if sz in LARGE:
                large = True; anylarge = True
                keys = sorted(cl); cs = np.zeros((5, 65536), dtype=np.int16)
                for q, a in enumerate(A):
                    cs[keys.index(a % 5 ** i)] += 1 - 2 * ((A16 >> q) & 1)
                N5 = (cs == cs[0]).all(axis=0) & (cs[0] != 0)
                assert (np.abs(cs[0][N5]) == 2).all() and int(N5.sum()) == LARGE[sz] and not (N5 & ~Npr).any()
                n5 = int(N5.sum()); assert nA - n5 <= 8
                info[(j, l)] = dict(n=nA, large=sz, level=i, N5=N5.reshape(256, 256).T)
        if not large:
            assert nA <= 96, ('a union that is not large with more than 96', A, nA)
            fives = g is not None and tuple(sorted(g[1].values(), reverse=True)) == (5, 5, 2, 2, 2)      # one full group (5,5,2,2,2) at its first live level
            assert fives or nA <= 80, ('a union that is neither large nor fives with more than 80', A, nA)   # Statement U (v) (referee r888a's O2)
            info[(j, l)] = dict(n=nA, large=None, fives=fives)
        M[(j, l)] = Npr.reshape(256, 256).T.copy()          # M[a, b]: a the signing of X_j, b of X_l
    # Statement C's map and the pairs
    a_ = AR & 255; b_ = (AR >> 8) & 255; c_ = AR >> 16
    ix = np.flatnonzero(Sp); a, b, c = a_[ix], b_[ix], c_[ix]; s1, s2, s3 = S1[ix], S2[ix], S3[ix]
    assert M[(0, 1)][a, 255 - b][s1 != s2].all() and M[(0, 2)][a, 255 - c][s1 != s3].all() and M[(1, 2)][b, 255 - c][s2 != s3].all()
    r12 = M[(0, 1)].sum(axis=1); c12 = M[(0, 1)].sum(axis=0); r13 = M[(0, 2)].sum(axis=1); c13 = M[(0, 2)].sum(axis=0); r23 = M[(1, 2)].sum(axis=1); c23 = M[(1, 2)].sum(axis=0)
    P = [int((r12.astype(np.int64) * r13).sum()), int((c12.astype(np.int64) * r23).sum()), int((c13.astype(np.int64) * c23).sum())]
    for k in range(3): assert res['T'][k] <= P[k]
    res.update(P=P, n_union=[info[q]['n'] for q in pairs], large=[info[q]['large'] for q in pairs], rho=[int(r12.max()), int(c12.max()), int(r13.max()), int(c13.max()), int(r23.max()), int(c23.max())])
    assert res['S'] <= 13824 and (not anylarge or res['S'] <= 11712)
    # ---- added after the reports: Lemma S888 (g) (Statement U (v)); Statement O1 (O1c), (O1d): two and three fives
    fv = [q for q in pairs if info[q].get('fives')]; res['fives'] = len(fv)
    if not anylarge: assert res['S'] <= (9600, 10880, 12288, 13824)[len(fv)], ('Lemma S888 (g)', res['S'], len(fv))
    if len(fv) >= 2:
        lv = {group_at(X[q[0]] + X[q[1]], 5, n)[0] for q in fv}; assert len(lv) == 1, 'two fives at two levels'
        gF = group_at(B, 5, n); assert gF is not None and gF[0] in lv, 'two fives: B is not one full group at their level'
        sz = sorted(gF[1].values(), reverse=True)
        if len(fv) == 3: assert sz == [6, 6, 6, 3, 3], sz
        if all(x % 2 == 0 for x in sz):
            assert sum(1 for x in sz if x >= 6) >= 2 and sz not in ([8, 4, 4, 4, 4], [10, 4, 4, 4, 2]), sz
            if sz == [6, 6, 4, 4, 4]: assert anylarge
    # the table's bound when B lies in five classes modulo 5^i
    res['heavy'] = None; res['table'] = None; res['S5'] = s5
    if gB is not None:
        i, cl = gB; keys = sorted(cl); k = [tuple(sum(1 for x in X[t] if x % 5 ** i == key) for key in keys) for t in range(3)]
        if all(v % 2 == 0 for v in cl.values()): res['heavy'] = tuple(sorted(cl.values(), reverse=True))
        assert s5 == S5form(k), ('the formula of s5max.py', s5, S5form(k))                 # the part of S' at 3^(j_0) 5^i by formula
        kinds = [kind(tuple(x + y for x, y in zip(k[j], k[l]))) for (j, l) in pairs]
        assert not s5 or kinds.count('L') >= 2                                             # Remark X (X2), referee r888b's change 4: S5 > 0 needs TWO unions that are large at level i
        assert s5 == Qform(k[0], k[1], k[2]) + Qform(k[1], k[0], k[2]) + Qform(k[2], k[0], k[1]), 'S5 = Q_1 + Q_2 + Q_3'
        for t, (o1, o2) in enumerate(((1, 2), (0, 2), (0, 1))): assert res['T'][t] >= Qform(k[t], k[o1], k[o2]), 'Lemma S888 (i)'
        ok = True
        for q, kd in zip(pairs, kinds):
            if kd == 'L': assert info[q]['large'] is not None and info[q]['level'] == i
            elif kd == 'O': assert info[q]['large'] is None
        nL = kinds.count('L')
        if res['heavy'] or nL >= 2:
            bd = [Pbound(k[0], k[1], k[2]), Pbound(k[1], k[0], k[2]), Pbound(k[2], k[0], k[1])]
            for t in range(3): assert P[t] <= bd[t][0], ('pairs above the table', t, P[t], bd[t])
            if nL >= 2:
                Wk = sum(x[0] for x in bd); assert res['S'] <= Wk and (Wk in (11712, 9680) or Wk <= 7572), ('Lemma S888 (h)', Wk)
            res['table'] = [x[0] for x in bd]; res['kinds'] = ''.join(kinds); res['k'] = k
            # Q exactly
            oth = {0: ((0, 1), (0, 2)), 1: ((0, 1), (1, 2)), 2: ((0, 2), (1, 2))}
            for t in range(3):
                q1, q2 = oth[t]
                if info[q1]['large'] is not None and info[q2]['large'] is not None and info[q1]['level'] == i and info[q2]['level'] == i:
                    m1 = info[q1]['N5'] if q1[0] == t else info[q1]['N5'].T; m2 = info[q2]['N5'] if q2[0] == t else info[q2]['N5'].T
                    qq = int((m1.sum(axis=1).astype(np.int64) * m2.sum(axis=1)).sum()); others = [x for x in range(3) if x != t]
                    assert qq == Qform(k[t], k[others[0]], k[others[1]]), ('Q', t, qq)
                    res.setdefault('Q', {})[t] = qq
    res['first'] = dict(sorted(first.items())); res['secs'] = round(time.time() - t0, 1)
    if not quiet:
        print(f"{label}: Z_{n}, j_0 = {j0}; at 5 {res['at5']}, at 7 {res['at7']}; heavy list {res['heavy']}")
        print(f"   total bad {res['total']}; outside F_0 {res['out']} ; E {res['E']}, S' {res['S']} (T_1, T_2, T_3: {res['T']}), III \\ F_0 {res['III']}, N'(B) {res['Np']}; sum of the four {res['E'] + res['S'] + res['III'] + res['Np']}")
        print(f"   triples {res['triples']} <= F {res['F']} <= 57248; levels of O in the classes (level, signings): {res['levels']}")
        print(f"   unions A_12, A_13, A_23: |N'| {res['n_union']}, large lists {res['large']}; pairs P_1, P_2, P_3 {P}; the table's bounds {res['table']}" + (f" kinds {res.get('kinds')} k {res.get('k')} Q {res.get('Q')}" if res['table'] else ''))
        print(f"   least divisors: {res['first']}; S' at 3^(j_0) 5^i (asserted equal to the formula S5 where B lies in five classes): {res['S5']}   [{res['secs']} s; every clause asserted]")
    return res
if __name__ == '__main__':
    n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
    analyse(n, B, 'given')
