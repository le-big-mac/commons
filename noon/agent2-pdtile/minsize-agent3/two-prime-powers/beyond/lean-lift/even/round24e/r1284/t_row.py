"""R1284: the statements of the row on multisets of twenty-four elements (twelve pairs) with first split (12,8,4): all
16777216 signings counted exactly by pieces1284 (rows of sums; the forms of exactn), the set Pi(X, Y) and the weights by
r1284lib (another criterion).  ASSERTED for every multiset:
  the first split is (12,8,4); |E| = 382536 and E lies in II; Bad \\ F_0 = E u S' u III° u N' (inside pieces1284);
  Lemma S1284: |S_ZD| <= 544, |S_X| <= 9520, |S_Y| <= 6336 (so |S'| <= 16400);
  Lemma S1284+: |S_X| <= Wt(X u Z) <= 8260, and Wt(X u Z) <= 7728 (the form given T16's Remark N16');
  the like for Y: |S_Y| <= W_Y(Y u Z) <= 6336, and W_Y > 5544 only if Y u Z has |N'| = 8;
  |N'(X u Z)| <= 136, |N'(Y u Z)| <= 8;
  Lemma III1284: |III°| <= 6 |Pi(X, Y)|, |Pi(X, Y)| <= 11152;
  |N'(B)| <= 30928 (N24); Theorem R1284: at most 497832 outside F_0.
usage: t_row.py family seed seconds      family: sx | sy | heavy | rand | known"""
import sys, random, time
from math import comb
import numpy as np
import pieces1284 as P
import r1284lib as L
from t_pairs import gen_tree, crt

W8 = {0: 70, 2: 56, -2: 56, 4: 28, -4: 28}
W12 = {t: comb(12, (12 + t) // 2) for t in (-4, -2, 0, 2, 4)}


def nprime(A, m):
    """the boolean array over the signings of A: outside F_0 and bad at some divisor of m (m prime to 3)"""
    k = len(A); acc = np.zeros(1 << k, dtype=bool); sg = L.signs(k)
    for d in L.divisors(m):
        if d == 1: continue
        acc |= L.bad_at([a % d for a in A], d, sg)
    return acc & (sg.sum(axis=1) != 0), sg


def weight(C, Z, m, wtab):
    """(|N'(C u Z)|, the sum over eta' in N'(C u Z) of wtab[tau(eta')], tau = minus the sum of eta' on Z)"""
    A = list(C) + list(Z)
    np_, sg = nprime(A, m)
    tau = -sg[:, len(C):].sum(axis=1)
    idx = np.flatnonzero(np_)
    return len(idx), int(sum(wtab[int(tau[i])] for i in idx))


def gen(family, rng):
    m = rng.choice([5, 5, 35, 35, 35, 25, 7])
    K = rng.choice([2, 3]) if m != 25 else 2
    n = 3 ** K * m
    def tree(units, digit):
        while True:
            t = gen_tree(units, 2, K, rng, pstop=0.3)
            return [digit + x for x in t]
    X3 = tree(6, 0); Y3 = tree(4, 1); Z3 = tree(2, 2)
    q = 5
    cl = list(range(5)); rng.shuffle(cl)
    if family == 'sx':      # X u Z one full group (4,4,4,2,2) modulo 5 with Z a class of four
        rz = [cl[0]] * 2; rx = [cl[1], cl[1], cl[2], cl[2], cl[3], cl[4]]; rng.shuffle(rx)
        ry = rng.choice([[cl[0]] * 4, [rng.randrange(5) for _ in range(4)], [cl[1], cl[2], cl[3], cl[4]], [cl[3], cl[3], cl[4], cl[4]]])
    elif family == 'sy':    # Y u Z one full group (4,2,2,2,2) modulo 5 with Z the class of four
        rz = [cl[0]] * 2; ry = cl[1:]; rng.shuffle(ry)
        rx = rng.choice([[cl[0]] * 6, [rng.randrange(5) for _ in range(6)], [cl[1], cl[1], cl[2], cl[2], cl[3], cl[4]], [cl[0], cl[0], cl[1], cl[2], cl[3], cl[4]]])
    elif family == 'heavy':  # B one full group (6,6,4,4,4) or (8,4,4,4,4) or (12,4,4,2,2) modulo 5, the pairs dealt at random
        lst = rng.choice([[0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 3, 4]])
        lst = [cl[x] for x in lst]; rng.shuffle(lst)
        rx, ry, rz = lst[:6], lst[6:10], lst[10:]
    else:
        rx = [rng.randrange(5) for _ in range(6)]; ry = [rng.randrange(5) for _ in range(4)]; rz = [rng.randrange(5) for _ in range(2)]
    res5 = rx + ry + rz
    mods = [(5, res5)]
    if m == 25:
        r25 = []
        for r in res5: r25.append(r + 5 * (rng.randrange(5) if rng.random() < 0.7 else 0))
        mods = [(25, r25)]
    elif m == 35:
        if rng.random() < 0.5:
            l7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6]; rng.shuffle(l7)
        else: l7 = [rng.randrange(7) for _ in range(12)]
        mods.append((7, l7))
    elif m == 7:
        l7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6]; rng.shuffle(l7)
        mods = [(7, l7)]
    pairs = []
    for i, t in enumerate(X3 + Y3 + Z3):
        x = t; mod = 3 ** K
        for qq, rr in mods:
            x = crt(x, mod, rr[i], qq); mod *= qq
        pairs.append(x)
    return n, m, pairs


