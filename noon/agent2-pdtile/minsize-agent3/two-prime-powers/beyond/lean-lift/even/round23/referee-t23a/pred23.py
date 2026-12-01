# Referee t23a: the sets that the STATEMENTS of T23 (Propositions M1, M2 (a) to (g)) predict, written from the text
# of the statements, and the comparison with the exact sets (ex23.py).  Not from the author's desc23.py (not opened).
import numpy as np, itertools
from math import comb
from ex23 import MS, bad_at, divisors, uni, EMPTY, pats, const, prod, sigsum, subset

M = 23
ALL = list(range(M))

def single_structure(B, p):
    """level i_p, T_p, S_p if B has the single structure at p, else None"""
    for i in range(1, B.k.get(p, 0)+1):
        if len(set(B.cls(p, i-1))) != 1: return None
        cl = {}
        for b, c in enumerate(B.cls(p, i)): cl.setdefault(c, []).append(b)
        if len(cl) == 1: continue
        sizes = sorted(len(v) for v in cl.values())
        if len(cl) == p and sizes[:-1] == [1]*(p-1) and sizes[-1] >= 2:
            T = [v for v in cl.values() if len(v) >= 2][0]
            S = sorted(b for v in cl.values() if len(v) == 1 for b in v)
            return i, sorted(T), S
        return None
    return None

def E_p(S, p):
    out = []
    rest = [b for b in ALL if b not in S]
    for e in (1, -1):
        out.append(prod(const(S, e), [pats(rest, e*p - e*len(S))]))
    return out

