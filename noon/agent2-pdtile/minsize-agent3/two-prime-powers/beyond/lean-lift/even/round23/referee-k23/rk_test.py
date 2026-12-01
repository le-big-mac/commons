# Referee's test of K23's statements on multisets of twenty-three elements in the setting M.
# usage: rk_test.py SEED SECONDS FAMILY   (FAMILY: gen | x | top | s11)
import sys, random, time, json
import numpy as np
sys.path.insert(0, '.')
import rk_lib as L
from math import comb

M = 23; SZ = 1 << 22
BIG = (11, 13, 17, 19, 23)
checks = {}; fails = []
def chk(cond, name, ctx):
    c = checks.setdefault(name, [0, 0])
    if cond: c[0] += 1
    else:
        c[1] += 1
        if len(fails) < 40: fails.append((name, ctx))
    return cond

def zeros(): return np.zeros(SZ, dtype=bool)
def setof(rows):
    a = zeros(); a[L.solve(rows, M)] = True; return a
def cnt(a): return 2 * int(a.sum())

def struct(B, q, a):
    groups = L.level_groups(B, range(M), q, a)
    full = [g for g in groups if len(g) == q]
    others = [c for g in groups if len(g) < q for c in g]
    return full, others

def name_struct(full, others):
    return (tuple(tuple(sorted(map(len, g), reverse=True)) for g in sorted(full, key=lambda g: -sum(map(len, g)))), tuple(sorted(map(len, others), reverse=True)))

def formula_c(full, others, Sp, pd_pairs):
    """Proposition M2 (c): sum of the sizes of the admissible F_q(P; v, e), P empty or a pair."""
    G = full[0]
    pieces = [(set(c), 'T') for c in G if len(c) >= 2] + [(set(c), 'U') for c in others]
    # every class outside G is a U-piece, also of one element (then everything is empty)
    tot = 0; byP = {}
    for P in [()] + [(3, 5), (3, 7), (5, 7)]:
        loc = {}
        ok = True
        if P:
            if set(Sp[P[0]]) & set(Sp[P[1]]): ok = False
            for p in P:
                w = [k for k, (c, _) in enumerate(pieces) if set(Sp[p]) <= c]
                if not w: ok = False
                else: loc[p] = w[0]
        if not ok: continue
        s = 0
        for v in (1, -1):
            for e in ([()] if not P else [(a, b) for a in (1, -1) for b in (1, -1)]):
                pr = 1
                for k, (c, kind) in enumerate(pieces):
                    free = len(c); tgt = v if kind == 'T' else 0
                    for t, p in enumerate(P):
                        if loc[p] == k: free -= p - 1; tgt += e[t]
                    pr *= L.N(free, tgt)
                s += pr
        byP[P] = s; tot += s
    return tot, byP

def bound_P4(Pi):
    t = {11: 3774, 13: 994, 17: 76, 19: 20, 23: 2}
    return 942240 + sum(t[q] for q in Pi) - 4 * (11 in Pi and 13 in Pi) - 2 * (11 in Pi and 23 in Pi)

stats = {}
def st(k, v=1): stats[k] = stats.get(k, 0) + v
def stmax(k, v): stats[k] = max(stats.get(k, v), v)

