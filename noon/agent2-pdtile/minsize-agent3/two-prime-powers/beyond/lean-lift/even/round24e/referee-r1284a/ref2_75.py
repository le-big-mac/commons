# Referee r1284a, second look: the finer count of the 3-split (7,5) in case (C3), now a clause of Statement 1.
# (1) the six numbers and the case number, formed again; (2) pairs built for this case; (3) a family around them.
# Asserted on every pair of case (C3) with X of 3-split (7,5): |Pi| <= the number of the sub-case, in the pair's own
# numbers (5488; 10080; 5040 + 72 M_Y + 168 |O(Y)|) and by the 3-split of Y; the premise a_N <= 56, a_N + a_S <= 128;
# and a remark of my own (unread): no pair of type B has a common d with v = j_X (X has two classes), so that
# type B <= 70 a_N + 70 a_S, and <= 70 a_N + M_Y a_S in sub-case (iii).
# usage: ref2_75.py seed seconds
import sys, time, random
import numpy as np
from reflib import *
src = open('ref_fam.py').read()
assert src.rstrip().endswith('main()')
ns = {}
exec(src.rstrip()[:-len('main()')], ns)
gen3, genq, make, ATOMS8, YSPLITS = ns['gen3'], ns['genq'], ns['make'], ns['ATOMS8'], ns['YSPLITS']

NEW75 = {(6, 2): 8592, (4, 2, 2): 8112, (5, 3): 6816, (6, 1, 1): 6384, (3, 3, 2): 6336, (4, 3, 1): 6048}
for sp in NEW75:
    if sp == (6, 1, 1):
        v = max(5040 + 72 * (8 - o) + 168 * o for o in range(9))
    else:
        v = 5040 + 72 * MTAB[sp] + 168 * OTAB[sp]
    assert v == NEW75[sp], (sp, v)
assert max(5488, 10080, max(NEW75.values())) == 10080 and 16 * 70 + 56 * 70 == 5040 and 70 * (16 + 128) == 10080
assert 1120 + 3920 + 8 * 2 * 28 == 5488 and 72 == 128 - 56
print('the six numbers of sub-case (iii): %s; the case number max(5488, 10080, 8592) = 10080: formed again, equal' % NEW75)

S12 = signmat(12)
P5 = S12[:, 7:12].sum(axis=1)       # the part on X_5: the last five elements