def check(n, m, pairs):
    items = {}
    for p in pairs: items[p] = items.get(p, 0) + 2
    items = sorted(items.items())
    res = P.pieces(items, n)
    assert res['split'] == (12, 8, 4), res['split']
    assert res['E'] == P.E1284
    X, Y, Z = res['X'], res['Y'], res['Z']
    assert res['SZD'] <= 544 and res['SX'] <= 9520 and res['SY'] <= 6336 and res['Sp'] <= 16400, ('S1284', n, pairs, res)
    nA, wA = weight(X, Z, m, W8)
    nYZ, wY = weight(Y, Z, m, W12)
    assert nA <= 136 and nYZ <= 8 and nYZ in (0, 4, 6, 8), ('N16, N12', n, pairs, nA, nYZ)
    assert res['SX'] <= wA <= 7728, ('S1284+', n, pairs, res['SX'], wA)
    assert res['SY'] <= wY <= 6336 and (wY <= 5544 or nYZ == 8), ('S_Y by weight', n, pairs, res['SY'], wY)
    Pi = int(L.pairs(X, Y, n).sum())
    assert Pi <= 11152 and res['IIIo'] <= 6 * Pi, ('III1284', n, pairs, res['IIIo'], Pi)
    assert res['Np'] <= 30928
    assert res['total'] - res['F0'] <= 497832
    return res, nA, wA, nYZ, wY, Pi


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    cnt = 0; mx = {}; bym = {}
    def upd(key, val, where):
        if key not in mx or val > mx[key][0]: mx[key] = (val, where)
    while time.time() - t0 < secs:
        if family == 'known':
            n, m, pairs = 8505, 35, [731, 1216, 1242, 2430, 2919, 3408, 3646, 4377, 4636, 5356, 5591, 7830]
        else:
            n, m, pairs = gen(family, rng)
        res, nA, wA, nYZ, wY, Pi = check(n, m, pairs)
        cnt += 1; bym[n] = bym.get(n, 0) + 1
        w = (n, sorted(pairs))
        upd('total', res['total'], w); upd('S_X', res['SX'], w); upd('S_Y', res['SY'], w); upd('S_ZD', res['SZD'], w); upd("S'", res['Sp'], w)
        upd('Wt(X u Z)', wA, w); upd('W_Y(Y u Z)', wY, w); upd('III°', res['IIIo'], w); upd("N'(B)", res['Np'], w); upd('|Pi|', Pi, w)
        upd("S' + N'", res['Sp'] + res['Np'], w); upd('6|Pi| - III°', 6 * Pi - res['IIIo'], w); upd("N'(X u Z)", nA, w)
        upd("|S' u N'|", res['SpuNp'], w)
        if family == 'known':
            print(P.line(res)); print('   Wt(X u Z) = %d with |N\'(X u Z)| = %d; W_Y = %d with |N\'(Y u Z)| = %d; |Pi(X, Y)| = %d, 6|Pi| = %d' % (wA, nA, wY, nYZ, Pi, 6 * Pi)); break
    print('family %s, seed %d: %d multisets of twenty-four elements (twelve pairs) counted over all signings, no assertion failed; by modulus: %s' % (family, seed, cnt, ', '.join('Z_%d: %d' % kv for kv in sorted(bym.items()))))
    for key in mx: print('   largest %s met: %d at %s' % (key, mx[key][0], mx[key][1]))
    print('%d s' % (time.time() - t0))
