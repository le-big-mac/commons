# Second look: exact counts for Proposition Z'' (sets S_3, S_5, S_7 not pairwise disjoint) and Proposition 3'.
# The systems are built here (mine); every multiset of part "over" also goes through every assertion of chkm.one.
# usage: ovr.py named | over SEED SECONDS | p3 SEED SECONDS
import sys, time, random
from itertools import combinations
from collections import Counter
import numpy as np
import chkm, xbad

M = 21
PAIRS = [(3, 5), (3, 7), (5, 7)]
NAMED = [536792, 2773817, 1598657, 4162745, 4541072, 4612766, 1753637, 2081402, 4255772, 2018762, 1115272, 3609764,
         2759717, 4260197, 2543567, 4488642, 2850572, 1686752, 1129832, 1126283, 3328472]
NMOD = 4849845


def classes_to_res(classes, rng):
    """classes: list of lists of items (a partition of range(M)); residues: one residue per class, at random"""
    r = list(range(len(classes)))
    rng.shuffle(r)
    res = [0] * M
    for c, cl in zip(r, classes):
        for b in cl:
            res[b] = c
    return res


def one_big(T, rest_classes=None):
    T = list(T)
    out = [T]
    used = set(T)
    if rest_classes:
        for c in rest_classes:
            out.append(list(c))
            used |= set(c)
    for b in range(M):
        if b not in used:
            out.append([b])
    return out


def fill(rng, size, sets):
    """a class of `size` elements that contains, in the given order, each of the sets that still fits whole"""
    T = []
    for s in sets:
        new = [b for b in s if b not in T]
        if len(T) + len(new) <= size:
            T += new
    rest = [b for b in range(M) if b not in T]
    rng.shuffle(rest)
    return T + rest[:size - len(T)]


def adm(P, inf, S):
    if not inf:
        return False
    a, sizes, usz, Sq, Tpc, Upc = inf
    pieces = Tpc + Upc
    if set(S[P[0]]) & set(S[P[1]]):
        return False
    return all(not (set(S[p]) & set(Sq)) and any(set(S[p]) <= set(c) for c in pieces) for p in P)


def over_system(rng):
    items = list(range(M))
    rng.shuffle(items)
    kind = rng.choice(['57', '57', '57', '37', '37', '35', '35', 'many'])
    if kind == '57':
        S3, S5 = items[:2], items[2:6]
        r = rng.choice([1, 1, 2, 2, 3, 4])
        S7 = rng.sample(S5, r) + items[6:12 - r]
    elif kind == '37':
        S5, S7 = items[:4], items[4:10]
        r = rng.choice([1, 2])
        S3 = rng.sample(S7, r) + items[10:12 - r]
    elif kind == '35':
        S5 = items[:4]
        r = rng.choice([1, 2])
        S3 = rng.sample(S5, r) + items[4:6 - r]
        pool = items[6:] if rng.random() < 0.6 else items
        S7 = rng.sample(pool, 6)
    else:
        while True:
            S3, S5, S7 = rng.sample(items, 2), rng.sample(items, 4), rng.sample(items, 6)
            if (set(S3) & set(S5)) or (set(S3) & set(S7)) or (set(S5) & set(S7)):
                break
    S = {3: S3, 5: S5, 7: S7}
    res = {}
    for p in (3, 5, 7):
        res[p] = [0 if b not in S[p] else 1 + S[p].index(b) for b in range(M)]
    order = [S3, S5, S7]
    for q, size in ((11, 11), (13, 9)):
        o = order[:]
        if rng.random() < 0.35:
            rng.shuffle(o)
        if rng.random() < 0.1:
            o = o[:rng.randint(0, 2)]
        if rng.random() < 0.1:
            # another structure: a class of size - 2 and a class of three
            T = fill(rng, size - 2, o)
            rest = [b for b in range(M) if b not in T]
            res[q] = classes_to_res(one_big(T, [rng.sample(rest, 3)]), rng)
        else:
            res[q] = classes_to_res(one_big(fill(rng, size, o)), rng)
    res[17] = classes_to_res(one_big(fill(rng, 5, [S3] if rng.random() < 0.5 else [])), rng)
    res[19] = classes_to_res(one_big(fill(rng, 3, [S3] if rng.random() < 0.5 else [])), rng)
    B = []
    n = 1
    for b in range(M):
        x, n = chkm.crt([(p, res[p][b]) for p in sorted(res)])
        B.append(x)
    return B, n


