# Second look: Proposition B17' (the Step, 3788 with its case of equality, 3544) and Remark 6 (exactly when |N_7| = 932,
# where the eight further signings are bad, their sums by the class of b_0, what N_7 and N_17 share) against exact
# counts from the definition (rc.py).  usage: look2.py FAMILY SEED SECONDS
import sys, time, random
import numpy as np
from collections import Counter
from rc import MS, divisor_facs
import rtest
from rtest import heavy_level, H5, H7, H11, H13, H17, EMPTY, crt

FAILS = []
STAT = Counter()
OV = Counter()
SUMS = Counter()


def F(msg, B, n):
    FAILS.append((msg, list(B), n))
    print('FAILURE', msg, list(B), n, flush=True)


def look(B, n):
    ms = MS(B, n)
    fac = dict(ms.fac)
    assert 3 not in fac
    live = {(p, i): ms.live(p, i) for p in fac for i in range(1, fac[p] + 1)}
    Nall = EMPTY
    Nq = {q: EMPTY for q in (5, 7, 11, 13, 17)}
    bad_at = {}
    for d in divisor_facs(fac):
        s = ms.bad(d)
        bad_at[tuple(sorted(d.items()))] = s
        Nall = np.union1d(Nall, s)
        if d and all(live[(p, a)] for p, a in d.items()):
            Nq[max(d)] = np.union1d(Nq[max(d)], s)
    c = {q: 2 * len(Nq[q]) for q in Nq}
    cN = 2 * len(Nall)
    h5 = heavy_level(ms, 5, H5) if 5 in fac else None
    h7 = heavy_level(ms, 7, H7) if 7 in fac else None
    h11 = heavy_level(ms, 11, H11) if 11 in fac else None
    h13 = heavy_level(ms, 13, H13) if 13 in fac else None
    h17 = heavy_level(ms, 17, H17) if 17 in fac else None
    a5 = fac.get(5, 0)
    # the first level of 5 at which B meets more than one class
    i0 = None
    for i in range(1, a5 + 1):
        if len(np.unique(ms.arr % 5 ** i)) > 1:
            i0 = i
            break
    lonely = False
    if i0:
        vals, cn = np.unique(ms.arr % 5 ** i0, return_counts=True)
        lonely = bool((cn == 1).any())
    STAT['multisets'] += 1
    # ---- the Step
    if h7 and lonely:
        STAT['Step applies'] += 1
        if not h5:
            STAT['Step applies, not heavy at 5'] += 1
        if not np.array_equal(Nq[7], bad_at[((7, h7),)]) or c[7] != 924:
            F('Step: N_7 is not "bad at 7^l" (%d)' % c[7], B, n)
    # ---- the Bound
    has113 = any(ms.all_groups(5, i) == [(11, 3, 1, 1, 1)] for i in range(1, a5 + 1))
    if not h5:
        STAT['not heavy at 5'] += 1
        eq = bool(has113 and h7 and h11 and h13 and h17)
        if cN > 3788 or (cN == 3788) != eq:
            F('Bound: |N| = %d, the structures of equality: %s' % (cN, eq), B, n)
        if eq:
            STAT['not heavy at 5, the structures of equality (3788)'] += 1
        if not has113:
            STAT['not heavy at 5, no level with ((11,3,1,1,1);0)'] += 1
            STAT['largest |N| there'] = max(STAT['largest |N| there'], cN)
            if cN > 3544:
                F('Bound: |N| = %d without ((11,3,1,1,1);0)' % cN, B, n)
        else:
            STAT['not heavy at 5, with ((11,3,1,1,1);0)'] += 1
            if not h7:
                STAT['largest |N| with ((11,3,1,1,1);0), not heavy at 7'] = max(
                    STAT['largest |N| with ((11,3,1,1,1);0), not heavy at 7'], cN)
                if cN > 3626:
                    F('Bound: |N| = %d with ((11,3,1,1,1);0), not heavy at 7' % cN, B, n)
    # ---- Remark 6
    cond = False
    info = None
    if h7:
        res7 = ms.arr % 7 ** h7
        vals, cn = np.unique(res7, return_counts=True)
        big = vals[np.argmax(cn)]
        T = [j for j in range(17) if res7[j] == big]
        S = [j for j in range(17) if res7[j] != big]
        conds = []
        for b0 in S:
            A = MS([ms.B[j] for j in T] + [ms.B[b0]], n)
            i1 = None
            for i in range(1, a5 + 1):
                if A.live(5, i):
                    i1 = i
                    break
            ok = False
            if i1 and A.all_groups(5, i1) == [(4, 2, 2, 2, 2)]:
                if len(set(int(ms.B[j]) % 5 ** i1 for j in S)) == 1:
                    ok = True
                    rb = ms.B[b0] % 5 ** i1
                    size_b0 = sum(1 for x in A.B if x % 5 ** i1 == rb)
                    info = (i1, size_b0)
            conds.append(ok)
        if len(set(conds)) != 1:
            F('Remark 6: the condition depends on the choice of b_0', B, n)
        cond = conds[0]
    if (c[7] == 932) != cond:
        F('Remark 6: |N_7| = %d, the condition: %s' % (c[7], cond), B, n)
    if c[7] == 932:
        STAT['|N_7| = 932'] += 1
        i1, size_b0 = info
        b7 = bad_at[((7, h7),)]
        extra = np.setdiff1d(Nq[7], b7)
        if len(extra) != 4:
            F('Remark 6: not eight further signings', B, n)
        if len(np.setdiff1d(extra, bad_at[((5, i1), (7, h7))])):
            F('Remark 6: a further signing is not bad at 7^l 5^(i_1)', B, n)
        sums = sorted(abs(int(x)) for x in ms.signs(extra).sum(axis=1))
        SUMS[(size_b0, tuple(sums))] += 1
        want = [3, 3, 3, 17] if size_b0 == 4 else [3, 3, 3, 3]
        if sums != want:
            F('Remark 6: sums %s with b_0 in a class of %d' % (sums, size_b0), B, n)
        share = 2 * len(np.intersect1d(Nq[7], Nq[17]))
        less = sum(c.values()) - cN
        OV[('b_0 in a class of %d' % size_b0, 'a level of 17 live' if h17 else 'no live level of 17',
            'N_7 and N_17 share %d' % share, 'sum of the |N_q| less |N|: %d' % less)] += 1
        want_share = 2 if (size_b0 == 4 and h17) else 0
        if share != want_share:
            F('Remark 6: N_7 and N_17 share %d' % share, B, n)
    elif h7 and c[7] > 924:
        STAT['heavy at 7, |N_7| = %d' % c[7]] += 1
        share = 2 * len(np.intersect1d(Nq[7], Nq[17]))
        OV[('|N_7| = %d' % c[7], 'N_7 and N_17 share %d' % share, 'sum of the |N_q| less |N|: %d' % (sum(c.values()) - cN))] += 1
    return c, cN


