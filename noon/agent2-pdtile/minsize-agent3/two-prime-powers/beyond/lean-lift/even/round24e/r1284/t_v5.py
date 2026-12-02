"""R1284, after the referees' reports: referee r1284b's computation over every structure of 5 (Remark V), made again
by a program of my own (the like of R1084's Statement V5 and its t_z15.py, which I did not open).
On a modulus whose part prime to 3 is 5, with x_c, y_c, z_c the numbers of elements of X, Y, Z in the class c modulo 5
and C(r; t) the number of signings of r elements of sum t: a signing is bad at 3^(j_0) 5 exactly if there are k1, k2 with
s_X(c) - s_Z(c) = k1 and s_Y(c) - s_Z(c) = k2 for all five c ((F1) at 3 with x = 1, and the minimal polynomial of a fifth
root); then k1, k2 are 0 or +-2, and S' is the set of the signings with (k1, k2) != (0, 0): S_X has (+-2, 0), S_Y has
(0, +-2), S_ZD has +-(2, 2) (the sums of X and Y equal) and +-(2, -2) (three different sums: X all of one sign, Y all of
the other).  For given (k1, k2) the number is the product over c of sum_s C(z_c; s) C(x_c; s + k1) C(y_c; s + k2).
N'(B) is the set of the signings with five equal class sums other than 0, and a signing of S' lies in N'(B) exactly if
s_Z(c) is the same for all c.
ASSERTED: over every structure (z up to the order of the five classes, x and y in every placing): |S_X| <= 7168,
|S_Y| <= 6336, |S_ZD| <= 512, |S'| <= 7168, |S' u N'| <= 32512, min(|S_X|, |S_Y|) <= 560, each with equality somewhere;
and on random structures on Z_15 the formulas equal the counts of pieces1284.py over all signings.
usage: t_v5.py SEED COUNT"""
import sys, random, time
from math import comb
import numpy as np
import pieces1284 as P