def check_over(B, n, st, tag=''):
    cnt = chkm.one(B, n, st)
    L = chkm.LAST
    S, info, Z = L['S'], L['info'], L['Z']
    ctx = (B, n)
    if L['disj']:
        st['pairwise disjoint (not counted for Proposition Z″)'] += 1
        return cnt
    st['not pairwise disjoint'] += 1
    z11, z13 = int(Z[11].sum()), int(Z[13].sum())
    zz = int((Z[11] | Z[13]).sum())
    A11 = [P for P in PAIRS if adm(P, info.get(11), S)]
    A13 = [P for P in PAIRS if adm(P, info.get(13), S)]
    for q, A in ((11, A11), (13, A13)):
        chkm.check(len(A) <= 2, "Z'' (a): at most two admissible pairs", ctx)
        st['admissible pairs at %d: %d' % (q, len(A))] += 1
    top11 = bool(info.get(11)) and info[11][1] == (11,) + (1,) * 10 and info[11][2] == ()
    top13 = bool(info.get(13)) and info[13][1] == (9,) + (1,) * 12 and info[13][2] == ()
    c1014 = top11 and (3, 5) in A11 and (3, 7) in A11
    c278 = top13 and (3, 5) in A13 and (3, 7) in A13
    c272 = top13 and A13 == [(3, 5)]
    chkm.check(z11 == 1014 or z11 <= 1000, "Z'' (b): |Z_11| is 1014 or at most 1000", ctx + (z11,))
    chkm.check((z11 == 1014) == c1014, "Z'' (b): 1014 exactly at ((11,1^10); 0) with {3,5} and {3,7}", ctx + (z11,))
    chkm.check(z13 in (278, 272) or z13 <= 258, "Z'' (b): |Z_13| is 278, 272 or at most 258", ctx + (z13,))
    chkm.check((z13 == 278) == c278, "Z'' (b): 278 exactly", ctx + (z13,))
    chkm.check((z13 == 272) == c272, "Z'' (b): 272 exactly", ctx + (z13,))
    chkm.check(zz <= 1284, "Z'' (c): |Z_11 u Z_13| <= 1284", ctx + (zz,))
    chkm.check(cnt <= 247556, "Z'' (d): MORE THAN 247556", ctx + (cnt,))
    m35 = bool(set(S[3]) & set(S[5]))
    m37 = bool(set(S[3]) & set(S[7]))
    kind = 'S_3 meets S_5' if m35 else 'S_3 misses S_5 and meets S_7' if m37 else 'only S_5 and S_7 meet'
    bound = 247478 if m35 else 247542 if m37 else 247556
    chkm.check(cnt <= bound, "the bound by the kind of overlap (K21's referee, item 7)", ctx + (kind, cnt))
    st['kind: ' + kind] += 1
    st['max count, ' + kind] = max(st['max count, ' + kind], cnt)
    st['max |Z_11|'] = max(st['max |Z_11|'], z11)
    st['max |Z_13|'] = max(st['max |Z_13|'], z13)
    st['max |Z_11 u Z_13|'] = max(st['max |Z_11 u Z_13|'], zz)
    for v in (1014, 1000):
        st['|Z_11| = %d' % v] += z11 == v
    for v in (278, 272, 258):
        st['|Z_13| = %d' % v] += z13 == v
    if z11 == 1014 and z13 == 278:
        st['1014 with 278'] += 1
        st['max count with 1014 and 278'] = max(st['max count with 1014 and 278'], cnt)
        st['max |Z_11 u Z_13| with 1014 and 278'] = max(st['max |Z_11 u Z_13| with 1014 and 278'], zz)
    if z11 == 1014 and z13 == 272:
        st['1014 with 272'] += 1
        st['max |Z_11 u Z_13| with 1014 and 272'] = max(st['max |Z_11 u Z_13| with 1014 and 272'], zz)
    for v in (247556, 247554, 247542, 247478):
        st['count %d' % v] += cnt == v
    return cnt


def count_bad(B, n):
    bad, ds, fac = xbad.all_bad(B, n)
    mark = np.zeros(1 << M, dtype=bool)
    for d in bad:
        mark[bad[d]] = True
    return int(mark.sum())


def p3_system(rng):
    items = list(range(M))
    rng.shuffle(items)
    S3, S5, S7, K = items[:2], items[2:6], items[6:12], items[12:]
    others = S7 + K
    Y = rng.sample(others, 5)
    j = rng.choice([0, 0, 1, 1, 2, 3])
    notY = [b for b in others if b not in Y]
    Z = rng.sample(Y, j) + rng.sample(notY, 3 - j)
    hk = rng.choice([0, 0, 1, 1, 2, 3])
    T19 = rng.sample(Y, hk) + rng.sample([b for b in range(M) if b not in Y], 3 - hk)
    S = {3: S3, 5: S5, 7: S7}
    res = {}
    mod = {}
    for p in (3, 5, 7):
        res[p] = [0 if b not in S[p] else 1 + S[p].index(b) for b in range(M)]
    res[11] = classes_to_res(one_big(S3 + S5 + Y), rng)
    res[13] = classes_to_res(one_big(S3 + S5 + Z), rng)
    res[17] = classes_to_res(one_big(rng.sample(range(M), 5)), rng)
    res[19] = classes_to_res(one_big(T19), rng)
    for p in res:
        mod[p] = p
        if p in (3, 13, 19) and rng.random() < 0.2:
            # the structure at level 2: one class modulo p, the classes modulo p^2
            c0 = rng.randrange(p)
            res[p] = [c0 + p * r for r in res[p]]
            mod[p] = p * p
    return res, mod, j, len(set(T19) & set(Y))


