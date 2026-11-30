"""agent3, 30 November 2026.  As even_core21.py, for the multisets of T21's Proposition T2 (a) with (j, h) = (1, 0): the
conditions (i) to (viii) with ONE of the three further elements of the class of nine of 13 inside the class of eleven of
11.  The eight sets of even_core21.py are bad for such a multiset too (T21's account; two signings lie in two of them, so
their union has 248434); for every type (how many of Y lie in S7; whether the shared element z0 is of S7 or not; how many
of the two other elements of Z lie in S7) the least overlap of that union with its twist over the parity patterns that
are not constant.  Made to redo, with my own program, a count of the reader of section 37's numbers (29 types, least 52).
usage: even_core21a.py"""
import sys, time, itertools
import numpy as np
M = 21; N = 1 << M
S3, S5, S7, K = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11], list(range(12, 21))
idx = np.arange(N, dtype=np.int64)
SGN = (1 - 2 * ((idx[:, None] >> np.arange(M)[None, :]) & 1)).astype(np.int8)        # bit i set = sign - on element i
TOT = SGN.sum(axis=1, dtype=np.int16)
def ssum(T): return SGN[:, list(T)].sum(axis=1, dtype=np.int16)
def const(T, e): return (SGN[:, list(T)] == e).all(axis=1)
def core(Y, Z):
    T11 = S3 + S5 + list(Y); S11 = [i for i in range(M) if i not in T11]
    T13 = S3 + S5 + list(Z); S13 = [i for i in range(M) if i not in T13]
    bad = np.zeros(N, dtype=bool)
    for e in (1, -1):
        for Sp, p in ((S3, 3), (S5, 5), (S7, 7)): bad |= const(Sp, e) & (TOT == e * p)
    sK = ssum(K)
    for e3, e5, e7 in itertools.product((1, -1), repeat=3): bad |= const(S3, e3) & const(S5, e5) & const(S7, e7) & (sK == e3 + e5 + e7)
    s11, sY, s13, sZ = ssum(T11), ssum(Y), ssum(T13), ssum(Z)
    for v in (1, -1):
        c11 = const(S11, v); c13 = const(S13, v)
        bad |= c11 & (s11 == v); bad |= c13 & (s13 == v)
        for e3, e5 in itertools.product((1, -1), repeat=2):
            bad |= c11 & const(S3, e3) & const(S5, e5) & (sY == v + e3 + e5)
            bad |= c13 & const(S3, e3) & const(S5, e5) & (sZ == v + e3 + e5)
    return bad
def wht(a):
    a = a.copy(); h = 1
    while h < N:
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def overlaps(bad):
    """for every pattern chi (as a mask of the elements whose sign it changes): |bad meet chi.bad|"""
    c = wht(bad.astype(np.int64)); return wht(c * c) // N
def pat(k): return ''.join('-' if k >> i & 1 else '+' for i in range(M))
t0 = time.time(); least_all = None; ntypes = 0
for a in range(0, 6):                      # how many of Y lie in S7
    Y = S7[:a] + K[:5 - a]
    restS7 = S7[a:]; restK = K[5 - a:]
    for where_z0, z0 in (('S7', S7[0] if a >= 1 else None), ('K', K[0] if a <= 4 else None)):
        if z0 is None: continue
        for b in range(0, 3):              # how many of the two other elements of Z lie in S7
            if b > len(restS7) or 2 - b > len(restK): continue
            Z = [z0] + restS7[:b] + restK[:2 - b]; assert len(set(Z) & set(Y)) == 1 and len(Z) == 3
            bad = core(Y, Z); n = int(bad.sum()); assert n == 248434, n
            ov = overlaps(bad); assert int(ov[0]) == n and int(ov[N - 1]) == n
            ov[0] = ov[N - 1] = 1 << 40
            m = int(ov.min()); ntypes += 1
            print('type (Y in S7: %d; the shared element in %s; the other two of Z in S7: %d): the union has %d signings; least overlap with its twist over the patterns that are not constant: %d; %.0f s' % (a, where_z0, b, n, m, time.time() - t0), flush=True)
            if least_all is None or m < least_all: least_all = m
print('types: %d; the least over all types: %d; so a lift of a multiset of this family to twice an odd modulus has at most 2*248460 - %d = %d bad signings' % (ntypes, least_all, least_all, 2 * 248460 - least_all))