def check(n, X, Y, stats, fails, tag=None):
    PX = Prof(X, n)
    PY = Prof(Y, n)
    if PX.split != (7, 5) or PX.j == INF:
        return None
    assert sorted(PX.classes[1]) == sorted(X[7:])
    P = pi_set(PX, PY)
    tot = int(P.sum())
    if PY.o == 0 or not all(a > PX.j for a in PY.levelset):
        return None
    A, b1, b2 = pi_types(PX, PY, P)
    iii = PX.III & ~PX.F0
    aN = int((iii & (np.abs(P5) == 5)).sum())
    aS = int((iii & (np.abs(P5) == 3)).sum())
    a1 = int((iii & (np.abs(P5) == 1)).sum())
    iif = int((PX.II & ~PX.F0).sum())
    P5p = Prof(X[7:], n)
    s3 = P5p.anybad & (np.abs(P5p.sig) == 3)
    bad = []
    if a1:
        bad.append('a signing of III(X) outside F_0 with sum +-1 on X_5')
    if aN > 56 or aN + aS > 128 or iif > 16:
        bad.append('premise: a_N = %d, a_S = %d, II = %d' % (aN, aS, iif))
    if b1:
        bad.append('B1 in (C3)')
    # type B pairs with a common d with v = j_X
    Bj = np.zeros_like(P)
    for d in PX.divs:
        if v3(d) == PX.j:
            e = d // 3 ** PX.j
            Bj |= np.outer(PX.bad[d], PY.bad[d]) & ~np.outer(PX.bad[e], PY.bad[e])
    Bj &= P
    Bj[:, ~PY.F0] = False
    if Bj.any():
        bad.append('REFEREE REMARK FAILS: %d pairs of type B with a common d with v = j_X' % int(Bj.sum()))
    if not s3.any():
        sub, fine, coarse = '(i)', 5488, 5488
    else:
        lv5 = set()
        for s in np.nonzero(s3)[0]:
            lv5 |= P5p.levels_of[int(s)]
        assert len(lv5) == 1
        v5 = min(lv5)
        if v5 < PY.j:
            sub, fine, coarse = '(ii)', 10080, 10080
            if A:
                bad.append('type A in sub-case (ii)')
            if b2 > 70 * (aN + aS):
                bad.append('REFEREE REMARK FAILS: type B %d above 70 (a_N + a_S)' % b2)
        else:
            sub, fine, coarse = '(iii) Y=%s' % (PY.split,), 5040 + 72 * PY.M + 168 * PY.o, NEW75[PY.split]
            if b2 > 70 * aN + PY.M * aS:
                bad.append('REFEREE REMARK FAILS: type B %d above 70 a_N + M_Y a_S' % b2)
    if tot > fine or tot > coarse:
        bad.append('|Pi| = %d above the number %d (own numbers %d)' % (tot, coarse, fine))
    if bad:
        fails.append((bad, n, X, Y))
    key = 'C3 X=(7,5) ' + sub
    st = stats.setdefault(key, [0, -1, 0, None, 0, 0])
    st[0] += 1
    st[4] = max(st[4], aN)
    st[5] = max(st[5], aN + aS)
    if tot > st[1]:
        st[1], st[2], st[3] = tot, coarse, (n, X, Y, 'a_N %d a_S %d II %d; type A %d, B %d' % (aN, aS, iif, A, b2))
    if tag:
        print('%s Z_%d, X = %s, Y = %s: |Pi| = %d (type A %d, type B %d) in sub-case %s, its number %d (own numbers %d); '
              'a_N = %d, a_S = %d, |II(X) \\ F_0| = %d, |N\'(X)| = %d, j_X = %d, j_Y = %d, levels of O(Y) %s%s'
              % (tag, n, X, Y, tot, A, b2, sub, coarse, fine, aN, aS, iif, PX.np_, PX.j, PY.j, sorted(PY.levelset),
                 '; FAILS: %s' % bad if bad else ''))
    return tot

def el(mods, *res):
    return crt(list(res), mods)

