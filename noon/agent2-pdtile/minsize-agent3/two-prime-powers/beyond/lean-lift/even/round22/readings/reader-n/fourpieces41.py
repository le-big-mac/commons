# The four pieces of the record's count by the definitions of R18a's part 1 ("The row" and Proposition 1), exact integers;
# and exact counts and the structure of the box for the three multisets with 836930 that R18a names.
import sys, time
import numpy as np
from badlib import rows_at, kernel_mask, divisors

t0 = time.time()
N = 93555
REC = sorted([19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047] * 2)
R20 = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941,
       42306, 31348, 31348, 18713, 18713]
R22 = R20[:18] + [31348, 48358, 18713, 1703]
m = 22
SG = np.empty((1 << m, m), dtype=np.int8)                       # 4M x 22: the sign of position i in signing number x
_idx = np.arange(1 << m, dtype=np.int32)
for _i in range(m):
    SG[:, _i] = 1 - 2 * ((_idx >> _i) & 1)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

def split(B):
    for j in range(1, 6):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None, [list(range(len(B)))]

def groups5(B):
    # the level i of 5 at which B first meets more than one class, with the class sizes there
    for i in range(1, 3):
        if N % 5 ** i:
            break
        cl = {}
        for k, b in enumerate(B):
            cl.setdefault(b % 5 ** i, []).append(k)
        if len(cl) > 1:
            return i, cl
    return None, {}

def pieces(name, B):
    j0, classes = split(B)
    sizes = tuple(len(c) for c in classes)
    print("==", name, sorted(B), " different values:", len(set(B)))
    print("   first split", sizes, "at level", j0)
    F0 = None
    Nn = np.zeros(1 << m, dtype=bool); II = Nn.copy(); III = Nn.copy(); LOW = Nn.copy(); ALL = Nn.copy()
    for d in divisors(N):
        mk = kernel_mask(rows_at(B, d), m)
        ALL |= mk
        v = v3(d)
        if d == 1:
            F0 = mk.copy()
        if v == 0:
            Nn |= mk
        elif v < j0:
            LOW |= mk
        elif v == j0:
            II |= mk
        else:
            III |= mk
    total = int(ALL.sum())
    print("   bad signings (exact):", total, " sum 0:", int(F0.sum()))
    Np = Nn & ~F0
    print("   signings bad at a d with 0 < v_3(d) < j_0 that are not in N:", int((LOW & ~Nn).sum()))
    if sizes != (18, 2, 2):
        return
    C, P, P2 = classes
    sC = SG[:, C].sum(axis=1); sP = SG[:, P].sum(axis=1); sP2 = SG[:, P2].sum(axis=1)
    eq = (sC == sP) & (sP == sP2)
    IIo = II & ~F0
    T = IIo & eq
    Sp = IIo & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    print("   |T| = %d  |S'| = %d  |S| = %d  |W| = %d  |N'(B)| = %d" % (int(T.sum()), int(Sp.sum()), int(S.sum()), int(W.sum()), int(Np.sum())))
    print("   |T| + |W| + |S| + |N'| = %d ; |T u S u W u N'| = %d ; bad outside sum 0 = %d ; is Bad \\ F_0 inside the union: %s" % (
        int(T.sum()) + int(W.sum()) + int(S.sum()) + int(Np.sum()), int((T | S | W | Np).sum()), total - int(F0.sum()),
        bool(np.all(~(ALL & ~F0) | (T | S | W | Np)))))
    print("   pairwise overlaps T&S, T&W, T&N', S&W, S&N', W&N':", int((T & S).sum()), int((T & W).sum()), int((T & Np).sum()),
          int((S & W).sum()), int((S & Np).sum()), int((W & Np).sum()))
    # X_W: the signings of C that are parts of signings of W
    idx = np.flatnonzero(W)
    key = np.zeros(idx.size, dtype=np.int64)
    for t, i in enumerate(C):
        key |= ((idx >> i) & 1) << t
    print("   X_W =", np.unique(key).size, " 4*X_W =", 4 * np.unique(key).size)
    # the box: one full group (6,4,4,4,4) at a level of 5 whose two classes of two fill one of its classes of four
    i5, cl5 = groups5(B)
    sz5 = sorted((len(v) for v in cl5.values()), reverse=True)
    pp = set(P) | set(P2)
    fills = any(set(v) == pp for v in cl5.values())
    print("   at 5: first level", i5, "class sizes", sz5, " the two classes of two together are one of its classes:", fills)
    print("   time %.1f" % (time.time() - t0), flush=True)

pieces("the record", REC)
pieces("R22''' (1): twenty different values", R20)
pieces("R22''' (2): twenty-two different values", R22)
# the record modulo 8505 (R22''' (3): 836928 occurs on Z_8505)
N = 8505
pieces("the record modulo 8505, on Z_8505", sorted(b % 8505 for b in REC))