def analyse(B, fac, tag=''):
    ctx = {'n': int(np.prod([p ** e for p, e in fac.items()], dtype=object)), 'B': [int(b) for b in B], 'tag': tag}
    ss = {}
    for p in (3, 5, 7):
        if p not in fac: return None
        r = L.single_structure(B, p, fac[p])
        if r is None: return None
        ss[p] = r
    Sp = {p: ss[p][1] for p in ss}; ip = {p: ss[p][0] for p in ss}
    pd = not (set(Sp[3]) & set(Sp[5]) or set(Sp[3]) & set(Sp[7]) or set(Sp[5]) & set(Sp[7]))
    live = {q: L.live_levels(B, range(M), q, fac[q]) for q in fac}
    st('multisets'); st('pairwise disjoint' if pd else 'not pairwise disjoint')
    # ---------- exact, every divisor ----------
    exW = zeros(); exZ = {q: zeros() for q in BIG}; exAll = zeros(); exTwo = zeros(); exOne = {q: zeros() for q in BIG}
    nd = 0
    for d in L.divisors(fac):
        if not d: continue
        nd += 1
        codes = L.bad_at(B, d)
        if codes.size == 0: continue
        exAll[codes] = True
        primes = [p for p, k in d]; big = [p for p in primes if p >= 11]
        if not big: exW[codes] = True
        alllive = all(k in live[p] for p, k in d)
        if big and alllive:
            exZ[max(primes)][codes] = True
            chk(all(k == live[p][0] for p, k in d if p >= 11), '(A3) a bad signing at a divisor with all levels live has the FIRST live level at each prime >= 11', ctx)
            if len(big) >= 2: exTwo[codes] = True
            if len(big) == 1: exOne[big[0]][codes] = True
    st('divisors gone through', nd)
    count = cnt(exAll)
    # ---------- Proposition M1 ----------
    E = {p: setof(L.rows_E(M, [(p, Sp[p])])) for p in (3, 5, 7)}
    E357 = setof(L.rows_E(M, [(p, Sp[p]) for p in (3, 5, 7)])) if pd else zeros()
    W = E[3] | E[5] | E[7] | E357
    chk((cnt(E[3]), cnt(E[5]), cnt(E[7])) == (705432, 184756, 48620), 'M1: |E_3|, |E_5|, |E_7| = 705432, 184756, 48620', ctx)
    chk(cnt(E357) == 3432 * pd, 'M1: |E_357| = 3432 [pairwise disjoint]', ctx)
    chk(cnt(W) == 938808 + 3432 * pd, 'M1: the four sets disjoint, |W| = 938808 + 3432 [pd]', ctx)
    chk(bool((W == exW).all()), 'M1: exact W (all divisors 3^a 5^b 7^c) = E_3 u E_5 u E_7 u E_357', ctx)
    # ---------- Z_q^0 by Lemma H ----------
    Z0 = {}; HP = {}
    for q in BIG:
        Z0[q] = zeros(); HP[q] = {}
        if q in fac and live[q]:
            a = live[q][0]
            for P in L.subsets([3, 5, 7]):
                rows = L.rows_H(B, q, a, P, Sp)
                if rows is None: continue
                c = L.solve(rows, M)
                if c.size: HP[q][tuple(P)] = 2 * c.size; Z0[q][c] = True
    st('two live levels of 11', int(11 in fac and len(live[11]) == 2))
    for q in (13, 17, 19, 23):
        if q in fac: chk(len(live[q]) <= 1, '(A1) at most one live level of 13, 17, 19, 23', ctx)
    # ---------- Proposition X ----------
    X = zeros(); conf = None
    if 11 in fac and 13 in fac and live[11] and live[13]:
        st('11 and 13 live')
        f13, o13 = struct(B, 13, live[13][0]); f11, o11 = struct(B, 11, live[11][0])
        if len(f13) == 1 and not o13 and len(f11) == 1 and not o11:
            s13 = sorted(map(len, f13[0]), reverse=True); s11 = sorted(map(len, f11[0]), reverse=True)
            S13 = set(c[0] for c in f13[0] if len(c) == 1); S3 = set(Sp[3])
            if s13 == [10, 2] + [1] * 11 and s11 == [13] + [1] * 10:
                two = set(next(c for c in f13[0] if len(c) == 2)); big11 = set(next(c for c in f11[0] if len(c) == 13))
                if two == S3 and big11 == S13 | S3:
                    conf = 'Xi1'; sg = [1 if i in S13 else -1 for i in range(M)]
            if s13 == [11] + [1] * 12 and s11 == [12, 2] + [1] * 9:
                T13 = set(next(c for c in f13[0] if len(c) == 11)); c12 = set(next(c for c in f11[0] if len(c) == 12)); c2 = set(next(c for c in f11[0] if len(c) == 2))
                if S3 <= T13 and c12 == S13 and c2 == S3:
                    conf = 'Xi2'; sg = [1 if (i in S13 or i in S3) else -1 for i in range(M)]
                    T13mS3 = T13 - S3
        if conf:
            st('configuration ' + conf)
            xc = L.code_of(sg); X[xc] = True
            dX = [(13, live[13][0]), (11, live[11][0]), (3, ip[3])]
            chk(xc in set(L.bad_at(B, dX).tolist()), '(X2) the signing of X is bad at 13^a 11^b 3^i', ctx)
            chk(not any((X & Z0[q]).any() for q in BIG), '(X3) X disjoint from Z_13^0, Z_11, Z_17, Z_19, Z_23', ctx)
            S5 = set(Sp[5]); S7 = set(Sp[7])
            if conf == 'Xi1':
                S11 = set(c[0] for c in f11[0] if len(c) == 1)
                inW = pd and S5 <= S11 and S7 <= S13
            else:
                S11 = set(c[0] for c in f11[0] if len(c) == 1)
                inW = (S5 <= (S13 | S3)) or (pd and S5 <= S11 and S7 <= S13)
            chk(bool((X & W).any()) == bool(inW), '(X4) X inside W exactly in the stated cases', ctx)
            st('X inside W', int(inW))
            chk(sum(sg) in ((-1, 1) if conf == 'Xi1' else (5, -5)), 'X: the sums -v and 5v', ctx)
    # ---------- Proposition M2 (a), (b) ----------
    for q in (11, 17, 19, 23):
        chk(bool((exZ[q] == Z0[q]).all()), 'M2 (b): exact Z_%d (largest prime, all levels live, every cofactor) = Z_%d^0 (Lemma H at the first live level)' % (q, q), ctx)
    chk(bool((exZ[13] == (Z0[13] | X)).all()), 'M2 (b) / (X1): exact Z_13 = Z_13^0 u X', ctx)
    for q in BIG:
        chk(bool((exOne[q] == Z0[q]).all()), 'the signings bad at an all-live divisor with one prime q >= 11 = Z_q^0', ctx)
    pred = W | X
    for q in BIG: pred |= Z0[q]
    chk(bool((pred == exAll).all()), 'M2 (a): Bad = W u Z_11 u Z_13^0 u X u Z_17 u Z_19 u Z_23 (EVERY divisor against the description)', ctx)
    two_only = exTwo.copy()
    for q in BIG: two_only &= ~Z0[q]
    two_only &= ~W
    n2 = int(two_only.sum())
    if n2:
        st('multisets with a signing that needs a divisor with two primes >= 11')
        chk(conf is not None and bool((two_only <= X).all()), 'signings that need two primes >= 11 occur only as X in (Xi1), (Xi2)', ctx)
    if exTwo.any(): st('multisets with a signing bad at an all-live divisor with two primes >= 11')
    chk(bool((exTwo == X).all()), "REFEREE'S OWN, stronger than (X1): the signings bad at an all-live divisor with two or more primes >= 11 are EXACTLY X(B)", ctx)
    # ---------- (d): 23 ----------
    if 23 in fac and live[23]:
        st('23 live')
        f, o = struct(B, 23, live[23][0])
        chk(len(f) == 1 and not o and all(len(c) == 1 for c in f[0]), '(d) 23 live: sizes (1^23)', ctx)
        z = zeros(); z[0] = True
        chk(bool((Z0[23] == z).all()), '(d) Z_23 = the two constant signings', ctx)
    else:
        chk(not Z0[23].any(), '(d) Z_23 empty when 23 is not live', ctx)
    # ---------- (c) and S11 ----------
    zq = {q: cnt(Z0[q]) for q in BIG}
    sname = {}
    for q in BIG:
        if q in fac and live[q]:
            full, others = struct(B, q, live[q][0]); nm = name_struct(full, others); sname[q] = nm
            st('structures of first live levels met: ' + str(q) + ' ' + str(nm) if False else 'x', 0)
            onefull_single = len(full) == 1 and any(len(c) == 1 for c in full[0])
            if q != 11:
                chk(onefull_single and sum(len(c) == 1 for c in full[0]) >= 2 * q - 23, '(A2) q >= 13: one full group with at least 2q - 23 single elements', ctx)
            if onefull_single:
                tot, byP = formula_c(full, others, Sp, None)
                chk(tot == zq[q], 'M2 (c): |Z_q^0| = the sum of the products over admissible P (empty or a pair)', ctx)
                chk(all(len(P) in (0, 2) for P in HP[q]), 'M2 (c): the sets of Lemma H with one or three primes are empty', ctx)
                chk(all(HP[q].get(P, 0) == byP.get(P, 0) for P in set(HP[q]) | set(byP)), 'M2 (c): each |F_q(P)| = the product formula', ctx)
                if any(len(c) == 1 for c in others): chk(zq[q] == 0, 'M2 (c): a U-piece of one element: nothing', ctx)
            else:
                assert q == 11
                S3 = set(Sp[3]); exp = zeros(); kind = None
                if len(full) == 2:
                    sizes = sorted([sorted(map(len, g), reverse=True) for g in full])
                    if sizes == [[1] * 11, [1] * 11] and len(others) == 1:
                        kind = 'two full groups (1^11),(1^11)+1'
                    elif sizes == [[1] * 11, [2] + [1] * 10] and not others:
                        kind = 'two full groups (1^11),(2,1^10)'
                        G2 = next(g for g in full if any(len(c) == 2 for c in g)); G1 = next(g for g in full if g is not G2)
                        T = set(next(c for c in G2 if len(c) == 2))
                        if T == S3:
                            kind += ' class of two = S_3'
                            g1 = set(c[0] for c in G1)
                            for v1 in (1, -1):
                                for v2 in (1, -1):
                                    sg = [v1 if i in g1 else (-v2 if i in S3 else v2) for i in range(M)]
                                    exp[L.code_of(sg)] = True
                                    tot = sum(sg)
                                    chk(tot == (3 * v1 if v1 == -v2 else 19 * v1), '(S1) sums 3 v_1 and 19 v', ctx)
                            chk(cnt(exp) == 4 and cnt(exp & W) == 2 and cnt(exp & E[3]) == 2, '(S1) four signings, two of them in E_3, two outside W', ctx)
                    else: chk(False, '(A2) list of kinds: two full groups of another kind', ctx)
                elif len(full) == 1:
                    sizes = sorted(map(len, full[0]), reverse=True)
                    if sizes == [2] * 11 and len(others) == 1: kind = 'no single element (2^11)+1'
                    elif sizes == [3] + [2] * 10 and not others:
                        kind = 'no single element (3,2^10)'
                        T0 = set(next(c for c in full[0] if len(c) == 3))
                        if S3 <= T0:
                            kind += ' S_3 in the class of three'
                            rows = []
                            for c in full[0]:
                                if len(c) == 3: rows += [{c[0]: 1, c[1]: -1}, {c[0]: 1, c[2]: -1}]
                                else: rows.append({c[0]: 1, c[1]: 1})
                            first = setof(rows)
                            chk(cnt(first) == 2048 and bool((first <= E[3]).all()), '(S2) 2048 signings, all in E_3', ctx)
                            exp |= first
                            exp[L.code_of([-1 if i in S3 else 1 for i in range(M)])] = True
                            chk(cnt(exp) == 2050 and cnt(exp & ~W) == 2, '(S2) 2050 signings, 2 outside W', ctx)
                    else: chk(False, '(A2) list of kinds: one full group without a single element of another kind', ctx)
                else: chk(False, '(A2) more than two full groups', ctx)
                st('11: ' + str(kind))
                chk(bool((exp == exZ[11]).all()), 'S11: exact Z_11 = the signings of (S1)/(S2), ONE BY ONE', ctx)
                chk(all(P == (3,) for P in HP[11]), 'S11: only P = {3} nonempty', ctx)
                chk(zq[11] <= 2050 and cnt(Z0[11] & ~W) <= 2, 'S11: |Z_11| <= 2050, at most 2 outside W', ctx)
    # ---------- Lemma Z23 ----------
    xq = cnt(X)
    chk(zq[11] <= 3774 and zq[13] <= 1020 and zq[17] <= 76 and zq[19] <= 20 and zq[23] <= 2 and xq <= 2, '(Z0)', ctx)
    def is_struct(q, sizes): return q in sname and sname[q] == ((tuple(sizes),), ())
    def bigclass(q, size):
        full, _ = struct(B, q, live[q][0]); return set(next(c for c in full[0] if len(c) == size))
    c19a = is_struct(19, [5] + [1] * 18); c19b = is_struct(19, [3, 3] + [1] * 17)
    chk((zq[19] == 20) == c19a and (zq[19] == 18) == c19b and (c19a or c19b or zq[19] <= 12), '(Z19) 20 and 18 exactly at their structures, otherwise <= 12', ctx)
    S3, S5, S7 = set(Sp[3]), set(Sp[5]), set(Sp[7])
    cv = is_struct(11, [13] + [1] * 10) and (S3 | S5 | S7) <= bigclass(11, 13)
    cvi = is_struct(13, [11] + [1] * 12) and (S3 | S5) <= bigclass(13, 11)
    cvii = is_struct(17, [7] + [1] * 16) and (S3 | S5) <= bigclass(17, 7)
    if pd:
        chk((zq[11] == 3774) == bool(cv) and (cv or zq[11] <= 3684), '(Z11) 3774 exactly when (v), otherwise <= 3684', ctx)
        chk(zq[13] <= 994 and (zq[13] == 994) == bool(cvi) and (cvi or zq[13] <= 944), '(Z13) 994 exactly when (vi), otherwise <= 944', ctx)
        chk((zq[17] == 76) == bool(cvii) and (cvii or zq[17] <= 70), '(Z17) 76 exactly when (vii), otherwise <= 70', ctx)
    # ---------- Theorem 1, Theorem 2, Proposition T3, Proposition 4 ----------
    chk(count <= 947100, 'Theorem 1: count <= 947100', ctx)
    if count > 947100: print('REFUTATION', ctx, count, flush=True)
    if not pd: chk(count <= 943702, 'Theorem 1: not pairwise disjoint: count <= 943702', ctx); stmax('largest count, not pairwise disjoint', count)
    if pd and not (cv and cvi): chk(count <= 947058, 'Theorem 1: pairwise disjoint and (v) or (vi) fails: count <= 947058', ctx); stmax('largest count, pd and (v) or (vi) fails', count)
    Pi = [q for q in BIG if q in fac and live[q]]
    chk(count <= bound_P4(Pi), 'Proposition 4 (upper bound, by the primes with a live level)', ctx)
    st('sets of live primes met: ' + str(tuple(Pi)))
    formula = None
    if pd and cv and cvi and cvii and (c19a or c19b):
        T11 = bigclass(11, 13); T13 = bigclass(13, 11)
        k0 = next(iter(T11 - S3 - S5 - S7)); Y = S7 | {k0}
        j = len(T13 & Y)
        base = comb(j, 2) + comb(j, 3) + 2 * (k0 in T13)
        if c19a:
            T19 = bigclass(19, 5); h = len(T19 & Y)
            br = base + (S3 <= T19) + comb(h, 2); formula = 947100 - 2 * br
            st('Theorem 2 formula asserted'); st('  bracket %d' % br)
            cix = (k0 not in T13) and len(T13 & S7) <= 1; cx = (not S3 <= T19) and h <= 1
            chk((count == 947100) == (cix and cx), 'Theorem 2: 947100 exactly when (ix) and (x) (given (iv) to (viii))', ctx)
        else:
            full, _ = struct(B, 19, live[19][0]); Ta, Tb = [set(c) for c in full[0] if len(c) == 3]
            br = base + (len(S3 & Ta) == 1 and len(S3 & Tb) == 1) + len(Ta & Y) * len(Tb & Y); formula = 947098 - 2 * br
            st('Proposition T3 (1) formula asserted'); st("  bracket' %d" % br)
        chk(count == formula, 'Theorem 2 / Proposition T3 (1): count = the formula', ctx)
        chk(cnt(Z0[11] | Z0[13]) == 4764 - 2 * base, '|Z_11 u Z_13| = 4764 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13])', ctx)
        chk(not any((W & Z0[q]).any() for q in BIG), 'near the top: W disjoint from every Z_q', ctx)
    else:
        chk(count <= 947094, 'Proposition T3 (2): every other multiset <= 947094', ctx)
        stmax('largest count among "every other multiset"', count)
        chk(count != 947100, 'Theorem 2 "only if"', ctx)
    st('count %d' % count if count >= 947090 else 'count below 947090')
    return count