def describe(B):
    """returns dict with the predicted sets and the divisors at which the statements say they are bad"""
    D = {}
    st = {p: single_structure(B, p) for p in (3, 5, 7)}
    assert all(st[p] is not None for p in (3, 5, 7)), 'not in the setting M'
    lev = {p: st[p][0] for p in (3, 5, 7)}
    S = {p: st[p][2] for p in (3, 5, 7)}
    assert [len(S[p]) for p in (3, 5, 7)] == [2, 4, 6]
    D['S'] = S; D['lev'] = lev
    claims = []      # (name, codes, divisor as tuple of (p, i))
    notes = []
    # ---- Proposition M1 ----
    E = {}
    for p in (3, 5, 7):
        a, b = E_p(S[p], p)
        E[p] = uni([a, b])
        claims.append(('E_%d' % p, E[p], ((p, lev[p]),)))
    disj = all(not (set(S[p]) & set(S[q])) for p, q in ((3, 5), (3, 7), (5, 7)))
    D['disj'] = disj
    E357 = EMPTY
    if disj:
        K = [b for b in ALL if b not in S[3] and b not in S[5] and b not in S[7]]
        parts = []
        for e3, e5, e7 in itertools.product((1, -1), repeat=3):
            parts.append(prod(const(S[3], e3) | const(S[5], e5) | const(S[7], e7), [pats(K, e3+e5+e7)]))
        E357 = uni(parts)
        claims.append(('E_357', E357, ((3, lev[3]), (5, lev[5]), (7, lev[7]))))
    D['E'] = E; D['E357'] = E357
    D['W'] = uni([E[3], E[5], E[7], E357])
    D['M1sizes'] = (len(E[3]), len(E[5]), len(E[7]), len(E357))
    D['M1disjoint'] = len(D['W']) == len(E[3]) + len(E[5]) + len(E[7]) + len(E357)
    # ---- Proposition M2 ----
    Z = {}; info = {}
    for q in (11, 13, 17, 19, 23):
        ll = B.live_levels(q)
        if not ll:
            Z[q] = EMPTY; info[q] = 'no live level'; continue
        a = ll[0]
        g = B.groups(q, a)
        full = [subs for subs in g.values() if len(subs) == q]
        nonfull = [subs for subs in g.values() if len(subs) < q]
        standard = len(full) == 1 and any(len(v) == 1 for v in full[0].values())
        if q == 23:
            Z[q] = np.array(sorted([const(ALL, 1), const(ALL, -1)]), dtype=np.int32)
            claims.append(('Z_23', Z[q], ((23, a),)))
            info[q] = 'live'
            continue
        if standard:
            G = full[0]
            Sq = sorted(b for v in G.values() if len(v) == 1 for b in v)
            Tp = [sorted(v) for v in G.values() if len(v) >= 2]
            Up = [sorted(v) for subs in nonfull for v in subs.values()]
            pieces = [(t, 1) for t in Tp] + [(u, 0) for u in Up]
            sizesT = sorted((len(t) for t in Tp), reverse=True)
            R = sum(len(u) for u in Up)
            info[q] = 'standard ((%s,1^%d); %d) level %d U %s' % (','.join(map(str, sizesT)), len(Sq), R, a,
                                                                 sorted(len(u) for u in Up))
            sets = []
            for r in range(0, 4):
                for P in itertools.combinations((3, 5, 7), r):
                    # admissible: pairwise disjoint, none meets S^q, each inside one piece
                    ok = True
                    for p, p2 in itertools.combinations(P, 2):
                        if set(S[p]) & set(S[p2]): ok = False
                    where = {}
                    for p in P:
                        if set(S[p]) & set(Sq): ok = False
                        w = [j for j, (pc, _) in enumerate(pieces) if set(S[p]) <= set(pc)]
                        if len(w) != 1: ok = False
                        else: where[p] = w[0]
                    if not ok: continue
                    for v in (1, -1):
                        for es in itertools.product((1, -1), repeat=len(P)):
                            e = dict(zip(P, es))
                            base = const(Sq, v)
                            for p in P: base |= const(S[p], e[p])
                            parts = []; cnt = 1
                            for j, (pc, isT) in enumerate(pieces):
                                inside = [p for p in P if where[p] == j]
                                free = [b for b in pc if not any(b in S[p] for p in inside)]
                                target = (v if isT else 0) + sum(e[p]*p for p in inside) - sum(e[p]*(p-1) for p in inside)
                                # (c): signings of the free elements with sum (v or 0) + sum of e_p
                                assert target == (v if isT else 0) + sum(e[p] for p in inside)
                                parts.append(pats(free, target))
                                k = len(free)
                                cnt *= comb(k, (k+target)//2) if (k+target) % 2 == 0 and abs(target) <= k else 0
                            F = prod(base, parts)
                            assert len(F) == cnt
                            if len(F):
                                assert len(P) in (0, 2), 'a nonempty F with one or three primes'
                                ss = sigsum(F, M)
                                assert (ss == q*v + sum(e[p]*p for p in P)).all()
                                sets.append(F)
                                claims.append(('F_%d(%s;%+d,%s)' % (q, P, v, es), F,
                                               tuple(sorted([(q, a)] + [(p, lev[p]) for p in P]))))
            tot = sum(len(s) for s in sets)
            Zq = uni(sets)
            D.setdefault('d_disjoint', True)
            if len(Zq) != tot: D['d_disjoint'] = False
            X = EMPTY
            if q == 13:
                sz = sorted((len(v) for v in G.values()), reverse=True)
                # (e1)
                if sz == [11] + [1]*12 and R == 0:
                    T13 = Tp[0]
                    if set(S[3]) <= set(T13):
                        nine = [b for b in T13 if b not in S[3]]
                        want = sorted([tuple(sorted(Sq)), tuple(sorted(S[3]))] + [(b,) for b in nine])
                        for b in range(1, B.k.get(11, 0)+1):
                            if len(set(B.cls(11, b-1))) != 1: break
                            cl = {}
                            for x, c in enumerate(B.cls(11, b)): cl.setdefault(c, []).append(x)
                            if sorted(tuple(sorted(v)) for v in cl.values()) == want:
                                X = np.array(sorted([const(Sq + S[3], 1) | const(nine, -1), const(Sq + S[3], -1) | const(nine, 1)]), dtype=np.int32)
                                claims.append(('X_13(e1)', X, ((3, lev[3]), (11, b), (13, a))))
                                notes.append('e1')
                                assert B.live_levels(11)[0] == b
                # (e2)
                if sz == [10, 2] + [1]*11 and R == 0:
                    T2 = [t for t in Tp if len(t) == 2][0]; T10 = [t for t in Tp if len(t) == 10][0]
                    if sorted(T2) == sorted(S[3]):
                        want = sorted([tuple(sorted(Sq + S[3]))] + [(b,) for b in T10])
                        for b in range(1, B.k.get(11, 0)+1):
                            if len(set(B.cls(11, b-1))) != 1: break
                            cl = {}
                            for x, c in enumerate(B.cls(11, b)): cl.setdefault(c, []).append(x)
                            if sorted(tuple(sorted(v)) for v in cl.values()) == want:
                                oth = [x for x in ALL if x not in Sq]
                                X = np.array(sorted([const(Sq, 1), const(oth, 1)]), dtype=np.int32)
                                claims.append(('X_13(e2)', X, ((3, lev[3]), (11, b), (13, a))))
                                notes.append('e2')
                                assert B.live_levels(11)[0] == b
            D.setdefault('Zo', {})[q] = Zq
            D.setdefault('X', {})[q] = X
            Z[q] = uni([Zq, X])
        else:
            assert q == 11
            # the four ways
            fs = sorted([sorted((len(v) for v in f.values()), reverse=True) for f in full])
            out = sum(len(v) for subs in nonfull for v in subs.values())
            way = None
            if fs == [[1]*11, [1]*11] and out == 1: way = 'two (1^11) and one outside'
            if fs == sorted([[2]+[1]*10, [1]*11]) and out == 0: way = '(2,1^10),(1^11)'
            if fs == [[2]*11] and out == 1: way = '(2^11) and one outside'
            if fs == [[3]+[2]*10] and out == 0: way = '(3,2^10)'
            assert way is not None, 'a fifth non-standard way: %s out %d' % (fs, out)
            info[q] = 'not standard: ' + way + ' level %d' % a
            Z[q] = EMPTY
            if way == '(2,1^10),(1^11)':
                G1 = [f for f in full if any(len(v) == 2 for v in f.values())][0]
                G2 = [f for f in full if f is not G1][0]
                T = [v for v in G1.values() if len(v) == 2][0]
                if sorted(T) == sorted(S[3]):
                    ten = [b for v in G1.values() if len(v) == 1 for b in v]
                    g2 = [b for v in G2.values() for b in v]
                    arr = []
                    for v1 in (1, -1):
                        for v2 in (1, -1):
                            arr.append(const(S[3], -v1) | const(ten, v1) | const(g2, v2))
                    Z[q] = np.array(sorted(arr), dtype=np.int32)
                    claims.append(('Z_11(f1)', Z[q], ((3, lev[3]), (11, a))))
                    notes.append('f1')
                    # two of them in E_3, the two others S_3 against the rest
                    s3 = np.array(sorted([const(S[3], 1), const([b for b in ALL if b not in S[3]], 1)]), dtype=np.int32)
                    assert len(np.intersect1d(Z[q], E[3])) == 2 and len(np.intersect1d(Z[q], s3)) == 2
            if way == '(3,2^10)':
                G = full[0]
                T0 = [v for v in G.values() if len(v) == 3][0]
                if set(S[3]) <= set(T0):
                    twos = [v for v in G.values() if len(v) == 2]
                    parts = [pats(t, 0) for t in twos]
                    A1 = uni([prod(const(T0, 1), parts), prod(const(T0, -1), parts)])
                    assert len(A1) == 2048
                    assert len(np.intersect1d(A1, E[3])) == 2048
                    s3 = np.array(sorted([const(S[3], 1), const([b for b in ALL if b not in S[3]], 1)]), dtype=np.int32)
                    Z[q] = uni([A1, s3])
                    claims.append(('Z_11(f2)', Z[q], ((3, lev[3]), (11, a))))
                    notes.append('f2')
    D['Z'] = Z; D['info'] = info; D['claims'] = claims; D['notes'] = notes
    D['Bad'] = uni([D['W']] + [Z[q] for q in Z])
    return D

def exact(B):
    """exact sets from the definition: per divisor, W, Z_q, Bad; and the checks on live levels"""
    live = {p: B.live_levels(p) for p in B.k}
    per = {}
    Wl = []; Zl = {q: [] for q in (11, 13, 17, 19, 23)}; alll = []
    above = []   # divisors with the exponent of q >= 11 a live level above a_q: nonempty exact sets
    nonlive_above = 0; NL = []; two11 = []; few11 = []
    for dexp in divisors(B):
        if not dexp: continue
        s = bad_at(B, list(reversed(dexp)))
        if len(s) == 0: continue
        per[dexp] = s
        alll.append(s)
        ps = [p for p, i in dexp]
        if max(ps) <= 7: Wl.append(s)
        all_live = all(i in live[p] for p, i in dexp)
        if all_live and max(ps) >= 11: Zl[max(ps)].append(s)
        n11 = sum(1 for p in ps if p >= 11)
        if n11 >= 2 and all_live: two11.append(s)      # second look: K23's (X1')
        if n11 <= 1: few11.append(s)                   # second look: K23's (X5)
        for p, i in dexp:
            if p >= 11 and live[p] and i > live[p][0]:
                if i in live[p]: above.append((dexp, len(s)))
                else:
                    nonlive_above += 1; NL.append(s)
    return dict(per=per, W=uni(Wl), Z={q: uni(v) for q, v in Zl.items()}, Bad=uni(alll), above=above,
                nonlive_above=nonlive_above, ndiv=len(per), NL=uni(NL), two11=uni(two11), few11=uni(few11))

def compare2(B):
    """compare, and beside it: K23's (X3), (X4), the remark of its (A3), and the sums; kept apart from T23's clauses"""
    D, X, fails = compare(B)
    other = []; ex = {}
    S = D['S']
    Xs = D.get('X', {}).get(13, EMPTY)
    if len(Xs):
        kind = 'e1' if 'e1' in D['notes'] else 'e2'
        ss = sorted(sigsum(Xs, M).tolist())
        if ss != ([-5, 5] if kind == 'e1' else [-1, 1]): fails.append('(e): sums %s' % ss)
        # K23 (X3): disjoint from Z_13^0 and from the exact Z_11, Z_17, Z_19, Z_23
        if len(np.intersect1d(Xs, D['Zo'][13])): other.append('K23 (X3): X meets Z_13^0')
        for q in (11, 17, 19, 23):
            if len(np.intersect1d(Xs, X['Z'][q])): other.append('K23 (X3): X meets Z_%d' % q)
        # K23 (X4)
        inW = len(np.intersect1d(Xs, X['W']))
        info13 = B.groups(13, B.live_levels(13)[0])
        G = [g for g in info13.values() if len(g) == 13][0]
        S13 = set(b for v in G.values() if len(v) == 1 for b in v)
        a11 = B.live_levels(11)[0]
        G11 = [g for g in B.groups(11, a11).values() if len(g) == 11][0]
        S11 = set(b for v in G11.values() if len(v) == 1 for b in v)
        triple = D['disj'] and set(S[5]) <= S11 and set(S[7]) <= S13
        if kind == 'e2': rule = triple
        else: rule = (set(S[5]) <= (S13 | set(S[3]))) or triple
        if inW not in (0, 2) or (inW == 2) != rule: other.append('K23 (X4): X in W %d, rule %s' % (inW, rule))
        ex['X in W'] = inW == 2
        ex['X kind'] = kind
    # the signings "S_3 against the rest" of (f): sums
    if 'f1' in D['notes'] or 'f2' in D['notes']:
        z = D['Z'][11]
        out = np.setdiff1d(z, X['W'])
        if sorted(sigsum(out, M).tolist()) != [-19, 19]: fails.append('(f): the signings outside W %s' % sigsum(out, M).tolist())
    # K23's form: Z_q^0 := the signings bad at q^(a_q) D(P) for some P; Z_q = Z_q^0 (q = 11, 17, 19, 23), Z_13 = Z_13^0 + X;
    # and T23's union of the admissible F_q is K23's Z_q^0 at a standard level
    lev = D['lev']
    for q in (11, 13, 17, 19, 23):
        ll = B.live_levels(q)
        if not ll: continue
        z0 = []
        for r in range(4):
            for P in itertools.combinations((3, 5, 7), r):
                z0.append(X['per'].get(tuple(sorted([(q, ll[0])] + [(p, lev[p]) for p in P])), EMPTY))
        z0 = uni(z0)
        want = uni([z0, Xs]) if q == 13 else z0
        if not np.array_equal(want, X['Z'][q]): other.append('K23 M2 (b): Z_%d is not Z_%d^0%s' % (q, q, ' + X' if q == 13 else ''))
        if q in D.get('Zo', {}) and not np.array_equal(D['Zo'][q], z0): other.append('T23 union of F_%d is not K23 Z_%d^0' % (q, q))
        ex['Z0 compared'] = True
    # exponents of q >= 11 above a_q that are NOT live (K23's remark in (A3); T21's Remark S0 at twenty-three)
    nl = X['NL']
    ex['NL'] = len(nl)
    if len(nl):
        ok = False
        if 'f2' in D['notes']:
            z = D['Z'][11]
            first = np.intersect1d(z, D['E'][3])     # the 2048 signings of (f2) that lie in E_3
            ok = len(first) == 2048 and subset(nl, first)
            ex['NL all 2048'] = len(nl) == 2048
        if not ok: other.append('a signing bad at a non-live exponent above a_q outside the 2048 signings of (f2): %d, %s' % (len(nl), D['info'].get(11)))
    return D, X, fails, other, ex

def compare(B, verbose=False):
    D = describe(B); X = exact(B)
    fails = []
    if not np.array_equal(D['W'], X['W']): fails.append('M1: W exact %d predicted %d' % (len(X['W']), len(D['W'])))
    if D['M1sizes'][:3] != (705432, 184756, 48620) or D['M1sizes'][3] != (3432 if D['disj'] else 0): fails.append('M1 sizes %s' % (D['M1sizes'],))
    if not D['M1disjoint']: fails.append('M1: the four sets are not pairwise disjoint')
    if len(D['W']) != 938808 + (3432 if D['disj'] else 0): fails.append('M1: |W|')
    for q in (11, 13, 17, 19, 23):
        if not np.array_equal(D['Z'][q], X['Z'][q]):
            a = np.setdiff1d(X['Z'][q], D['Z'][q]); b = np.setdiff1d(D['Z'][q], X['Z'][q])
            fails.append('M2: Z_%d exact %d predicted %d; exact not predicted %d %s; predicted not exact %d %s (%s)' % (
                q, len(X['Z'][q]), len(D['Z'][q]), len(a), a[:4].tolist(), len(b), b[:4].tolist(), D['info'][q]))
    if not np.array_equal(D['Bad'], X['Bad']): fails.append('(a): Bad exact %d predicted %d' % (len(X['Bad']), len(D['Bad'])))
    if X['above']: fails.append('(a) second sentence: bad at a live level above a_q: %s' % (X['above'][:3],))
    if D.get('d_disjoint') is False: fails.append('(d): admissible sets of one q not disjoint')
    for name, codes, dexp in D['claims']:
        got = X['per'].get(tuple(sorted(dexp)), EMPTY)
        if not subset(codes, got): fails.append('"bad at" claim fails: %s at %s' % (name, dexp))
    return D, X, fails


def compare3(B):
    """second look: compare2, and K23's (X1') and (X5) held against T23's X_13 and the exact sets"""
    D, X, fails, other, ex = compare2(B)
    Xs = D.get('X', {}).get(13, EMPTY)
    # (X1'): a signing bad at a divisor with all levels live and at least two primes from 11 on lies in X(B);
    # in the two configurations these signings are exactly the two of X(B)
    if not np.array_equal(X['two11'], Xs):
        other.append("K23 (X1'): bad at a live divisor with two primes from 11 on: %d signings, X_13 has %d" % (len(X['two11']), len(Xs)))
    if len(X['two11']): ex['two11'] = True
    # (X5): outside the cases of (X4) the two signings are bad at no divisor with fewer than two primes from 11 on
    if len(Xs):
        inW = len(np.intersect1d(Xs, X['W'])); inFew = len(np.intersect1d(Xs, X['few11']))
        if inW == 0 and inFew: other.append('K23 (X5): X outside W, but bad at a divisor with fewer than two primes from 11 on')
        if inW == 2 and inFew != 2: other.append('X in W but not in the union over the divisors with fewer than two primes')
        ex['X5 tested'] = inW == 0
    return D, X, fails, other, ex
