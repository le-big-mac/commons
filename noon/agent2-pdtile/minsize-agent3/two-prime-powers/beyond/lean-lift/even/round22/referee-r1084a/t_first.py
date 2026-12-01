import sys, cmath, random, time
import numpy as np
from rf_lib import *

t0 = time.time()
# 1. my criterion against direct evaluation in floating point (a check of the program, not a proof)
rnd = random.Random(5)
cases = 0; diff = 0
for n in (45, 63, 225, 315, 405, 1575, 3465, 2835, 15015):
    for _ in range(12):
        m = rnd.choice((4, 6, 8))
        pool = [rnd.randrange(n) for _ in range(rnd.choice((2, 3, 5, 8)))]
        C = [rnd.choice(pool) for _ in range(m)]
        S = signs(m)
        for d in divisors(n):
            z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in C])
            fl = np.abs(S @ z) < 1e-9
            ex = bad_mask(C, d)
            cases += 1
            if (fl != ex).any(): diff += 1
print("criterion against floating evaluation:", cases, "(multiset, divisor) cases,", diff, "differences")

def show_pair(name, n, X, Y):
    ix = info_class(X, n); iy = info_class(Y, n)
    P, P1 = pi_set(X, Y, n, ix['masks'], iy['masks'])
    sy = sums(len(Y))
    A = int(P[:, sy != 0].sum()); B = int(P[:, sy == 0].sum()); B1 = int(P1[:, sy == 0].sum())
    print(name, "n =", n, "X", X, "Y", Y)
    print("   X split", ix['split'], "j_X", ix['j'], "|N'(X)|", int(ix['Np'].sum()), "|O*(X)|", int(ix['Ostar'].sum()),
          "; Y split", iy['split'], "j_Y", iy['j'], "|O(Y)|", int(iy['O'].sum()), "levels", sorted(set(iy['levels_of'].values())),
          "|W(Y)|", int(iy['W'].sum()), "W at v", sorted(iy['Wv']))
    print("   |Pi| =", int(P.sum()), " type A", A, " type B", B, " of them B1 (a common d with v < j_X)", B1)
    return int(P.sum())

# 2. the text's pair with 2932, and its pairs with 2928, 2916, and the author's pair with 2956
show_pair("text 2932:", 81, [0, 0, 1, 1, 2, 2, 9, 9, 18, 18], [44, 44, 47, 47, 50, 50, 50, 50])
show_pair("text 2928:", 81, [0, 0, 3, 3, 6, 6, 27, 27, 54, 54], [75, 75, 75, 75, 76, 76, 77, 77])
show_pair("text 2916:", 243, [0, 0, 1, 1, 2, 2, 4, 4, 7, 7], [80, 80, 143, 143, 161, 161, 179, 206])
show_pair("text 2956:", 2835, [0, 0, 504, 504, 756, 756, 1512, 1512, 1953, 1953], [7, 652, 1057, 1702, 2107, 2107, 2107, 2437])

# 3. Fact W8: built multisets of eight elements, (4,2,2) with four orientation patterns at four primes; (6,2) the like
def built422(primes, k3, const=()):
    # classes: C4 = 0, P = 1, P' = 2 modulo 3, each class constant modulo 3^k3; a = 0, b = 1 modulo each prime
    # prime i: orientation of P' against P: same for i = 0, 1, opposite for i = 2, 3; the odd element of C4: b for i even, a for i odd
    Y = []
    def el(r3, rs):
        return crt([(r3, 3**k3)] + [(r, p) for r, p in zip(rs, primes)] + [(0, c) for c in const])
    P = [el(1, [0] * len(primes)), el(1, [1] * len(primes))]
    Pp = [el(2, [0 if i < 2 else 1 for i in range(len(primes))]), el(2, [1 if i < 2 else 0 for i in range(len(primes))])]
    C4 = [el(0, [0 if i % 2 == 0 else 1 for i in range(len(primes))]) for _ in range(3)] + [el(0, [1 if i % 2 == 0 else 0 for i in range(len(primes))])]
    return C4 + P + Pp

for primes in ((5,), (5, 7), (5, 7, 11), (5, 7, 11, 13)):
    n = 3 * math.prod(primes)
    Y = built422(primes, 1)
    iy = info_class(Y, n)
    print("built (4,2,2) on Z_%d" % n, Y, ": split", iy['split'], "j_Y", iy['j'], "|W(Y)| =", int(iy['W'].sum()), "at v", sorted(iy['Wv']),
          "|O(Y)|", int(iy['O'].sum()), "levels", sorted(set(iy['levels_of'].values())))

def built62(primes):
    # K6 = 0 modulo 3 with pairs 0, 3, 6 modulo 9; P = two equal elements, 1 modulo 3
    n = 9 * math.prod(primes)
    def el(r9, rs): return crt([(r9, 9)] + [(r, p) for r, p in zip(rs, primes)])
    K = []
    for t in range(3):
        o = [0] * len(primes)
        for i in range(len(primes)):
            if t == 1 and i in (1, 3): o[i] = 1
            if t == 2 and i in (2, 3): o[i] = 1
        K += [el(3 * t, o), el(3 * t, [1 - x for x in o])]
    P = [el(1, [0] * len(primes))] * 2
    return n, K + P

for primes in ((5, 7), (5, 7, 11, 13)):
    n, Y = built62(primes)
    iy = info_class(Y, n)
    print("built (6,2) on Z_%d" % n, Y, ": split", iy['split'], "j_Y", iy['j'], "|W(Y)| =", int(iy['W'].sum()), "at v", sorted(iy['Wv']),
          "|O(Y)|", int(iy['O'].sum()), "levels", sorted(set(iy['levels_of'].values())))

# 4. a pair for 2992: N'(X) not empty, Y (4,2,2) with four patterns at 7, 11, 13, 17, constant modulo 5, j_Y = 1 < j_X = 2 < j_6 = 3
primes = (7, 11, 13, 17)
n = 27 * 5 * math.prod(primes)
Y = built422(primes, 3, const=(5,))
X = []
for i, r27 in enumerate((0, 9, 18, 3, 6)):
    x = crt([(r27, 27), (i, 5)] + [(0, p) for p in primes])
    X += [x, x]
v = show_pair("built for 2992:", n, X, Y)
print("seconds", round(time.time() - t0, 1))