# ---------------- builders ----------------
def digits_from_classes(rnd, q, e, classes, level=1, outside=()):
    """classes: list of lists of element indices (the subclasses of ONE group at the given level, distinct digits);
    outside: list of lists (classes outside the group, level 2 only: each its own class modulo q^2, in other groups).
    returns residues modulo q^e."""
    r = [None] * M
    dg = list(range(q)); rnd.shuffle(dg)
    assert len(classes) <= q
    if level == 1:
        assert not outside
        for c, d in zip(classes, dg):
            for i in c: r[i] = d + (q * rnd.randrange(q) if e == 2 and rnd.random() < 0.5 else 0)
    else:
        assert e == 2
        g0 = rnd.randrange(q)
        for c, d in zip(classes, dg):
            for i in c: r[i] = g0 + q * d
        og = [x for x in range(q) if x != g0]
        for c in outside:
            d1 = rnd.choice(og); d2 = rnd.randrange(q)
            for i in c: r[i] = d1 + q * d2
    assert all(x is not None for x in r)
    return r

def single_digits(rnd, p, e, S):
    lvl = rnd.randint(1, e)
    r = [0] * M
    low = rnd.randrange(p) if lvl == 2 else 0
    dg = list(range(p)); rnd.shuffle(dg)
    for i in range(M):
        if i in S: d = dg[1 + S.index(i)]
        else: d = dg[0]
        if lvl == 1: r[i] = d + (p * rnd.randrange(p) if e == 2 else 0)
        else: r[i] = low + p * d
    return r

