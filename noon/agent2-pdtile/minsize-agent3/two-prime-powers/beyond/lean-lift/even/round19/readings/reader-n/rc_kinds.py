"""Item 2 of the brief: my own list of the kinds of multisets of nineteen elements with the eight conditions of T19's
Theorem 2, and for each kind the bad set of a multiset BUILT for it, counted from the definition (rc_lib), and the least
overlap of that set with its twists.

Positions: S_3 = {0,1}, S_5 = {2..5}, S_7 = {6..11}, the seven further elements F = {12..18}.  A kind is given by
X (the three elements that complete the class of nine of 11: T_11 = S_3 + S_5 + X), z (T_13 = S_3 + S_5 + {z}) and the
part at 17.  Two are the same up to renaming iff every region of the Venn diagram of the named sets has the same size:
the key is (the sorted list of the codes of all elements, the sorted codes of the elements of the part at 17), where the
code of an element is (its set among S_3, S_5, S_7, F) + 4*(it is in X) + 8*(it is z).  ALL choices are gone through and
sorted by key (no hand-made list of representatives).

modes:  T2  the eight conditions (z not in X; a class of three of 17)
        A   (i) to (vii) and NOT (viii) (z in X)                                  [T19's Proposition T2' (2a): 65524]
        B   (i) to (vi), (viii); 17^2: seventeen single subclasses, two outside elements in one class  [(2b): 65524]
        C   as B but the two outside elements in two classes modulo 289                               [65520]
        N   (i) to (vi), (viii); the modulus prime to 17                                              [65520]
        D   as B but NOT (viii) (z in X)                                                              [65522 by T2' (1)]
        E   as N but NOT (viii) (z in X)                                                              [65518 by T2' (1)]
usage:  rc_kinds.py list MODE            the number of kinds
        rc_kinds.py run MODE k K SEED [liftall]   kinds number i with i % K == k
"""
import sys, time, itertools, random, json
from math import gcd
import numpy as np
import rc_lib as L

M = 19
U = [0, 1]
S5 = [2, 3, 4, 5]
S7 = list(range(6, 12))
F = list(range(12, 19))
BASE = [0] * 2 + [1] * 4 + [2] * 6 + [3] * 7
ALL1 = (1 << M) - 1


def list_kinds(mode):
    kinds = {}
    total = 0
    rest = list(range(6, 19))
    k17 = {'T2': 3, 'A': 3, 'B': 2, 'C': 2, 'D': 2, 'N': 0, 'E': 0}[mode]
    for X in itertools.combinations(rest, 3):
        zs = X if mode in ('A', 'D', 'E') else [j for j in rest if j not in X]
        for z in zs:
            code = [BASE[j] + 4 * (j in X) + 8 * (j == z) for j in range(M)]
            allc = tuple(sorted(code))
            for T in itertools.combinations(range(M), k17):
                key = (allc, tuple(sorted(code[j] for j in T)))
                total += 1
                if key not in kinds:
                    kinds[key] = [X, z, T, 0]
                kinds[key][3] += 1
    return kinds, total


def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n, n


