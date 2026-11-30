# Referee's tests of the crude part (Lemmas L21, B21, D21, S21, Tools A and B, Rule R7, the case bounds)
# against exact counts.  usage: rc_test.py SEED SECONDS FAMILIES(comma list or 'all')
import sys, time, random
import numpy as np
from math import comb
import rc_count as C
import rc_tables as T

M = 21
FAILS = []
STAT = {}
LAST = {}   # second look: values of the last multiset checked, for programs that call check()


def fail(msg, B, fac):
    FAILS.append((msg, list(B), dict(fac)))
    print("FAILURE:", msg, "| modulus", fac, "| multiset", list(B), flush=True)


def mx(key, val):
    if key not in STAT or val > STAT[key]:
        STAT[key] = val


def cnt(key):
    STAT[key] = STAT.get(key, 0) + 1


# ---------------- generators ----------------
def build(p, a, S, plan, rng, res):
    """plan: None (random), 'same', ('split', [(size, subplan), ...]), ('skip', subplan)"""
    def rec(S, level, base, plan):
        if level > a or plan == 'same' or len(S) == 0:
            for i in S:
                res[i] = base
            return
        if isinstance(plan, tuple) and plan[0] == 'skip':
            rec(S, level + 1, base + rng.randrange(p) * p ** (level - 1), plan[1])
            return
        if isinstance(plan, tuple) and plan[0] == 'split':
            digs = rng.sample(range(p), len(plan[1]))
            pos = 0
            for (size, sub), dg in zip(plan[1], digs):
                rec(S[pos:pos + size], level + 1, base + dg * p ** (level - 1), sub)
                pos += size
            assert pos == len(S), (plan, len(S))
            return
        # random
        mode = rng.choice(['same', 'same', 'heavy', 'heavy', 'full', 'unif', 'few', 'pairs'])
        S = list(S)
        rng.shuffle(S)
        k = len(S)
        if mode == 'same' or k == 1:
            classes = [S]
        elif mode == 'heavy' and k >= p:
            classes = [[x] for x in S[:p - 1]] + [S[p - 1:]]
        elif mode == 'full' and k >= p:
            cuts = sorted(rng.sample(range(1, k), p - 1))
            classes = [S[i:j] for i, j in zip([0] + cuts, cuts + [k])]
        elif mode == 'pairs':
            classes = [S[i:i + 2] for i in range(0, min(k, 2 * (p - 1)), 2)]
            if k > 2 * (p - 1):
                classes.append(S[2 * (p - 1):])
        elif mode == 'few':
            kk = rng.choice([2, 3])
            classes = [[] for _ in range(kk)]
            for x in S:
                classes[rng.randrange(kk)].append(x)
            classes = [c for c in classes if c]
        else:
            classes = {}
            for x in S:
                classes.setdefault(rng.randrange(p), []).append(x)
            classes = list(classes.values())
        digs = rng.sample(range(p), len(classes))
        for c, dg in zip(classes, digs):
            rec(c, level + 1, base + dg * p ** (level - 1), None)
    rec(list(S), 1, 0, plan)


def crt(resd, fac):
    n = C.dval(fac)
    out = []
    for i in range(M):
        x = 0
        for p, a in fac.items():
            q = p ** a
            nq = n // q
            x += resd[p][i] * nq * pow(nq, -1, q)
        out.append(x % n)
    return out


def singles(k):
    return [(1, 'same')] * k


def plan_single(p, big):
    return ('split', [(big, None)] + singles(p - 1))