def pick_S(rnd, disjoint, prefer=None):
    idx = list(range(M)); rnd.shuffle(idx)
    if disjoint: return sorted(idx[:2]), sorted(idx[2:6]), sorted(idx[6:12])
    while True:
        a = sorted(rnd.sample(range(M), 2)); b = sorted(rnd.sample(range(M), 4)); c = sorted(rnd.sample(range(M), 6))
        if set(a) & set(b) or set(a) & set(c) or set(b) & set(c): return a, b, c

def composition(rnd, total, parts, skew):
    sizes = [1] * parts
    for _ in range(total - parts):
        k = 0 if rnd.random() < skew else rnd.randrange(parts)
        sizes[k] += 1
    return sizes

def random_prime_digits(rnd, q, e, S3, S5, S7):
    """a random structure of q, biased so that S_3, S_5, S_7 lie inside classes"""
    if rnd.random() < 0.7:
        blocks = [list(S3), list(S5), list(S7)]; rnd.shuffle(blocks)
        order = []
        for b in blocks:
            for i in b:
                if i not in order: order.append(i)
        rest = [i for i in range(M) if i not in order]; rnd.shuffle(rest)
        if rnd.random() < 0.3:
            k = rnd.randrange(len(order) + 1); order = order[:k] + rest[:3] + order[k:]; rest = rest[3:]
        order += rest
    else:
        order = list(range(M)); rnd.shuffle(order)
    mode = rnd.random()
    if mode < 0.6 or e == 1:
        parts = q if rnd.random() < 0.85 else rnd.randint(2, q - 1)
        parts = min(parts, M)
        sizes = composition(rnd, M, parts, rnd.choice([0.0, 0.5, 0.8, 0.95]))
        if rnd.random() < 0.3: rnd.shuffle(sizes)
        classes = []; k = 0
        for s in sizes: classes.append(order[k:k + s]); k += s
        return digits_from_classes(rnd, q, e, classes, 1)
    else:
        R = rnd.choice([0, 0, 1, 2, 2, 3, 4, 4, 6])
        if M - R < q: R = max(0, M - q)
        inside = order[:M - R]; out = order[M - R:]
        sizes = composition(rnd, M - R, q, rnd.choice([0.0, 0.5, 0.8, 0.95]))
        classes = []; k = 0
        for s in sizes: classes.append(inside[k:k + s]); k += s
        outs = []
        while out:
            s = rnd.choice([1, 2, 2, len(out)]); s = min(s, len(out)); outs.append(out[:s]); out = out[s:]
        return digits_from_classes(rnd, q, 2, classes, 2, outs)