def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    stats, fails = {}, []
    # built pairs.  X_7 = (5,1,1) and X_5 = (3,1,1) at one level 2 (the 60 signings of sum +-6), j_X = 1; Y split at level 3
    m = [27, 5]
    XA = [el(m, 0, 0)] * 5 + [el(m, 3, 0), el(m, 6, 0)] + [el(m, 1, 0)] * 3 + [el(m, 4, 0), el(m, 7, 0)]
    Y3 = [el(m, a, 0) for a in (0, 0, 0, 0, 9, 9, 18, 18)]
    check(135, XA, Y3, stats, fails, '(q1) one level for X_7 and X_5, Y above:')
    # the same with Y of 3-split (6,2) at level 2 = v_5 (sub-case (iii), M_Y = 40)
    Y62 = [el(m, a, 0) for a in (0, 0, 9, 9, 18, 18, 3, 3)]
    check(135, XA, Y62, stats, fails, '(q2) the same X, Y = (6,2) at the level of X_5:')
    Y422 = [el(m, a, 0) for a in (0, 0, 0, 0, 3, 3, 6, 6)]
    check(135, XA, Y422, stats, fails, '(q3) the same X, Y = (4,2,2) at the level of X_5:')
    # X_5 = (3,1,1) at level 2, constant modulo 5 and 7; X_7 constant modulo 9, (3,1,1,1,1) modulo 5 and seven classes modulo 7
    m = [27, 5, 7]
    XB = [el(m, 0, r5, r7) for r5, r7 in zip((0, 0, 0, 1, 2, 3, 4), range(7))] + [el(m, 1, 0, 0)] * 3 + [el(m, 4, 0, 0), el(m, 7, 0, 0)]
    Y3b = [el(m, a, 0, 0) for a in (0, 0, 0, 0, 9, 9, 18, 18)]
    check(945, XB, Y3b, stats, fails, '(q4) X_7 with its signings at 5 and 7, X_5 = (3,1,1) below j_Y:')
    # X_7 = (5,1,1) at level 2, constant modulo 5; X_5 constant modulo 27, five classes modulo 5 (five equal signs at 5)
    m = [27, 5]
    XC = [el(m, 0, 0)] * 5 + [el(m, 3, 0), el(m, 6, 0)] + [el(m, 1, r) for r in range(5)]
    check(135, XC, Y3, stats, fails, '(q5) X_7 = (5,1,1), X_5 with five equal signs at 5:')
    sys.stdout.flush()
    t0 = time.time()
    nfam = 0
    while time.time() - t0 < secs:
        K = rng.choice([3, 3, 4])
        with7 = rng.random() < 0.3
        mods = [3 ** K, 5] + ([7] if with7 else [])
        n = 3 ** K * 5 * (7 if with7 else 1)
        primes = [(5, 1)] + ([(7, 1)] if with7 else [])
        Xs = []
        for _ in range(3):
            at7 = rng.choice([[1] * 7, [1] * 7, [5, 1, 1], [3, 1, 1, 1, 1], [2, 2, 1, 1, 1]])
            at5 = rng.choice([[1] * 5, [1] * 5, [3, 1, 1], [3, 2]])
            t7 = gen3(at7, K - 1, rng, rng.choice([(5, 1, 1), (5, 1, 1), (3, 3, 1), (4, 3), None]), rng.randrange(1, K), rng.choice([0.0, 0.3]))
            t5 = gen3(at5, K - 1, rng, rng.choice([(3, 1, 1), (3, 1, 1), (3, 2), None]), rng.randrange(1, K), rng.choice([0.0, 0.3]))
            def col(atoms, rule, q):
                if rule == 'const':
                    return [0] * len(atoms)
                if rule == 'distinct':
                    off = rng.randrange(q)
                    return [(i + off) % q for i in range(len(atoms))]
                if rule == '31111':
                    r = [0, 0, 0, 1, 2, 3, 4]
                    rng.shuffle(r)
                    return r[:len(atoms)]
                return [rng.randrange(q) for _ in atoms]
            c7 = [col(at7, rng.choice(['const', 'const', '31111', 'distinct', 'rand']), 5)]
            c5 = [col(at5, rng.choice(['const', 'const', 'distinct', 'rand']), 5)]
            if with7:
                c7.append(col(at7, rng.choice(['const', 'distinct', 'distinct']), 7))
                c5.append(col(at5, rng.choice(['const', 'const', 'rand']), 7))
            X = []
            for i, w in enumerate(at7):
                X += [crt([3 * t7[i] % 3 ** K] + [c[i] for c in c7], mods)] * w
            for i, w in enumerate(at5):
                X += [crt([(1 + 3 * t5[i]) % 3 ** K] + [c[i] for c in c5], mods)] * w
            Xs.append(X)
        Ys = []
        for _ in range(4):
            fy = rng.choice(YSPLITS[:2] * 3 + YSPLITS)
            Ys.append(make(ATOMS8, K, primes, rng, fy, rng.randrange(2, K + 1), ['const', 'const', 'const', 'rand2'], rng.choice([0.0, 0.3])))
        for X in Xs:
            for Y in Ys:
                if check(n, X, Y, stats, fails) is not None:
                    nfam += 1
    print('family: seed %d, %d pairs of classes in case (C3) with X of 3-split (7,5) (the five built ones are in the table too); FAILURES: %d' % (seed, nfam, len(fails)))
    for f in fails[:20]:
        print('   FAIL', f)
    for key in sorted(stats):
        c, mx, bd, where, an, ans = stats[key]
        print('   %-34s %6d pairs, largest |Pi| %5d, its number %5d; largest a_N %d, a_N + a_S %d; at %s' % (key, c, mx, bd, an, ans, where))
    print('%d s' % (time.time() - t0))

main()