def make(family, rng):
    fac = {}
    plans = {}
    order = {}
    if family == 'random':
        fac = {3: rng.choice([1, 1, 2, 3]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 2])}
        for q in (11, 13, 17, 19):
            if rng.random() < 0.3:
                fac[q] = 1
        if rng.random() < 0.15:
            fac[11] = 2
    elif family == 'main3':
        fac = {3: rng.choice([1, 1, 2]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 2])}
        for q in (11, 13, 17, 19):
            if rng.random() < 0.45:
                fac[q] = 1
        p3 = ('split', [(19, rng.choice([None, 'same', 'same'])), (1, 'same'), (1, 'same')])
        plans[3] = p3 if rng.random() < 0.7 or fac[3] == 1 else ('skip', p3)
        plans[5] = rng.choice([plan_single(5, 17), plan_single(5, 17), plan_single(5, 17),
                               ('split', [(15, None), (3, None)] + singles(3)),
                               ('split', [(13, None), (5, None)] + singles(3)),
                               ('split', [(16, None), (2, None)] + singles(3)),
                               ('split', [(15, None), (1, 'same'), (1, 'same'), (1, 'same'), (1, 'same'), ]) if False else None,
                               None])
        plans[7] = rng.choice([plan_single(7, 15), ('split', [(13, None), (3, None)] + singles(5)),
                               ('split', [(13, None), (3, None)] + singles(5)),
                               ('split', [(11, None), (5, None)] + singles(5)),
                               ('split', [(9, None), (7, None)] + singles(5)),
                               ('split', [(11, None), (3, None), (3, None)] + singles(4)), None])
        for q, big in ((11, 11), (13, 9), (17, 5), (19, 3)):
            if q in fac:
                plans[q] = plan_single(q, big) if rng.random() < 0.7 else None
    elif family == 'second7':
        fac = {7: 3, 5: rng.choice([1, 1, 2])}
        if rng.random() < 0.5:
            fac[3] = 1
        pair = lambda: rng.choice(['same', 'same', 'same', None])
        full7 = ('split', singles(7))
        v = rng.choice(['9', '9', '74', '74', '72', '72', '27', '27', '83', '733', '72x', 'chain', '9b', '10'])
        if v == '9':
            k9 = rng.choice([('split', [(3, 'same')] + singles(6)), ('split', [(3, 'same')] + singles(6)),
                             ('split', [(2, 'same'), (2, 'same')] + singles(5)),
                             ('split', [(7, full7), (2, 'same')]), ('split', [(7, full7), (2, 'same')]),
                             ('split', [(8, ('split', [(2, 'same')] + singles(6))), (1, 'same')]),
                             ('skip', ('split', [(3, 'same')] + singles(6)))])
            plans[7] = ('split', [(9, k9)] + [(2, pair()) for _ in range(6)])
        elif v == '9b':
            plans[7] = ('split', [(9, None)] + [(2, pair()) for _ in range(6)])
        elif v == '74':
            four = rng.choice(['same', 'same', ('split', [(2, 'same'), (2, 'same')]), ('skip', ('split', [(2, 'same'), (2, 'same')])), None])
            k7 = rng.choice([full7, full7, ('skip', full7)])
            plans[7] = ('split', [(7, k7), (4, four)] + [(2, pair()) for _ in range(5)])
        elif v == '72':
            plans[7] = ('split', [(19, ('split', [(7, full7)] + [(2, pair()) for _ in range(6)])), (2, 'same')])
        elif v == '72x':
            plans[7] = ('split', [(19, ('split', [(7, full7)] + [(2, pair()) for _ in range(6)])), (1, 'same'), (1, 'same')])
        elif v == '27':
            k7 = rng.choice([('skip', full7), ('skip', full7), ('skip', None)])
            plans[7] = ('split', [(14, ('split', [(2, pair()) for _ in range(7)])), (7, k7)])
        elif v == '83':
            plans[7] = ('split', [(8, None), (3, None)] + [(2, pair()) for _ in range(5)])
        elif v == '733':
            plans[7] = ('split', [(7, full7), (3, None), (3, None)] + [(2, pair()) for _ in range(4)])
        elif v == '10':
            plans[7] = ('split', [(20, ('split', [(8, None)] + [(2, pair()) for _ in range(6)])), (1, 'same')])
        else:
            plans[7] = ('split', [(15, ('split', [(9, ('split', [(3, None)] + singles(6)))] + singles(6)))] + singles(6))
        plans[5] = rng.choice(['same', 'same', None, None, ('split', [(11, 'same'), (10, 'same')])])
    elif family == 'nosingle7':
        fac = {7: rng.choice([1, 2]), 5: rng.choice([1, 2, 2])}
        if rng.random() < 0.5:
            fac[3] = 1
        if rng.random() < 0.6:
            sz = rng.choice([s for s in T.parts(21, 7, 2)])
            sub = lambda s: rng.choice(['same', 'same', None])
            plans[7] = ('split', [(s, sub(s)) for s in sz])
        else:
            fac[7] = 2
            v = rng.choice(['2717', '27s', '542', '4432', '3^6+2'])
            if v == '2717':
                plans[7] = ('split', [(14, ('split', [(2, 'same')] * 7)), (7, ('split', singles(7)))])
            elif v == '27s':
                plans[7] = ('split', [(14, ('split', [(2, 'same')] * 7)), (7, None)])
            elif v == '542':
                plans[7] = ('split', [(19, ('split', [(5, 'same'), (4, 'same')] + [(2, 'same')] * 5)), (2, 'same')])
            elif v == '4432':
                plans[7] = ('split', [(19, ('split', [(4, 'same'), (4, 'same'), (3, 'same')] + [(2, 'same')] * 4)), (2, 'same')])
            else:
                plans[7] = ('split', [(20, ('split', [(3, 'same')] * 6 + [(2, 'same')])), (1, 'same')])
        plans[5] = rng.choice(['same', 'same', None, None, None, ('split', [(11, 'same'), (10, 'same')])])
    elif family == 'topsplit':
        fac = {3: rng.choice([1, 2, 3]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 2])}
        for q in (11, 13):
            if rng.random() < 0.3:
                fac[q] = 1
        sp = rng.choice([(15, 3, 3), (15, 3, 3), (13, 5, 3), (11, 7, 3), (9, 9, 3), (17, 3, 1), (17, 3, 1), (11, 5, 5),
                         (7, 7, 7), (19, 2), (18, 3), (16, 5), (17, 2, 2), (15, 5, 1), (9, 7, 5), (20, 1), (18, 2, 1)])
        p3 = ('split', [(s, rng.choice(['same', 'same', None])) for s in sp])
        plans[3] = p3 if fac[3] == 1 or rng.random() < 0.6 else ('skip', p3)
        plans[5] = rng.choice([plan_single(5, 17), plan_single(5, 17), ('split', [(15, None), (3, None)] + singles(3)), None, 'same'])
        plans[7] = rng.choice([plan_single(7, 15), plan_single(7, 15), ('split', [(13, None), (3, None)] + singles(5)), None, 'same'])
        for q, big in ((11, 11), (13, 9)):
            if q in fac:
                plans[q] = plan_single(q, big) if rng.random() < 0.7 else None
    elif family == 'eleven2':
        fac = {11: 2, 5: 1, 7: 1}
        if rng.random() < 0.5:
            fac[3] = 1
        v = rng.choice([0, 1, 2])
        if v == 0:
            plans[11] = ('split', [(11, ('split', singles(11)))] + singles(10))
        elif v == 1:
            plans[11] = ('split', [(11, ('split', singles(11)))] + [(2, 'same')] * 5)
        else:
            plans[11] = ('split', [(2, 'same')] * 10 + [(1, 'same')])
        plans[5] = rng.choice(['same', None, plan_single(5, 17)])
        plans[7] = rng.choice(['same', None, plan_single(7, 15)])
    elif family == 'c1':
        # one subclass of two at a full group of 7 without a single element: (4,3^5,2), 5-residues chosen so that signings exist
        fac = {7: 1, 5: 1}
        if rng.random() < 0.4:
            fac[3] = 1
        e = rng.randrange(5)
        r5 = [0, 1, e, e] + [2, 3, 4] * 5 + [0, 1]
        if rng.random() < 0.3:
            r5[rng.randrange(21)] = rng.randrange(5)
        u, sh = rng.choice([1, 2, 3, 4]), rng.randrange(5)
        r7 = [0] * 4 + [1] * 3 + [2] * 3 + [3] * 3 + [4] * 3 + [5] * 3 + [6] * 2
        resd = {5: {i: (u * r5[i] + sh) % 5 for i in range(M)}, 7: {i: r7[i] for i in range(M)}}
        if 3 in fac:
            res = {}
            build(3, 1, list(range(M)), None, rng, res)
            resd[3] = res
        return crt(resd, fac), fac
    else:
        raise ValueError(family)
    resd = {}
    for p, a in fac.items():
        S = list(range(M))
        rng.shuffle(S)
        res = {}
        build(p, a, S, plans.get(p), rng, res)
        resd[p] = res
    return crt(resd, fac), fac