def build_gen(rnd):
    S3, S5, S7 = pick_S(rnd, rnd.random() < 0.65)
    exps = {3: rnd.choice([1, 1, 2]), 5: rnd.choice([1, 1, 2]), 7: rnd.choice([1, 1, 1, 2])}
    digs = {p: single_digits(rnd, p, exps[p], S) for p, S in ((3, S3), (5, S5), (7, S7))}
    for q, pr in ((11, 0.85), (13, 0.8), (17, 0.4), (19, 0.4), (23, 0.25)):
        if rnd.random() < pr:
            exps[q] = rnd.choice([1, 1, 2]) if q <= 13 else 1
            if q == 23 and rnd.random() < 0.7:
                o = list(range(M)); rnd.shuffle(o); digs[q] = digits_from_classes(rnd, q, 1, [[i] for i in o], 1)
            else:
                digs[q] = random_prime_digits(rnd, q, exps[q], S3, S5, S7)
    return digs, exps, 'gen'

def build_s11(rnd):
    """the new kinds of level of 11, and two live levels of 11"""
    kind = rnd.choice(['2g+1', '2g', '2g', 'ns+1', 'ns', 'ns', 'twolevels'])
    o = list(range(M)); rnd.shuffle(o)
    exps = {3: rnd.choice([1, 2]), 5: 1, 7: 1, 11: 2}
    r = [None] * M
    if kind in ('2g+1', '2g'):
        g1 = o[:11]; g2 = o[11:22] if kind == '2g+1' else o[11:]
        a, b = rnd.sample(range(11), 2)
        d = list(range(11)); rnd.shuffle(d)
        for t, i in enumerate(g1): r[i] = a + 11 * d[t]
        rnd.shuffle(d)
        for t, i in enumerate(g2): r[i] = b + 11 * d[min(t, 10)]
        two = g2[10:12] if kind == '2g' else None
        if kind == '2g+1':
            c = rnd.choice([x for x in range(11) if x not in (a, b)]); r[o[22]] = c + 11 * rnd.randrange(11)
    elif kind in ('ns+1', 'ns'):
        d = list(range(11)); rnd.shuffle(d); lvl = rnd.choice([1, 2])
        for t in range(11):
            for i in o[2 * t:2 * t + 2]: r[i] = (d[t] + 11 * rnd.randrange(11)) if lvl == 1 else (3 + 11 * d[t])
        if kind == 'ns': r[o[22]] = (d[0] + 11 * rnd.randrange(11)) if lvl == 1 else (3 + 11 * d[0]); two = [o[0], o[1], o[22]]
        else:
            if lvl == 1:   # the further element must be outside the group: level 2 needed
                for t in range(11):
                    for i in o[2 * t:2 * t + 2]: r[i] = 3 + 11 * d[t]
            r[o[22]] = 5 + 11 * rnd.randrange(11); two = None
    else:
        # level 1: (13, 1^10) ; inside the class of thirteen a full group at level 2
        d = list(range(11)); rnd.shuffle(d)
        big = o[:13]
        for t, i in enumerate(o[13:]): r[i] = d[1 + t] + 11 * rnd.randrange(11)
        d2 = list(range(11)); rnd.shuffle(d2)
        for t, i in enumerate(big): r[i] = d[0] + 11 * d2[t if t < 11 else rnd.randrange(11)]
        two = None
    if two is not None and rnd.random() < 0.6:
        S3 = sorted(rnd.sample(two, 2))
        rest = [i for i in range(M) if i not in S3]; rnd.shuffle(rest)
        if rnd.random() < 0.7: S5 = sorted(rest[:4]); S7 = sorted(rest[4:10])
        else: S5 = sorted(rnd.sample(range(M), 4)); S7 = sorted(rnd.sample(range(M), 6))
    else:
        S3, S5, S7 = pick_S(rnd, rnd.random() < 0.6)
    digs = {p: single_digits(rnd, p, exps[p], S) for p, S in ((3, S3), (5, S5), (7, S7))}
    digs[11] = r
    if rnd.random() < 0.4:
        exps[13] = 1; digs[13] = random_prime_digits(rnd, 13, 1, S3, S5, S7)
    return digs, exps, 's11:' + kind

