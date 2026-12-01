"""R1084, after the reports: the second referee's item 1 made again by a program of mine.  On a modulus 3^k * 5 the sets
S_X, S_Y, S_ZD and N'(B) of a multiset with first split (10,8,4) depend only on the numbers x_c, y_c, z_c of elements of
X, Y, Z in the five classes c modulo 5: a signing is bad at 3^(j_0) * 5 exactly if s_X(c) - s_Z(c) = k1 and
s_Y(c) - s_Z(c) = k2 for all c ((F1) at 3 with a root of order 5), and bad at 5 exactly if the five class sums are equal.
So each count is a product over the five classes.  EVERY structure is taken up to a permutation of the five classes
(z as a partition of 4 in at most five parts, x and y all compositions of 10 and of 8 in five parts).  First the
formulas are held against the definition (t_row.analyse) on random multisets of Z_15."""
import itertools, random, sys
from math import comb
import numpy as np
import t_row


def C(n, t):
    return comb(n, (n + t) // 2) if (n + t) % 2 == 0 and abs(t) <= n else 0


F = np.zeros((11, 9, 5, 5, 5), dtype=np.int64)      # F[x, y, z, k1 + 2, k2 + 2]
for x in range(11):
    for y in range(9):
        for z in range(5):
            for k1 in (-2, 0, 2):
                for k2 in (-2, 0, 2):
                    F[x, y, z, k1 + 2, k2 + 2] = sum(C(z, s) * C(x, s + k1) * C(y, s + k2) for s in range(-z, z + 1))


def comps(total, parts=5):
    return [c for c in itertools.product(range(total + 1), repeat=parts) if sum(c) == total]


def counts(x, y, z):
    f = lambda k1, k2: int(np.prod([F[x[c], y[c], z[c], k1 + 2, k2 + 2] for c in range(5)]))
    SX = f(2, 0) + f(-2, 0); SY = f(0, 2) + f(0, -2); SZD = f(2, 2) + f(-2, -2) + f(2, -2) + f(-2, 2)
    NP = sum(int(np.prod([C(x[c] + y[c] + z[c], t) for c in range(5)])) for t in range(-22, 23) if t)
    return SX, SY, SZD, NP


rng = random.Random(7); k = 0
for trial in range(8):
    while True:
        x = rng.choice(comps(5)); y = rng.choice(comps(4)); z = rng.choice(comps(2))
        x, y, z = [2 * a for a in x], [2 * a for a in y], [2 * a for a in z]
        if trial % 2 == 0: break
        i, j = rng.sample(range(5), 2)
        if x[i] and y[i]: x[i] -= 1; x[j] += 1; y[i] -= 1; y[j] += 1; break
    B = [next(b for b in range(15) if b % 3 == r and b % 5 == c) for r, v in ((0, x), (1, y), (2, z)) for c in range(5) for _ in range(v[c])]
    r = t_row.analyse(15, B); got = counts(x, y, z)
    assert got == (r['SX'], r['SY'], r['SZD'], r['Np']), (x, y, z, got, r)
    k += 1
print('the product formulas against the definition: %d random multisets of Z_15, equal in each' % k)
XS = np.array(comps(10)); YS = np.array(comps(8)); best = {}; nstruct = 0
ZS = [(4, 0, 0, 0, 0), (3, 1, 0, 0, 0), (2, 2, 0, 0, 0), (2, 1, 1, 0, 0), (1, 1, 1, 1, 0)]
G = np.array([[C(n, t) for t in range(-22, 23)] for n in range(23)], dtype=np.int64)
big = {'S_X': (0, None), 'S_Y': (0, None), 'S_ZD': (0, None), "S'": (0, None), "S' + N'": (0, None), "S' beside N' = 7692": (0, None), "S' beside N' > 7000": (0, None), "N'": (0, None)}
for z in ZS:
    def prod(k1, k2):
        P = np.ones((len(XS), len(YS)), dtype=np.int64)
        for c in range(5): P *= F[:, :, z[c], k1 + 2, k2 + 2][XS[:, c]][:, YS[:, c]]
        return P
    SX = prod(2, 0) + prod(-2, 0); SY = prod(0, 2) + prod(0, -2); SZD = prod(2, 2) + prod(-2, -2) + prod(2, -2) + prod(-2, 2)
    N = XS[:, None, :] + YS[None, :, :] + np.array(z)[None, None, :]
    NP = np.zeros((len(XS), len(YS)), dtype=np.int64)
    for t in range(-22, 23):
        if t:
            P = np.ones_like(NP)
            for c in range(5): P *= G[N[:, :, c], t + 22]
            NP += P
    Sp = SX + SY + SZD; nstruct += Sp.size
    for name, A in (('S_X', SX), ('S_Y', SY), ('S_ZD', SZD), ("S'", Sp), ("S' + N'", Sp + NP), ("S' beside N' = 7692", np.where(NP == 7692, Sp, -1)), ("S' beside N' > 7000", np.where(NP > 7000, Sp, -1)), ("N'", NP)):
        i, j = np.unravel_index(np.argmax(A), A.shape)
        if int(A[i, j]) > big[name][0]: big[name] = (int(A[i, j]), 'x = %s, y = %s, z = %s: S_X %d, S_Y %d, S_ZD %d, N\' %d' % (tuple(XS[i]), tuple(YS[j]), z, SX[i, j], SY[i, j], SZD[i, j], NP[i, j]))
print('%d structures (every structure of 5 of the row, up to a permutation of the five classes)' % nstruct)
for name, (v, where) in big.items(): print('largest %s: %d   (%s)' % (name, v, where))
assert big["S' + N'"][0] == 8128 and big['S_X'][0] == 1792 and big['S_Y'][0] == 1680 and big['S_ZD'][0] == 128 and big["S'"][0] == 1792 and big["N'"][0] == 7692
print('asserted: on a modulus 3^k * 5, |S_X| <= 1792, |S_Y| <= 1680, |S_ZD| <= 128, |S\'| <= 1792, |N\'(B)| <= 7692 and |S\'| + |N\'(B)| <= 8128, each attained')