# ---------------- the checks ----------------
def sizes_of(g):
    return tuple(sorted((len(c) for c in g.values()), reverse=True))


def check(B, fac, family):
    LAST.clear()
    cn = C.Counter(B, fac)
    ds = C.divisors(fac)
    E = np.zeros(0, dtype=np.int64)
    Bad = cn.union(ds)
    count = 2 * len(Bad)
    mx('count', count)
    mx('count/' + family, count)
    if count > 248462:
        fail("REFUTATION: count %d above 248462" % count, B, fac)
    live = {p: C.live_levels(B, p, a) for p, a in fac.items()}
    p3 = [d for d in ds if 3 not in d]
    N = cn.union(p3)
    if 2 * len(N) > 62838:
        fail("|N| = %d above 62838" % (2 * len(N)), B, fac)
    mx('|N|', 2 * len(N))

    def alllive(d):
        return all(d[p] in live[p] for p in d)
    Nq = {}
    for q in (5, 7, 11, 13, 17, 19):
        Nq[q] = cn.union([d for d in p3 if d and max(d) == q and alllive(d)])
        mx('|N_%d|' % q, 2 * len(Nq[q]))
    allq = np.unique(np.concatenate(list(Nq.values()))) if Nq else E
    LAST['N7'] = 2 * len(Nq[7])
    LAST['count'] = count
    if not np.array_equal(allq, N):
        fail("N is not the union of the N_q", B, fac)
    for q, bd in ((5, 48620), (7, 13006), (11, 932), (13, 254), (17, 20), (19, 6)):
        if 2 * len(Nq[q]) > bd:
            fail("|N_%d| = %d above %d" % (q, 2 * len(Nq[q]), bd), B, fac)
    # (B5)
    heavy5 = C.single_structure(B, 5, fac.get(5, 0)) if 5 in fac else None
    heavy7 = C.single_structure(B, 7, fac.get(7, 0)) if 7 in fac else None
    if 5 in fac:
        nonempty = 0
        for i in range(1, fac[5] + 1):
            pure = cn.bad_at({5: i})
            g = C.level_groups(B, 5, i)
            full = [sizes_of(x) for x in g.values() if len(x) == 5]
            R = sum(sum(len(c) for c in x.values()) for x in g.values() if len(x) != 5)
            if not full:
                if len(pure):
                    fail("Pure_%d not empty at a level that is not live" % i, B, fac)
                continue
            bd = 1
            for s in full:
                bd *= T.groupsum5(s)
            bd *= comb(R, R // 2) if R % 2 == 0 else 0
            if 2 * len(pure) > bd:
                fail("Tool A: Pure_%d has %d, bound %d" % (i, 2 * len(pure), bd), B, fac)
            if len(pure):
                nonempty += 1
                if bd:
                    mx('Tool A ratio x1000', 2000 * len(pure) // bd)
        if nonempty > 1:
            fail("(B5): two levels of 5 with signings", B, fac)
        if nonempty > 1 or (len(live[5]) > 1):
            cnt('two live levels of 5')
        if heavy5:
            if 2 * len(Nq[5]) != 48620 or not np.array_equal(Nq[5], cn.bad_at({5: heavy5})):
                fail("(B5) heavy: N_5 is not Pure_i with 48620", B, fac)
        else:
            mx('|N_5| not heavy', 2 * len(Nq[5]))
            if 2 * len(Nq[5]) > 38610:
                fail("(B5): not heavy at 5 and |N_5| = %d" % (2 * len(Nq[5])), B, fac)
    # (B7), Tool B, Rule R7, Lemma L21
    if 7 in fac and live[7]:
        l = live[7][0]
        a5 = fac.get(5, 0)
        first = cn.union([({7: l, 5: k} if k else {7: l}) for k in range(a5 + 1)])
        g = C.level_groups(B, 7, l)
        fulls = [sizes_of(x) for x in g.values() if len(x) == 7]
        others = [len(c) for x in g.values() if len(x) != 7 for c in x.values()]
        bd = 1
        for s in fulls:
            bd *= T.f7(s)
        for u in others:
            bd *= T.w5(u)
        if 2 * len(first) > bd:
            fail("Tool B / Rule R7 at the first live level of 7: %d signings, bound %d, full groups %s, others %s" % (2 * len(first), bd, fulls, others), B, fac)
        if any(min(s) >= 2 for s in fulls):
            cnt('7: full group without single element')
            mx('7 no single: signings', 2 * len(first))
            if bd:
                mx('7 no single: ratio x1000', 2000 * len(first) // bd)
            if any(s == (3,) * 7 for s in fulls):
                mx('7 (3^7): signings', 2 * len(first))
            if any(sum(1 for r in s if r == 2) == 1 for s in fulls if min(s) >= 2):
                cnt('7: no single, c = 1')
                mx('7 no single c=1: signings', 2 * len(first))
            if len(fulls) == 2:
                cnt('7: (2^7) beside (1^7)')
                mx('7 (2^7)+(1^7): signings', 2 * len(first))
        struct = (fulls[0], M - sum(fulls[0])) if len(fulls) == 1 else None
        LAST['struct7'] = struct
        LAST['first7'] = 2 * len(first)
        contributing = 0
        Lp = E
        for lp in live[7][1:]:
            x = cn.union([({7: lp, 5: k} if k else {7: lp}) for k in range(a5 + 1)])
            if len(x):
                contributing += 1
            Lp = np.union1d(Lp, x)
        if len(live[7]) > 1:
            cnt('7: further live level')
        if len(Lp):
            cnt('7: further level with signings')
            mx("|L'|", 2 * len(Lp))
            if struct not in T.L21:
                fail("Lemma L21: L' not empty in structure %s" % (struct,), B, fac)
            else:
                mx("|L'| at %s" % (struct,), 2 * len(Lp))
                if 2 * len(Lp) > T.L21[struct]:
                    fail("Lemma L21: |L'| = %d above %d in %s" % (2 * len(Lp), T.L21[struct], struct), B, fac)
                outside = [len(x) for x in g.values() if len(x) != 7]
                if struct[1] and (len(outside) != 1 or outside[0] != 1):
                    fail("Lemma L21: the elements outside the group are not one class", B, fac)
            if contributing > 1:
                fail("Lemma L21: two further levels with signings", B, fac)
        if not heavy7:
            mx('|N_7| not heavy', 2 * len(Nq[7]))
            if 2 * len(Nq[7]) > 10398:
                fail("(B7): not heavy at 7 and |N_7| = %d" % (2 * len(Nq[7])), B, fac)
    # (B11) .. (B19)
    for q in (11, 13, 17, 19):
        if q in fac and live[q]:
            aq = live[q][0]
            g = C.level_groups(B, q, aq)
            fulls = [sizes_of(x) for x in g.values() if len(x) == q]
            others = [len(c) for x in g.values() if len(x) != q for c in x.values()]
            if len(fulls) != 1 or min(fulls[0]) != 1:
                fail("level of %d: not one full group with a single element" % q, B, fac)
            bd = 2
            for r in fulls[0]:
                if r >= 2:
                    bd *= T.nN(r)
            for u in others:
                bd *= T.NB[u]
            if 2 * len(Nq[q]) > bd:
                fail("Tool B at %d: |N_%d| = %d, bound %d" % (q, q, 2 * len(Nq[q]), bd), B, fac)
            if len(live[q]) > 1:
                cnt('second live level of %d' % q)
                hi = cn.union([d for d in ds if d.get(q, 0) > aq and d[q] in live[q]])
                if len(hi):
                    fail("(B11): signings at a higher live level of %d" % q, B, fac)
    # the 3-tree
    j0, cls = C.split3(B, fac.get(3, 0)) if 3 in fac else (None, [list(range(M))])
    sp = tuple(len(c) for c in cls)
    LAST['split'] = sp
    LAST['heavy5'] = heavy5
    LAST['heavy7'] = heavy7
    if sp == (19, 1, 1):
        cnt('3-split (19,1,1)')
        X = cn.bad_at({3: j0})
        if 2 * len(X) != 184756:
            fail("|X| = %d" % (2 * len(X)), B, fac)
        Y = np.setdiff1d(cn.union([{**d, 3: j0} for d in p3 if d]), X)
        if not np.array_equal(np.union1d(np.union1d(X, N), Y), Bad):
            fail("Lemma D21: Bad is not X u N u Y", B, fac)
        Cc, u1, u2 = cls[0], cls[1][0], cls[2][0]
        Dm = [B[i] for i in Cc] + [B[u1]]
        cd = C.Counter(Dm, fac)
        dlive = {p: C.live_levels(Dm, p, a) for p, a in fac.items()}
        ND = cd.union(p3)
        NpD = ND[~cd.sum0(ND)] if len(ND) else ND
        mx("|N'(D)|", 2 * len(NpD))
        LAST['NpD'] = 2 * len(NpD)
        if 2 * len(NpD) > 2178:
            fail("Lemma N20 as used: |N'(D)| = %d" % (2 * len(NpD)), B, fac)
        # the map
        if len(Y):
            S = cn.signs(Y)
            if not np.all(S[:, u1] == S[:, u2]):
                fail("Lemma D21: a signing of Y with different signs on the single elements", B, fac)
            img = np.concatenate([S[:, Cc], -S[:, [u1]]], axis=1)
            img = img * img[:, [0]]
            idx = (((1 - img[:, 1:]) // 2).astype(np.int64) << np.arange(19)[None, :]).sum(axis=1)
            if len(np.unique(idx)) != len(idx) and False:
                pass
            if not np.all(np.isin(idx, NpD)):
                fail("Lemma D21: the image of Y is not inside N'(D)", B, fac)
            # one-to-one up to the common sign: images of eps and of -eps are negatives; on the half representation distinct
            if len(np.unique(idx)) != len(idx):
                fail("Lemma D21: the map is not one-to-one", B, fac)
        mx('|Y|', 2 * len(Y))
        if count > 184756 + 2 * len(N) + 2 * len(NpD):
            fail("Lemma D21: the inequality", B, fac)

        def dalllive(d):
            return all(d[p] in dlive[p] for p in d)
        NqD = {q: cd.union([d for d in p3 if d and max(d) == q and dalllive(d)]) for q in (5, 7, 11, 13, 17, 19)}
        un = np.unique(np.concatenate(list(NqD.values())))
        if not np.all(np.isin(NpD, un)):
            fail("Lemma C20 as used: N'(D) not inside the union of the N_q(D)", B, fac)
        n7 = NqD[7][~cd.sum0(NqD[7])] if len(NqD[7]) else NqD[7]
        LAST['N7D'] = 2 * len(NqD[7])
        for nm, val, bd in (("N_7(D) outside sum 0", 2 * len(n7), 932), ("N_11(D)", 2 * len(NqD[11]), 92),
                            ("N_13(D)", 2 * len(NqD[13]), 26), ("N_17(D)", 2 * len(NqD[17]), 2), ("N_19(D)", 2 * len(NqD[19]), 0)):
            mx('|%s|' % nm, val)
            if val > bd:
                fail("Lemma C20 as used: |%s| = %d above %d" % (nm, val, bd), B, fac)
        if heavy5:
            if len(NqD[5]):
                fail("(E5): N_5(D) not empty", B, fac)
            mx("|N'(D)| heavy at 5", 2 * len(NpD))
            if 2 * len(NpD) > 1052:
                fail("(E5): |N'(D)| = %d above 1052" % (2 * len(NpD)), B, fac)
        if not heavy5:
            cnt('case 2 (not heavy at 5)')
            mx('count case 2', count)
            if count > 239762:
                fail("Theorem 1, second case: %d" % count, B, fac)
        elif not heavy7:
            cnt('case 3 (heavy at 5, not at 7)')
            mx('count case 3', count)
            if count > 246038:
                fail("Theorem 1, third case: %d" % count, B, fac)
        else:
            cnt('setting M')
            mx('count setting M', count)
    else:
        cnt('other first split')
        cnt('split ' + str(sp))
        II, IIIb = T.row(sp, 62838)
        rowv = 62838 + II + IIIb
        mx('count other split', count)
        key = 'least distance to the row'
        if key not in STAT or rowv - count < STAT[key][0]:
            STAT[key] = (rowv - count, sp, count)
        if count > rowv:
            fail("Lemma S21: split %s count %d above the row %d" % (sp, count, rowv), B, fac)
        if j0 is not None:
            a3 = fac[3]
            IIs = cn.union([{**d, 3: j0} for d in p3])
            IIIs = cn.union([{**d, 3: j} for d in p3 for j in range(j0 + 1, a3 + 1)])
            if not np.array_equal(np.union1d(np.union1d(N, IIs), IIIs), Bad):
                fail("Lemma T as used: Bad is not N u II u III", B, fac)
            if len(sp) == 2:
                if len(np.setdiff1d(IIs, N)):
                    fail("Lemma S21: two classes and II not inside N", B, fac)
            else:
                if 2 * len(IIs) > II:
                    fail("Lemma S21: split %s |II| = %d above %d" % (sp, 2 * len(IIs), II), B, fac)
                if II:
                    k2 = 'II ratio x1000 %s' % (sp,)
                    mx(k2, 2000 * len(IIs) // II)
            if 2 * len(IIIs) > IIIb:
                fail("Lemma S21: split %s |III| = %d above %d" % (sp, 2 * len(IIIs), IIIb), B, fac)
            mx('|III| ' + str(sp), 2 * len(IIIs))
        else:
            if not np.array_equal(N, Bad):
                fail("no split and Bad is not N", B, fac)
    return count


if __name__ == "__main__":
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    fams = sys.argv[3].split(',')
    rng = random.Random(seed)
    t0 = time.time()
    done = {}
    k = 0
    while time.time() - t0 < secs:
        fam = fams[k % len(fams)]
        k += 1
        B, fac = make(fam, rng)
        check(B, fac, fam)
        done[fam] = done.get(fam, 0) + 1
    print("seed", seed, "; seconds %.0f" % (time.time() - t0), "; multisets by family:", sorted(done.items()), "; total", sum(done.values()))
    print("failures:", len(FAILS))
    for kk in sorted(STAT, key=str):
        print("  ", kk, ":", STAT[kk])