def build_xi(rnd):
    """(Xi1) and (Xi2) exactly, and one-step perturbations of them"""
    o = list(range(M)); rnd.shuffle(o)
    which = rnd.choice([1, 2])
    exps = {3: rnd.choice([1, 1, 2]), 5: 1, 7: 1, 11: rnd.choice([1, 1, 2]), 13: rnd.choice([1, 1, 2])}
    pert = rnd.choice(['none', 'none', 'none', 'S3', 'move13single', 'movepair', 'swapT', 'none'])
    if which == 1:
        T = o[:10]; T2 = o[10:12]; S13 = o[12:]
        c13 = [T, T2] + [[i] for i in S13]
        c11 = [S13 + T2] + [[i] for i in T]
        S3 = sorted(T2)
        if pert == 'move13single': x = c11[0].pop(0); c11[rnd.randrange(1, 11)].append(x)
        if pert == 'movepair': c11[0].remove(T2[0]); c11[rnd.randrange(1, 11)].append(T2[0])
        if pert == 'swapT': x = c11[1].pop(); y = c11[0].pop(0); c11[1].append(y); c11[0].append(x)
        S11s = T
    else:
        T13 = o[:11]; S13 = o[11:]
        S3 = sorted(T13[:2])
        c13 = [T13] + [[i] for i in S13]
        c11 = [list(S13), list(S3)] + [[i] for i in T13[2:]]
        if pert == 'move13single': x = c11[0].pop(0); c11[rnd.randrange(1, 11)].append(x)
        if pert == 'movepair': c11[1].remove(S3[0]); c11[rnd.randrange(2, 11)].append(S3[0]); c11 = [c for c in c11 if c]
        if pert == 'swapT': x = c11[2].pop(); y = c11[0].pop(0); c11[2].append(y); c11[0].append(x)
        S11s = T13[2:]
    if pert == 'S3':
        S3 = sorted(rnd.sample(range(M), 2)) if rnd.random() < 0.5 else sorted([S3[0], rnd.choice([i for i in range(M) if i not in S3])])
    l13 = 2 if (exps[13] == 2 and rnd.random() < 0.5) else 1
    l11 = 2 if (exps[11] == 2 and rnd.random() < 0.5) else 1
    digs = {13: digits_from_classes(rnd, 13, exps[13], c13, l13), 11: digits_from_classes(rnd, 11, exps[11], c11, l11)}
    rest = [i for i in range(M) if i not in S3]
    w = rnd.random()
    def take(pool, k):
        pool = [i for i in pool if i not in S3]
        if len(pool) < k: return sorted(rnd.sample(rest, k))
        return sorted(rnd.sample(pool, k))
    if w < 0.3:
        S5 = take(S11s, 4); S7 = take([i for i in S13 if i not in S5], 6)
    elif w < 0.5:
        S5 = sorted(rnd.sample(list(S13) + list(S3), 4)); S7 = take([i for i in rest if i not in S5], 6)
    elif w < 0.8:
        rnd.shuffle(rest); S5 = sorted(rest[:4]); S7 = sorted(rest[4:10])
    else:
        S5 = sorted(rnd.sample(range(M), 4)); S7 = sorted(rnd.sample(range(M), 6))
    for p, S in ((3, S3), (5, S5), (7, S7)): digs[p] = single_digits(rnd, p, exps[p], S)
    if rnd.random() < 0.2:
        q = rnd.choice([17, 19, 23]); exps[q] = 1
        if q == 23: oo = list(range(M)); rnd.shuffle(oo); digs[q] = digits_from_classes(rnd, q, 1, [[i] for i in oo], 1)
        else: digs[q] = random_prime_digits(rnd, q, 1, S3, S5, S7)
    return digs, exps, 'xi%d:%s' % (which, pert)

def build_x(rnd):
    if rnd.random() < 0.35: return build_xi(rnd)
    return build_x_wide(rnd)