def gen_113(rnd):
    """((11,3,1,1,1);0) at 5 (or a near structure), heavy at 7 or near, the structures of 11, 13, 17 or near"""
    idx = list(range(17))
    near5 = [((11, 3, 1, 1, 1), 0)] * 6 + [((9, 5, 1, 1, 1), 0), ((7, 7, 1, 1, 1), 0), ((9, 3, 3, 1, 1), 0),
                                            ((11, 1, 1, 1, 1), 2), ((10, 4, 1, 1, 1), 0), ((11, 2, 2, 1, 1), 0)]
    a5, r5 = rtest.lay_near(rnd, 5, 2, H5, near5, 0.93)
    a7, r7 = rtest.lay_near(rnd, 7, 2, H7, rtest.N7, 0.25)
    parts = [(5 ** a5, [r5[e] for e in idx]), (7 ** a7, [r7[e] for e in idx])]
    for q in (11, 13, 17):
        if rnd.random() < 0.9:
            parts.append(rtest.other_prime(rnd, q, mode=0.1 if rnd.random() < 0.8 else rnd.random()))
    return crt(parts, 17)


def gen_932(rnd):
    """heavy at 7 with (4,2,2,2,2) at 5 on T_7 + b_0 (b_0 in the class of four or in a class of two), or near it; the
    structures of 11, 13, 17 often present"""
    idx = list(range(17))
    perm = idx[:]
    rnd.shuffle(perm)
    T, S = perm[:11], perm[11:]
    r7 = rtest.lay_struct(rnd, idx, 7, 1, 1, H7, 0, classes=[T] + [[s] for s in S])
    K = rnd.choice([1, 2, 2])
    level = rnd.randint(1, K)
    A = T + [S[0]]
    sizes = rnd.choice([(4, 2, 2, 2, 2)] * 5 + [(3, 3, 2, 2, 2), (6, 2, 2, 1, 1), (4, 4, 2, 1, 1), (4, 2, 2, 2, 1, 1)[:5]])
    order = A[:]
    rnd.shuffle(order)
    if sum(sizes) != 12:
        sizes = (4, 2, 2, 2, 2)
    r5 = rtest.lay_struct(rnd, A, 5, K, level, sizes, 0, deeper=0.6)
    for s in S[1:]:
        j = K if rnd.random() < 0.6 else rnd.randint(level if rnd.random() < 0.8 else 0, K)
        r5[s] = (r5[S[0]] % (5 ** j) + (5 ** j) * rnd.randrange(5 ** (K - j))) % (5 ** K)
    parts = [(5 ** K, [r5[e] for e in idx]), (7, [r7[e] for e in idx])]
    for q in (11, 13, 17):
        if rnd.random() < 0.7:
            parts.append(rtest.other_prime(rnd, q, mode=0.1 if rnd.random() < 0.7 else rnd.random()))
    return crt(parts, 17)