def Cs(r, t): return comb(r, (r + t) // 2) if (r + t) % 2 == 0 and abs(t) <= r else 0


def compositions(total, parts):
    if parts == 1:
        yield (total,); return
    for a in range(total + 1):
        for rest in compositions(total - a, parts - 1): yield (a,) + rest


KS = [(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2), (2, -2), (-2, 2)]
AS = {}
for zc in range(5):
    for k1, k2 in KS:
        for s in range(-4, 5):
            AS[(zc, k1, k2, s)] = np.array([[Cs(zc, s) * Cs(x, s + k1) * Cs(y, s + k2) for y in range(9)] for x in range(13)], dtype=np.int64)
A = {(zc, k1, k2): sum(AS[(zc, k1, k2, s)] for s in range(-4, 5)) for zc in range(5) for k1, k2 in KS}
CT = np.array([[Cs(nn, t) for t in range(-24, 25)] for nn in range(25)], dtype=np.int64)
X = np.array(list(compositions(12, 5))); Y = np.array(list(compositions(8, 5)))
assert len(X) == 1820 and len(Y) == 495


def evaluate(z):
    N = {}; inter = np.zeros((len(X), len(Y)), dtype=np.int64)
    for k in KS:
        m = np.ones((len(X), len(Y)), dtype=np.int64)
        for c in range(5): m = m * A[(z[c], k[0], k[1])][X[:, c][:, None], Y[:, c][None, :]]
        N[k] = m
        for s in range(-4, 5):
            if any(Cs(z[c], s) == 0 for c in range(5)): continue
            mm = np.ones((len(X), len(Y)), dtype=np.int64)
            for c in range(5): mm = mm * AS[(z[c], k[0], k[1], s)][X[:, c][:, None], Y[:, c][None, :]]
            inter += mm
    SX = N[(2, 0)] + N[(-2, 0)]; SY = N[(0, 2)] + N[(0, -2)]; SZD = N[(2, 2)] + N[(-2, -2)] + N[(2, -2)] + N[(-2, 2)]
    nc = X[:, None, :] + Y[None, :, :] + np.array(z)[None, None, :]
    NP = np.zeros((len(X), len(Y)), dtype=np.int64)
    for t in range(-24, 25):
        if t: NP += CT[nc, t + 24].prod(axis=2)
    return SX, SY, SZD, NP, inter, N[(2, -2)] + N[(-2, 2)]


t0 = time.time(); rng = random.Random(int(sys.argv[1])); ncheck = int(sys.argv[2])
shapes = [(4, 0, 0, 0, 0), (3, 1, 0, 0, 0), (2, 2, 0, 0, 0), (2, 1, 1, 0, 0), (1, 1, 1, 1, 0)]
mx = dict(SX=0, SY=0, SZD=0, Sp=0, U=0, mn=0, NP=0, D=0); where = {}; triples = 0; res_all = {}
for z in shapes:
    SX, SY, SZD, NP, inter, D = evaluate(z); res_all[z] = (SX, SY, SZD, NP, inter)
    Sp = SX + SY + SZD; U = Sp + NP - inter; mn = np.minimum(SX, SY); triples += SX.size
    for key, arr in (('SX', SX), ('SY', SY), ('SZD', SZD), ('Sp', Sp), ('U', U), ('mn', mn), ('NP', NP), ('D', D)):
        v = int(arr.max())
        if v > mx[key]:
            i, j = np.unravel_index(int(arr.argmax()), arr.shape); mx[key] = v; where[key] = (tuple(int(a) for a in X[i]), tuple(int(a) for a in Y[j]), z)
assert (mx['SX'], mx['SY'], mx['SZD'], mx['Sp'], mx['U'], mx['mn']) == (7168, 6336, 512, 7168, 32512, 560), mx
print('every structure of 5 (%d triples (x, y, z): z up to the order of the five classes, x and y in every placing): largest |S_X| = %d, |S_Y| = %d, |S_ZD| = %d, |S\'| = %d, |S\' u N\'| = %d, min(|S_X|, |S_Y|) = %d; largest |N\'(B)| = %d; largest number of signings of S\' with three different class sums: %d  [%d s]' % (
    triples, mx['SX'], mx['SY'], mx['SZD'], mx['Sp'], mx['U'], mx['mn'], mx['NP'], mx['D'], time.time() - t0))
for key, name in (('SX', '|S_X|'), ('SY', '|S_Y|'), ('SZD', '|S_ZD|'), ('U', "|S' u N'|"), ('mn', 'min(|S_X|, |S_Y|)')):
    print('   %s = %d at x = %s, y = %s, z = %s' % (name, mx[key], where[key][0], where[key][1], where[key][2]))
assert 2704156 + 382536 + 66912 + mx['U'] == 3186116
# the formulas against the whole count on Z_15: the five structures named above, then random structures that have a
# signing in S' (most random structures have none, and N' empty)
XL = list(map(tuple, X)); YL = list(map(tuple, Y))
todo = [(XL.index(where[k][0]), YL.index(where[k][1]), where[k][2]) for k in ('SX', 'SY', 'SZD', 'U', 'mn')]
done = 0; nonzero = 0
while done < ncheck:
    if todo: i, j, z = todo.pop(0)
    else:
        z = rng.choice(shapes); i = rng.randrange(len(X)); j = rng.randrange(len(Y))
        if int(res_all[z][0][i, j] + res_all[z][1][i, j] + res_all[z][2][i, j]) == 0: continue
    x, y = X[i], Y[j]
    rows = 1
    for v in list(x) + list(y) + list(z): rows *= v + 1
    if rows > 1500000: continue
    items = [((6 * c) % 15, int(x[c])) for c in range(5) if x[c]] + [((6 * c + 10) % 15, int(y[c])) for c in range(5) if y[c]] + [((6 * c + 5) % 15, int(z[c])) for c in range(5) if z[c]]
    res = P.pieces(items, 15)
    SX, SY, SZD, NP, inter = res_all[z]
    got = (res['SX'], res['SY'], res['SZD'], res['Np'], res['SpuNp']); want = (int(SX[i, j]), int(SY[i, j]), int(SZD[i, j]), int(NP[i, j]), int(SX[i, j] + SY[i, j] + SZD[i, j] + NP[i, j] - inter[i, j]))
    assert got == want, (items, got, want)
    done += 1; nonzero += got[0] + got[1] + got[2] > 0
    print('   Z_15, x = %s, y = %s, z = %s: |S_X|, |S_Y|, |S_ZD|, |N\'|, |S\' u N\'| = %s by the formulas and by the count over all signings' % (tuple(int(a) for a in x), tuple(int(a) for a in y), z, got), flush=True)
print('%d structures on Z_15 (%d of them with a signing in S\'): the formulas equal the counts; no assertion failed  [%d s]' % (done, nonzero, time.time() - t0))