def build_x_wide(rnd):
    """the family of Proposition X and a wide neighbourhood: 13 with a large class, 11 live on (part of) it with single
    elements of 13; and structures that the proof does not name"""
    o = list(range(M)); rnd.shuffle(o)
    exps = {3: rnd.choice([1, 1, 2]), 5: 1, 7: 1, 11: rnd.choice([1, 1, 2]), 13: 1}
    k13 = rnd.choice(['11', '11', '10+2', '10+2', '10;1', '9+3', '9+2+2', '9;2', '8+4', '8+3+2', '10+2b', 'rand'])
    lvl13 = 1; out13 = []
    if k13 == '11': sizes = [11] + [1] * 12
    elif k13 in ('10+2', '10+2b'): sizes = [10, 2] + [1] * 11
    elif k13 == '10;1': sizes = [10] + [1] * 12; lvl13 = 2
    elif k13 == '9+3': sizes = [9, 3] + [1] * 11
    elif k13 == '9+2+2': sizes = [9, 2, 2] + [1] * 10
    elif k13 == '9;2': sizes = [9] + [1] * 12; lvl13 = 2
    elif k13 == '8+4': sizes = [8, 4] + [1] * 11
    elif k13 == '8+3+2': sizes = [8, 3, 2] + [1] * 10
    else: sizes = sorted(composition(rnd, M, 13, rnd.choice([0.5, 0.8, 0.95])), reverse=True)
    classes = []; k = 0
    for s in sizes: classes.append(o[k:k + s]); k += s
    rest = o[k:]
    if lvl13 == 2:
        exps[13] = 2
        out13 = [rest] if rnd.random() < 0.5 or len(rest) == 1 else [[x] for x in rest]
    digs = {13: digits_from_classes(rnd, 13, exps[13], classes, lvl13, out13)}
    T = classes[0]; singles = [c[0] for c in classes if len(c) == 1]; small = [c for c in classes[1:] if len(c) >= 2]
    # 11: a set Lset of eleven elements in eleven different classes
    style = rnd.random()
    if style < 0.55:
        nb = 1 if rnd.random() < 0.7 else 2
        fromT = T[:min(len(T), 11 - nb)] if rnd.random() < 0.8 else rnd.sample(T, min(len(T), 11 - nb) - 1)
        Lset = list(fromT) + rnd.sample(singles, nb)
        pool = [i for i in range(M) if i not in Lset]; rnd.shuffle(pool)
        while len(Lset) < 11: Lset.append(pool.pop())
    elif style < 0.75:
        # the single elements of 13 in different classes of 11
        Lset = rnd.sample(singles, min(11, len(singles)))
        pool = [i for i in range(M) if i not in Lset]; rnd.shuffle(pool)
        while len(Lset) < 11: Lset.append(pool.pop())
    else:
        Lset = rnd.sample(range(M), 11)
    others = [i for i in range(M) if i not in Lset]
    cls = [[i] for i in Lset]
    b0s = [t for t, i in enumerate(Lset) if i in singles]
    mode = rnd.random()
    star = rnd.choice(b0s) if (b0s and rnd.random() < 0.7) else rnd.randrange(11)
    out11 = []
    for i in others:
        if mode < 0.45: cls[star].append(i)
        elif mode < 0.7:
            if i in singles or rnd.random() < 0.5: cls[star].append(i)
            else: cls[rnd.randrange(11)].append(i)
        elif mode < 0.85:
            # pairs go together
            mate = next((c for c in small if i in c), None)
            t = star if mate is None else (11 + sum(mate)) % 11
            cls[t if rnd.random() < 0.8 else rnd.randrange(11)].append(i)
        else: cls[rnd.randrange(11)].append(i)
    lvl11 = 1
    if exps[11] == 2 and rnd.random() < 0.6:
        lvl11 = 2
        if rnd.random() < 0.3:
            # some elements outside the group at level 2
            cand = [c for c in cls if len(c) >= 3]
            if cand:
                c = rnd.choice(cand); x = c.pop(); out11 = [[x]] if rnd.random() < 0.5 or len(c) < 3 else [[x, c.pop()]]
    digs[11] = digits_from_classes(rnd, 11, exps[11], cls, lvl11, out11)
    # S_3, S_5, S_7
    twos11 = [c for c in cls if len(c) == 2]
    cands = [c for c in small if len(c) == 2] + twos11
    u = rnd.random()
    if u < 0.55 and cands: S3 = sorted(rnd.choice(cands))
    elif u < 0.8: S3 = sorted(rnd.sample(T, 2))
    else: S3 = sorted(rnd.sample(range(M), 2))
    rest = [i for i in range(M) if i not in S3]
    S11s = [c[0] for c in cls if len(c) == 1]
    w = rnd.random()
    def take(pool, k):
        pool = [i for i in pool]
        if len(pool) < k: pool = pool + [i for i in rest if i not in pool]
        return sorted(rnd.sample(pool, k))
    if w < 0.25:
        S5 = take([i for i in S11s if i not in S3], 4); S7 = take([i for i in singles if i not in S3 and i not in S5], 6)
    elif w < 0.4:
        S5 = take([i for i in singles if i not in S3] + list(S3), 4); S7 = take([i for i in rest if i not in S5], 6)
    elif w < 0.75:
        rnd.shuffle(rest); S5 = sorted(rest[:4]); S7 = sorted(rest[4:10])
    else:
        S5 = sorted(rnd.sample(range(M), 4)); S7 = sorted(rnd.sample(range(M), 6))
    for p, S in ((3, S3), (5, S5), (7, S7)): digs[p] = single_digits(rnd, p, exps[p], S)
    if rnd.random() < 0.15:
        q = rnd.choice([17, 19, 23]); exps[q] = 1
        if q == 23: oo = list(range(M)); rnd.shuffle(oo); digs[q] = digits_from_classes(rnd, q, 1, [[i] for i in oo], 1)
        else: digs[q] = random_prime_digits(rnd, q, 1, S3, S5, S7)
    return digs, exps, 'x:' + k13

