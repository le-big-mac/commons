# Referee r20aa: Lemma Y20 against exact counts.  Twenty elements with the 3-split (16,2,2); all 2^20 signings,
# every divisor (cnt24.py).  Z(C), witnesses, Y(C) from their definitions.
import sys, random, time
import numpy as np
from math import comb
from cnt24 import *

def crt(res, mods):
    x, M = 0, 1
    for r, m in zip(res, mods):
        inv = pow(M, -1, m)
        x = x + M * (((r - x) * inv) % m)
        M *= m
    return x % M

FAILS = []
ROWS = []

def analyse(label, n, Cl):
    j1, cls = three_split(Cl, n)
    if [len(c) for c in cls] != [16, 2, 2]:
        return None
    C16, Q, Qp = cls
    Co = C16 + Q + Qp
    m = 20
    DIV = divisors(n)
    bad = {d: badset(Co, d) for d in DIV}
    E = [e for e in DIV if e % 3 != 0]
    F0 = bad[1]
    def chk(c, what):
        if not c:
            FAILS.append((label, what)); print('  FAIL', label, what, flush=True)
    chk(len(F0) == comb(20, 10), 'F0')
    ZII = []
    ZIII = []
    for d in DIV:
        j = vp(d, 3)
        if j == 0:
            continue
        e = d // 3 ** j
        b = bad[d]
        keep = np.ones(len(b), dtype=bool)
        for g in divisors(e):
            keep &= ~member(bad[g], b)
        if keep.any():
            chk(j >= j1, 'a witness below the split level')
            (ZII if j == j1 else ZIII).append((e, b[keep]))
    zii = uniq(np.concatenate([x for _, x in ZII])) if ZII else np.zeros(0, dtype=np.int64)
    ziii = uniq(np.concatenate([x for _, x in ZIII])) if ZIII else np.zeros(0, dtype=np.int64)
    Z = uniq(np.concatenate([zii, ziii]))
    sC = sigma(zii, m, 0, 16); sQ = sigma(zii, m, 16, 18); sQp = sigma(zii, m, 18, 20)
    eq = (sC == sQ) & (sQ == sQp)
    Y = zii[~eq]
    chk(bool((sQ[~eq] == sQp[~eq]).all()), 'sigma(Q) = sigma(Q\') on Y')
    chk(bool((sQ[~eq] != sC[~eq]).all()), 'tau != sigma(C16) on Y')
    # E(C): three equal sums other than 0
    allidx = np.arange(1 << 20, dtype=np.int64)
    a = sigma(allidx, m, 0, 16); b_ = sigma(allidx, m, 16, 18); c_ = sigma(allidx, m, 18, 20)
    Eset = allidx[(a == b_) & (b_ == c_) & (a != 0)]
    chk(len(Eset) == 22880, '|E(C)| = 22880')
    cover = uniq(np.concatenate([Eset, Y, ziii]))
    chk(bool(member(cover, Z).all()), 'W18 Lemma 1: Z in E u Y u Z_III')
    res = {'label': label, 'n': n, 'Z': len(Z), 'Y': len(Y), 'ZIII': len(ziii)}
    for name, AA, th in (('A', C16 + Q, (Y >> 2) ^ 3), ('Ap', C16 + Qp, (((Y >> 4) << 2) | (Y & 3)) ^ 3)):
        d = nprime_data(AA, n)
        chk(bool(member(d['Np'], th).all()), 'Y20(a) theta into N\' (%s)' % name)
        vals, cnt = np.unique(th, return_counts=True)
        chk(len(cnt) == 0 or int(cnt.max()) <= 2, 'Y20(a) at most two-to-one (%s)' % name)
        tw = vals[cnt >= 2]
        excidx = d['Np'][d['exc']]
        chk(bool(member(excidx, tw).all()), 'Y20(a) value taken twice in Exc (%s)' % name)
        chk(len(Y) <= len(d['Np']) + int(d['exc'].sum()), 'Y20(b) |Y| <= |N\'| + |Exc| (%s)' % name)
        chk(len(d['Np']) <= 544, 'T18 N18: |N\'| <= 544 (%s)' % name)
        chk(int(d['exc'].sum()) <= 34, 'R16a U18 (II): |Exc| <= 34 (%s)' % name)
        chk(len(d['Np']) + int(d['exc'].sum()) <= 544, 'Z20b St.1 / R16a I20(b): |N\'| + |Exc| <= 544 (%s)' % name)
        res['Np' + name] = len(d['Np']); res['exc' + name] = int(d['exc'].sum()); res['two' + name] = len(tw)
    chk(len(Y) <= 578, 'Y20(b) |Y| <= 578')
    chk(len(ziii) <= 8904, '|Z_III| <= 8904')
    chk(len(Z) <= 32362, 'Y20(c) |Z| <= 32362')
    res['Y<=544'] = len(Y) <= 544
    res['Z<=32328'] = len(Z) <= 32328
    ROWS.append(res)
    return res

BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
BY = [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]

def main():
    rng = random.Random(5)
    print(analyse("R16a's B_X", 15015, BX), flush=True)
    print(analyse("R16a's B_Y", 15015, BY), flush=True)
    n = 15015
    cnt = 0
    for i1 in range(12):
        for i2 in range(12, 18):
            p1, p2 = AX[i1], AX[i2]
            if (p1 - p2) % 55 == 0 or (p1 - p2) % 91 == 0:
                continue
            q = crt([p1 % 55, p2 % 91], [55, 91]); q2 = crt([p2 % 55, p1 % 91], [55, 91])
            C16 = [x for k, x in enumerate(AX) if k not in (i1, i2)]
            lift = lambda x, c: crt([c, x % 5005], [3, 5005])
            Cl = [lift(x, 0) for x in C16] + [lift(p1, 1), lift(p2, 1), lift(q, 2), lift(q2, 2)]
            r = analyse('A_X with Q = (%d, %d) crossed at 55 and 91' % (p1, p2), n, Cl)
            cnt += 1
            if r:
                print(r, flush=True)
            # a variant: one element of C16 moved
            Cl2 = list(Cl); Cl2[rng.randrange(16)] = lift(rng.randrange(5005), 0)
            r = analyse('the same with one element of C_16 moved', n, Cl2)
            if r:
                print(r, flush=True)
    print('RESULT: %d classes of twenty analysed, %d failures; largest |Y| %d, largest |N\'|+|Exc| %d, largest |Z| %d; with a value of theta taken twice: %d; |Y| above 544: %d' % (
        len(ROWS), len(FAILS), max(r['Y'] for r in ROWS), max(max(r['NpA'] + r['excA'], r['NpAp'] + r['excAp']) for r in ROWS),
        max(r['Z'] for r in ROWS), sum(1 for r in ROWS if r['twoA'] or r['twoAp']), sum(1 for r in ROWS if not r['Y<=544'])))

main()
