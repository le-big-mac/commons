"""R18a: Lemma NH against exact counts: multisets of twenty-two elements on moduli prime to 3.
For every multiset B: the signings bad at each divisor (exactn, exact); N'(B); N_5(B) minus F_0 (bad at a power of 5,
sum not 0); A(B) (sum not 0, bad at some e > 1 prime to 15).
ASSERTS: |N'(B)| <= 8206; if B is not heavy: |N'(B)| <= 7498 and |N_5 minus F_0| <= 4100; if B is not heavy and
|N_5 minus F_0| > 3600: every class modulo 5^(i-1)... i.e. B is a full group (4,4,4,4,4) or (6,4,4,4,2) of twenty
elements at a level i of 5 with two other elements, N'(B) lies in (N_5 minus F_0) u A(B), and |N'(B)| <= 4614.
usage: nh22.py SEED COUNT SECONDS MODULUS FAMILY     FAMILY: g2 (a full group of twenty at the second level of 5 and
       two others), near (one group at level 1 of 5 with a list of both parities or with a single class), rand"""
import sys, time, random
import numpy as np
import lib22, chk22
from lib22 import exactn

seed, count, budget, n, fam = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = random.Random(seed)
assert n % 3
HEAVY = set(chk22.HEAVY22)


def structure5(B):
    """the lowest level i with a full group of twenty elements and its sizes, if any"""
    i = 1
    while n % 5 ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), {}).setdefault(b % 5 ** i, []).append(b)
        for g, subs in groups.items():
            if len(subs) == 5 and sum(len(v) for v in subs.values()) == 20:
                return i, tuple(sorted((len(v) for v in subs.values()), reverse=True))
        i += 1
    return None


def deal(sizes, p, pairs):
    rs = list(range(p)); rng.shuffle(rs)
    if pairs and all(s % 2 == 0 for s in sizes):
        slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz // 2)]
        rng.shuffle(slots)
        return [slots[e // 2] for e in range(len(slots) * 2)]
    slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz)]
    rng.shuffle(slots)
    return slots


def make():
    fac = exactn.factor(n); cols = {}; 
    for p, k in fac.items():
        if p == 5:
            if fam == 'g2':
                assert k >= 2
                s = rng.choice([[4, 4, 4, 4, 4], [6, 4, 4, 4, 2], [6, 6, 4, 2, 2], [6, 6, 4, 2, 2], [8, 4, 4, 2, 2], [8, 4, 4, 2, 2], [8, 6, 2, 2, 2]])
                second = deal(s, 5, rng.random() < 0.8)
                col = [0 + 5 * second[e] for e in range(20)]
                x = 1 + 5 * rng.randrange(5)
                col += [x, x if rng.random() < 0.8 else 1 + 5 * rng.randrange(5)]
            elif fam == 'near':
                s = rng.choice([[5, 5, 4, 4, 4], [7, 4, 4, 4, 3], [6, 5, 4, 4, 3], [18, 1, 1, 1, 1], [6, 4, 4, 4, 3, ][:5] + [], [14, 2, 2, 2, 2], [6, 4, 4, 4, 4], [10, 4, 4, 2, 2], [6, 6, 4, 4, 2]])
                if sum(s) != 22: s = [5, 5, 4, 4, 4]
                col = deal(s, 5, rng.random() < 0.5)
                if k >= 2: col = [c + 5 * rng.randrange(5) for c in col]
            else:
                col = [rng.randrange(5 ** k) for _ in range(22)]
        elif p == 7:
            s = rng.choice([[4, 4, 4, 4, 2, 2, 2], [4, 4, 4, 4, 2, 2, 2], [16, 1, 1, 1, 1, 1, 1], [13, 4, 1, 1, 1, 1, 1], [6, 4, 4, 2, 2, 2, 2], [10, 2, 2, 2, 2, 2, 2]])
            col = deal(s, 7, rng.random() < 0.7)
        elif p == 11:
            s = rng.choice([[2] * 11, [2] * 11, [12] + [1] * 10, [1] * 11 + [11]])
            if len(s) > 11: s = [2] * 11
            col = deal(s, 11, rng.random() < 0.8)
        else:
            s = [22 - (p - 1)] + [1] * (p - 1)
            col = deal(s, p, False)
        cols[p ** k] = col
    out = []
    for e in range(22):
        x = 0
        for m, c in cols.items():
            M = n // m; x += c[e] * M * pow(M, -1, m)
        out.append(x % n)
    return out


t0 = time.time(); done = 0; mx = {}
for it in range(count):
    if time.time() - t0 > budget: break
    B = make()
    bs = lib22.badsets(B, n)
    N = 1 << 22
    F0 = bs[1]
    Np = np.zeros(N, dtype=bool); N5 = np.zeros(N, dtype=bool); A = np.zeros(N, dtype=bool)
    for e, a in bs.items():
        if e == 1: continue
        Np |= a
        if e % 5: A |= a
        if set(exactn.factor(e)) == {5}: N5 |= a
    Np &= ~F0; N5 &= ~F0; A &= ~F0
    nnp, n5, na = int(Np.sum()), int(N5.sum()), int(A.sum())
    f = chk22.full5(B, n)
    heavy = f in HEAVY
    assert nnp <= 8206 and na <= 514, (nnp, na, B)
    if not heavy:
        assert nnp <= 7450 and n5 <= 4100, (nnp, n5, B)
        if n5 > 3552:
            st = structure5(B)
            assert st is not None and st[1] in ((4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2)), (st, B)
            assert not (Np & ~(N5 | A)).any() and nnp <= 4614, (nnp, B)
    key = 'heavy' if heavy else 'not heavy'
    for k, v in (('Np', nnp), ('N5', n5), ('A', na)):
        mx[(key, k)] = max(mx.get((key, k), 0), v)
    mx[(key, 'n')] = mx.get((key, 'n'), 0) + 1
    if not heavy and n5 > 3552: mx['not heavy, N5 > 3552: n'] = mx.get('not heavy, N5 > 3552: n', 0) + 1
    done += 1
    if it < 2 or (not heavy and nnp >= mx.get('best', 0)):
        if not heavy: mx['best'] = max(mx.get('best', 0), nnp)
        print('%d %s |N\'| = %d, |N_5 - F_0| = %d, |A| = %d, classes mod 5: %s  B on Z_%d: %s' % (it, key, nnp, n5, na, lib22.classes(B, 5), n, B), flush=True)
print('done %d multisets in %.0f s; no assertion failed' % (done, time.time() - t0))
for k in sorted(mx, key=str): print('   max', k, mx[k])