def build_top(rnd):
    """(iv) to (viii) with random overlaps, 19 at one of its two largest structures; near misses"""
    o = list(range(M)); rnd.shuffle(o)
    S3 = o[:2]; S5 = o[2:6]; S7 = o[6:12]; k0 = o[12]; O = o[13:]
    Y = S7 + [k0]
    exps = {p: 1 for p in (3, 5, 7, 11, 13, 17, 19)}
    miss = rnd.random() < 0.3; mk = rnd.choice(['v', 'vi', 'vi944', 'vi944', 'vii', 'viii', 'pd']) if miss else None
    # 11
    T11 = S3 + S5 + S7 + [k0]
    if mk == 'v':
        x = rnd.choice(S3 + S5 + S7); y = rnd.choice(O); T11 = [i for i in T11 if i != x] + [y]
    c11 = [T11] + [[i] for i in range(M) if i not in T11]
    # 13
    jj = rnd.choice([0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 3, 4, 5])
    fromY = rnd.sample(S7, jj) if rnd.random() < 0.7 else ([k0] + rnd.sample(S7, jj - 1) if jj >= 1 else [])
    Z = fromY + rnd.sample(O, 5 - jj)
    T13 = S3 + S5 + Z
    if mk == 'vi':
        x = rnd.choice(S3 + S5); y = rnd.choice([i for i in range(M) if i not in T13]); T13 = [i for i in T13 if i != x] + [y]
    if mk == 'vi944':
        T13 = S3 + S7 + rnd.sample([i for i in range(M) if i not in S3 + S7 + S5[:1]], 3)
    c13 = [T13] + [[i] for i in range(M) if i not in T13]
    # 17
    r = rnd.choice([i for i in range(M) if i not in S3 + S5])
    T17 = S3 + S5 + [r]
    if mk == 'vii':
        x = rnd.choice(S3 + S5); y = rnd.choice([i for i in range(M) if i not in T17]); T17 = [i for i in T17 if i != x] + [y]
    c17 = [T17] + [[i] for i in range(M) if i not in T17]
    # 19
    def biased(k):
        hh = rnd.choice([0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4, 5]); hh = min(hh, k)
        got = rnd.sample(Y, hh)
        pool = [i for i in range(M) if i not in Y]
        if rnd.random() < 0.25 and k - hh >= 2: got += S3; pool = [i for i in pool if i not in S3]
        got += rnd.sample(pool, k - len(got))
        return got
    u = rnd.random()
    if mk == 'viii':
        sizes = rnd.choice([[4, 2] + [1] * 17, [3, 2, 2] + [1] * 16, [2, 2, 2, 2] + [1] * 15])
        oo = biased(6) + [i for i in range(M)]; seen = []
        for i in oo:
            if i not in seen: seen.append(i)
        c19 = []; k = 0
        for s in sizes: c19.append(seen[k:k + s]); k += s
    elif u < 0.6:
        T19 = biased(5); c19 = [T19] + [[i] for i in range(M) if i not in T19]
    else:
        six = biased(6); rnd.shuffle(six)
        if rnd.random() < 0.3 and set(S3) <= set(six):
            rest6 = [i for i in six if i not in S3]; six = [S3[0]] + rest6[:2] + [S3[1]] + rest6[2:]
        c19 = [six[:3], six[3:]] + [[i] for i in range(M) if i not in six]
    digs = {11: digits_from_classes(rnd, 11, 1, c11, 1), 13: digits_from_classes(rnd, 13, 1, c13, 1),
            17: digits_from_classes(rnd, 17, 1, c17, 1), 19: digits_from_classes(rnd, 19, 1, c19, 1)}
    if mk == 'pd':
        S5 = S5[:3] + [rnd.choice(S3 + S7)]
    for p, S in ((3, S3), (5, S5), (7, S7)): digs[p] = single_digits(rnd, p, 1, sorted(S))
    if rnd.random() < 0.4:
        exps[23] = 1; oo = list(range(M)); rnd.shuffle(oo); digs[23] = digits_from_classes(rnd, 23, 1, [[i] for i in oo], 1)
    for q in (17, 19):
        if rnd.random() < 0.08: del digs[q]; del exps[q]
    return digs, exps, 'top' + (':miss ' + mk if mk else '')

def main():
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); fam = sys.argv[3]
    rnd = random.Random(seed * 1000 + {'gen': 1, 'x': 2, 'top': 3, 's11': 4}[fam]); t0 = time.time()
    builder = {'gen': build_gen, 'x': build_x, 'top': build_top, 's11': build_s11}[fam]
    tags = {}; notM = 0
    while time.time() - t0 < secs:
        digs, exps, tag = builder(rnd)
        # keep the number of divisors moderate
        nd = 1
        for p in exps: nd *= exps[p] + 1
        if nd > 1600: continue
        n, B = L.crt_build(digs, exps)
        c = analyse(B, exps, tag)
        if c is None: notM += 1; continue
        tags[tag] = tags.get(tag, 0) + 1
    print('family %s, seed %d, %d s' % (fam, seed, secs))
    print('builder plans not in the setting M (dropped): %d; by tag: %s' % (notM, sorted(tags.items())))
    for k in sorted(stats):
        if k != 'x': print('  %s: %d' % (k, stats[k]))
    print('CHECKS (name: passed, failed):')
    for k in sorted(checks): print('  %s: %d, %d' % (k, checks[k][0], checks[k][1]))
    print('failures in all: %d' % sum(v[1] for v in checks.values()))
    for name, ctx in fails[:12]: print('FAIL', name, json.dumps(ctx))

if __name__ == '__main__':
    main()