def build(X, z, T, mode, rng):
    def single(p, big):
        others = [j for j in range(M) if j not in big]
        assert len(others) == p - 1
        perm = list(range(1, p))
        rng.shuffle(perm)
        r = [0] * M
        for j, v in zip(others, perm):
            r[j] = v
        return r
    res = {3: single(3, [j for j in range(M) if j not in U]), 5: single(5, [j for j in range(M) if j not in S5]),
           7: single(7, [j for j in range(M) if j not in S7]), 11: single(11, U + S5 + list(X)), 13: single(13, U + S5 + [z])}
    mods = [3, 5, 7, 11, 13]
    if mode in ('T2', 'A'):
        res[17] = single(17, list(T))
        mods.append(17)
    elif mode in ('B', 'C', 'D'):
        r = [0] * M
        others = [j for j in range(M) if j not in T]
        perm = list(range(17))
        rng.shuffle(perm)
        for j, v in zip(others, perm):
            r[j] = 17 * v
        c = rng.randrange(1, 17) + 17 * rng.randrange(17)
        r[T[0]] = c
        r[T[1]] = c if mode in ('B', 'D') else (rng.randrange(1, 17) + 17 * ((c // 17 + 1 + rng.randrange(16)) % 17))
        if mode == 'C':
            assert r[T[0]] != r[T[1]] and r[T[0]] % 17 and r[T[1]] % 17
        res[289] = r
        mods.append(289)
    B = []
    for j in range(M):
        b, n = crt([res[q][j] for q in mods], mods)
        B.append(b)
    s = rng.randrange(n)
    u = rng.randrange(1, n)
    while gcd(u, n) != 1:
        u = rng.randrange(1, n)
    return [(u * b + s) % n for b in B], n


SG = L.signs(M)
TOT = L.sign_sums(M)


def ssum(idx):
    return SG[:, list(idx)].astype(np.int16).sum(axis=1)


def const(idx, v):
    return np.all(SG[:, list(idx)] == v, axis=1)


def comp(S):
    return [j for j in range(M) if j not in S]


def described(X, z, T, mode):
    """the sets of T19's Theorem 2 as conditions on the signs (E_p, E_357, F_q(empty), F_q({3,5})), written from the text"""
    def E(S):
        s = ssum(comp(S))
        return (const(S, 1) & (s == 1)) | (const(S, -1) & (s == -1))

    def F35(S, free):
        o = np.zeros(1 << M, dtype=bool)
        sf = ssum(free)
        for v, a, b in itertools.product((1, -1), repeat=3):
            o |= const(S, v) & const(U, a) & const(S5, b) & (sf == v + a + b)
        return o
    sets = {'3': E(U), '5': E(S5), '7': E(S7)}
    o = np.zeros(1 << M, dtype=bool)
    sF = ssum(F)
    for a, b, c in itertools.product((1, -1), repeat=3):
        o |= const(U, a) & const(S5, b) & const(S7, c) & (sF == a + b + c)
    sets['3.5.7'] = o
    T11 = U + S5 + list(X)
    sets['11'] = E(comp(T11))
    sets['3.5.11'] = F35(comp(T11), list(X))
    T13 = U + S5 + [z]
    sets['13'] = E(comp(T13))
    sets['3.5.13'] = F35(comp(T13), [z])
    if mode in ('T2', 'A'):
        sets['17'] = E(comp(T))
    elif mode in ('B', 'D'):
        sets['17'] = (const(comp(T), 1) | const(comp(T), -1)) & (ssum(T) == 0)
    return sets


def lift(B, n, t):
    return [b if (b % 2) == ((t >> j) & 1) else b + n for j, b in enumerate(B)]


if __name__ == '__main__':
    what, mode = sys.argv[1], sys.argv[2]
    t0 = time.time()
    kinds, total = list_kinds(mode)
    keys = sorted(kinds)
    if what == 'list':
        print('mode %s: %d choices gone through, %d kinds (keys); the sizes of the kinds add up to %d; %.0f s'
              % (mode, total, len(keys), sum(v[3] for v in kinds.values()), time.time() - t0))
        sys.exit(0)
    k, K, seed = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    liftall = len(sys.argv) > 6
    rng = random.Random(seed * 1000 + k)
    for i, key in enumerate(keys):
        if i % K != k:
            continue
        X, z, T, size = kinds[key]
        t1 = time.time()
        B, n = build(X, z, T, mode, rng)
        mask, per = L.bad_mask(B, n)
        cnt = int(mask.sum())
        sets = described(X, z, T, mode)
        un = np.zeros(1 << M, dtype=bool)
        for s in sets.values():
            un |= s
        ov = L.overlaps(mask)
        assert ov[0] == cnt and ov[ALL1] == cnt
        ov2 = ov.copy()
        ov2[0] = ov2[ALL1] = 1 << 40
        least = int(ov2.min())
        arg = np.flatnonzero(ov2 == least)
        rec = {'i': i, 'mode': mode, 'key': [list(key[0]), list(key[1])], 'X': list(X), 'z': z, 'T': list(T), 'orbit': size,
               'n': n, 'B': B, 'count': cnt, 'described': int(un.sum()), 'equal': bool(np.array_equal(un, mask)),
               'sizes': {a: int(s.sum()) for a, s in sets.items()}, 'divs': {str(d): int(per[d].size) for d in sorted(per)},
               'least': least, 'npat': int(arg.size), 'pat': int(arg[0])}
        if liftall or least <= 48 or i % 5 == 0 or 2 * cnt - least > 131008:
            t = int(arg[0])
            B2 = lift(B, n, t)
            m2, p2 = L.bad_mask(B2, 2 * n)
            rec['lift'] = B2
            rec['liftcount'] = int(m2.sum())
            rec['liftpred'] = 2 * cnt - least
        rec['sec'] = round(time.time() - t1, 1)
        print(json.dumps(rec))
        sys.stdout.flush()