if __name__ == '__main__':
    what = sys.argv[1]
    st = Counter()
    if what == 'named':
        t0 = time.time()
        cnt = check_over(NAMED, NMOD, st)
        L = chkm.LAST
        S = L['S']
        print("the multiset said to have 247556 (the second referee's) on Z_%d: exact count %d by my counter; in the setting M; S_3 = %s, S_5 = %s, S_7 = %s; pairwise disjoint: %s; |S_5 n S_7| = %d, |S_3 n (S_5 u S_7)| = %d; |W| = %d, |Z_11| = %d, |Z_13| = %d, |Z_17| = %d, |Z_19| = %d, |Z_11 u Z_13| = %d; structures (sizes; outside): %s; failures of any assertion: %d; seconds %.1f" % (
            NMOD, cnt, S[3], S[5], S[7], L['disj'], len(set(S[5]) & set(S[7])), len(set(S[3]) & (set(S[5]) | set(S[7]))),
            int(L['W'].sum()), int(L['Z'][11].sum()), int(L['Z'][13].sum()), int(L['Z'][17].sum()), int(L['Z'][19].sum()),
            int((L['Z'][11] | L['Z'][13]).sum()), {q: (L['info'][q][1][:3], L['info'][q][2]) for q in L['info'] if L['info'][q]},
            len(chkm.FAILS), time.time() - t0))
    elif what == 'over':
        seed, secs = int(sys.argv[2]), float(sys.argv[3])
        rng = random.Random(seed)
        t0 = time.time()
        while time.time() - t0 < secs:
            B, n = over_system(rng)
            check_over(B, n, st)
        print("seed %d, %.0f s: systems: %d (S_3, S_5, S_7 not pairwise disjoint: %d); failures: %d; asserted in every one that is not pairwise disjoint: Proposition Z'' (a), (b) with its three 'exactly', (c), (d), the bound by the kind of overlap, and every assertion of chkm.one" % (
            seed, time.time() - t0, st['multisets'], st['not pairwise disjoint'], len(chkm.FAILS)))
        for k in sorted(st):
            if not (k.startswith('q = ') or k.startswith('level') or k.startswith('live') or k.startswith('M') or k.startswith('non') or k.startswith('a non') or k.startswith('sign')):
                print("  %s: %d" % (k, st[k]))
    else:
        seed, secs = int(sys.argv[2]), float(sys.argv[3])
        rng = random.Random(seed)
        t0 = time.time()
        nsys = ncnt = nlev2 = 0
        byPi = Counter()
        jh = Counter()
        while time.time() - t0 < secs:
            res, mod, j, h = p3_system(rng)
            nsys += 1
            nlev2 += any(mod[p] > p for p in mod)
            jh[(j, h)] += 1
            for r in range(5):
                for Pi in combinations((11, 13, 17, 19), r):
                    B = []
                    n = 1
                    for b in range(M):
                        x, n = chkm.crt([(mod[p], res[p][b]) for p in (3, 5, 7) + Pi])
                        B.append(x)
                    cnt = count_bad(B, n)
                    want = (247170 + 994 * (11 in Pi) + 272 * (13 in Pi) + 20 * (17 in Pi) + 6 * (19 in Pi)
                            - j * (j + 1) * (11 in Pi and 13 in Pi) - 2 * h * (11 in Pi and 19 in Pi))
                    chkm.check(cnt == want, "Proposition 3'", (B, n, Pi, j, h, cnt, want))
                    ncnt += 1
                    byPi[Pi] += 1
        print("seed %d, %.0f s: systems with (i) to (viii): %d (%d with a structure at level 2 of 3, 13 or 19); exact counts: %d, %d for each of the sixteen sets Pi; failures: %d; the exact count equals the formula of Proposition 3' in every one (asserted); (j, h) met: %s" % (
            seed, time.time() - t0, nsys, nlev2, ncnt, min(byPi.values()), len(chkm.FAILS), sorted(jh.items())))
    for f in chkm.FAILS[:10]:
        print("FAILED:", f)