def run(name, seed, seconds):
    rnd = random.Random(seed)
    t0 = time.time()
    if name == 'lay12':
        shs = rtest.shapes(12, 2)
        done = 0
        for sh in shs:
            if time.time() - t0 > seconds:
                break
            A5 = rtest.build_shape(sh, 2)
            seen = set()
            for pos in range(12):
                r = A5[pos]
                kind = (sum(1 for x in A5 if x == r), sum(1 for x in A5 if x % 5 == r % 5), tuple(sorted(sh[r % 5])))
                if kind in seen:
                    continue
                seen.add(kind)
                Tr = [A5[j] for j in range(12) if j != pos]
                parts = [(25, Tr + [r] * 6), (7, [0] * 11 + [1, 2, 3, 4, 5, 6])]
                if rnd.random() < 0.5:
                    parts.append((17, list(range(17))))
                B, n = crt(parts, 17)
                look(B, n)
            done += 1
        print('lay12: %d of %d tree shapes of twelve elements modulo 25 (half of the multisets also with seventeen classes of 17)' % (done, len(shs)))
    else:
        gen = {'h7': rtest.gen_h7, 'h5h7': rtest.gen_h5h7, 'g113': gen_113, 'g932': gen_932, 'free': rtest.gen_free}[name]
        while time.time() - t0 < seconds:
            B, n = gen(rnd)
            look(B, n)
    print('%s seed %d: %d multisets of seventeen elements, failures: %d' % (name, seed, STAT['multisets'], len(FAILS)))
    for k in sorted(STAT):
        print('   %s: %d' % (k, STAT[k]))
    print('   the sums of the eight further signings (class of b_0, absolute sums of the four with first sign +): how often')
    for k in sorted(SUMS):
        print('      %s: %d' % (k, SUMS[k]))
    print('   what N_7 and N_17 share when |N_7| is above 924:')
    for k in sorted(OV):
        print('      %s: %d' % (k, OV[k]))


if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
