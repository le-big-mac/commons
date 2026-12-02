# Referee r1284a, second look: Remark V (moduli whose part prime to 3 is 5) computed again by a program of my own,
# and Remark Y over every placing.
# A structure is the multiset of the five triples (x_c, y_c, z_c) (elements of X, Y, Z in the class c modulo 5),
# with sums (12, 8, 4).  For a signing: s_X(c), s_Y(c), s_Z(c) the sums in the class c.
#   bad at 3^(j_0) 5 with (k1, k2):  s_X(c) - s_Z(c) = k1 and s_Y(c) - s_Z(c) = k2 for every c
#   N'(B): the five sums s_X(c) + s_Y(c) + s_Z(c) equal, not 0.
# Every number is a sum of products over the five classes of small tables.
import sys, time, itertools
from math import comb
import numpy as np

def C(m, s):
    """number of signings of m elements with sum s"""
    if (m + s) % 2 or abs(s) > m:
        return 0
    return comb(m, (m + s) // 2)

t0 = time.time()
triples = [(x, y, z) for x in range(13) for y in range(9) for z in range(5)]
triples.sort(reverse=True)
idx = {t: i for i, t in enumerate(triples)}
NT = len(triples)

def A(t, k1, k2):
    x, y, z = t
    return sum(C(z, s) * C(x, s + k1) * C(y, s + k2) for s in range(-4, 5))

KS = [(2, 0), (0, 2), (2, 2), (2, -2)]          # with the negatives: twice each
tabA = {k: np.array([A(t, *k) for t in triples], dtype=np.int64) for k in KS}
tabAneg = {k: np.array([A(t, -k[0], -k[1]) for t in triples], dtype=np.int64) for k in KS}
for k in KS:
    assert (tabA[k] == tabAneg[k]).all()        # a signing and its negative
TV = list(range(-24, 25))
tabT = {t: np.array([C(sum(tr), t) for tr in triples], dtype=np.int64) for t in TV if t != 0}
ALLK = [(a, b) for a in (-2, 0, 2) for b in (-2, 0, 2) if (a, b) != (0, 0)]
tabI = {}
for k1, k2 in ALLK:
    for s in range(-4, 5):
        if 3 * s + k1 + k2 != 0:
            tabI[(k1, k2, s)] = np.array([C(z, s) * C(x, s + k1) * C(y, s + k2) for (x, y, z) in triples], dtype=np.int64)

# every multiset of five triples with sums (12, 8, 4)
out = []
def rec(prev, left, rx, ry, rz, cur):
    if left == 1:
        t = (rx, ry, rz)
        if t <= prev:
            out.append(cur + [idx[t]])
        return
    for x in range(min(prev[0], rx), -1, -1):
        if x * left < rx:
            break
        for y in range(ry, -1, -1):
            if x == prev[0] and y > prev[1]:
                continue
            for z in range(rz, -1, -1):
                t = (x, y, z)
                if t > prev:
                    continue
                rec(t, left - 1, rx - x, ry - y, rz - z, cur + [idx[t]])
rec((12, 8, 4), 5, 12, 8, 4, [])
S = np.array(out, dtype=np.int32)
print('structures of 5 (multisets of five triples with sums 12, 8, 4): %d  [%d s]' % (len(S), time.time() - t0))
sys.stdout.flush()

def prod(tab):
    r = tab[S[:, 0]].copy()
    for j in range(1, 5):
        r *= tab[S[:, j]]
    return r

SX = 2 * prod(tabA[(2, 0)])
SY = 2 * prod(tabA[(0, 2)])
SZD = 2 * prod(tabA[(2, 2)]) + 2 * prod(tabA[(2, -2)])
SP = SX + SY + SZD
NP = np.zeros(len(S), dtype=np.int64)
for t in tabT:
    NP += prod(tabT[t])
IN = np.zeros(len(S), dtype=np.int64)
for key in tabI:
    IN += prod(tabI[key])
UN = SP + NP - IN
MN = np.minimum(SX, SY)
res = {'S_X': SX, 'S_Y': SY, 'S_ZD': SZD, "S'": SP, "S' u N'": UN, 'min(S_X, S_Y)': MN, "N'": NP, "S' n N'": IN, "S' + N'": SP + NP}
want = {'S_X': 7168, 'S_Y': 6336, 'S_ZD': 512, "S'": 7168, "S' u N'": 32512, 'min(S_X, S_Y)': 560}
for name, arr in res.items():
    i = int(arr.argmax())
    st = [triples[j] for j in S[i]]
    print('largest %-14s = %6d at the structure %s (there S_X %d, S_Y %d, S_ZD %d, N\' %d, in both %d)%s'
          % (name, int(arr[i]), st, int(SX[i]), int(SY[i]), int(SZD[i]), int(NP[i]), int(IN[i]),
             ('; the text has %d: %s' % (want[name], 'EQUAL' if want[name] == int(arr[i]) else 'DIFFERENT')) if name in want else ''))
for name in want:
    assert int(res[name].max()) == want[name], name
tot = 2704156 + 382536 + 66912 + int(UN.max())
print('the row on such a modulus: at most 2704156 + 382536 + 66912 + %d = %d; 3186660 - that = %d' % (int(UN.max()), tot, 3186660 - tot))
assert tot == 3186116
# how many structures have S' u N' above 31968 = 3186116 - 544 - (2704156 + 382536 + 66912) + ... : those within 544 of the largest
print('structures with |S\' u N\'| = the largest: %d; with min(S_X, S_Y) > 0: %d' % (int((UN == UN.max()).sum()), int((MN > 0).sum())))
# with the III° that such a structure allows the bound is cruder than needed; no more is claimed
# Remark Y: Y u Z one full group (4,2,2,2,2) on Z_5, every placing of Z (495): W_Y = 3960 + 594 a
els = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
E = np.array(list(itertools.product((1, -1), repeat=12)), dtype=np.int64)
cls = np.array([[1 if e == c else 0 for e in els] for c in range(5)], dtype=np.int64)
sums = E @ cls.T
npr = E[(sums == sums[:, :1]).all(axis=1) & (E.sum(axis=1) != 0)]
assert len(npr) == 8
nplace = 0
vals = {}
for Z in itertools.combinations(range(12), 4):
    a = sum(1 for i in Z if els[i] == 0)
    w = 0
    for th in npr:
        tau = -int(th[list(Z)].sum())
        w += C(12, tau)
    assert w == 3960 + 594 * a, (Z, a, w)
    vals[a] = w
    nplace += 1
print('Remark Y: one full group (4,2,2,2,2), every placing of Z (%d): W_Y = 3960 + 594 a holds; by a: %s' % (nplace, sorted(vals.items())))
print('%d s' % (time.time() - t0))
