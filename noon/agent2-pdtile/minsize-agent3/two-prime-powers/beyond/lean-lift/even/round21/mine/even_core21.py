"""agent3, 30 November 2026.  Twenty-one elements on moduli 2L, L odd: can a multiset with 248462 bad signings be lifted with
twice as many?  The method of round19/mine/even_all19.py.  By Theorem 2 of the texts T21 and K21 of this round (claims, not
yet refereed when this was written) a multiset with 248462 has: two single elements of 3 (S3), four of 5 (S5), six of 7
(S7), twelve different elements, and nine further elements (K); the class of eleven of 11 is S3, S5 and five further
elements Y (of S7 or K); the class of nine of 13 is S3, S5 and three further elements Z, none of them in Y; the class of
five of 17 (T17) is any five elements; the class of three of 19 (T19) is three elements outside Y.  Its bad signings, as
sign vectors: E3, E5, E7 (S_p has one sign e and all signs add up to e*p); E357 (e_p on S_p, the nine of K add up to
e_3 + e_5 + e_7); F11() (the ten single elements of 11 have one sign v, the class of eleven adds up to v); F11(3,5)
(v on the ten, e_3 on S3, e_5 on S5, the five of Y add up to v + e_3 + e_5); F13() and F13(3,5) likewise with Z;
F17() (the sixteen single elements of 17 have v, the five add up to v); F19() likewise with the three.
On Z_(2L) a signing is bad iff it or its twist by the parities of the elements is bad modulo L (section 33 of the note); so
a lift by a parity pattern chi has 2*248462 - |Bad meet chi.Bad| bad signings.
Here: for every TYPE of (Y, Z) (how many of Y and of Z lie in S7), the CORE of the bad set (everything but F17 and F19,
248436 signings) and, by a Walsh transform, its overlap with its twist for every pattern; the least over the patterns other
than the two constant ones.  F17 and F19 have 26 signings, so the whole bad set has an overlap between that of the core
and that plus 52 + 26*... (it cannot be less than the core's).
usage: even_core21.py"""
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
t0 = time.time(); least_all = None
for a in range(0, 6):                      # how many of Y lie in S7
    Y = S7[:a] + K[:5 - a]
    restS7 = S7[a:]; restK = K[5 - a:]
    for b in range(0, 4):                  # how many of Z lie in S7
        if b > len(restS7) or 3 - b > len(restK): continue
        Z = restS7[:b] + restK[:3 - b]
        bad = core(Y, Z); n = int(bad.sum()); assert n == 248436, n
        ov = overlaps(bad); assert int(ov[0]) == n and int(ov[N - 1]) == n
        ov[0] = ov[N - 1] = 1 << 40
        m = int(ov.min()); where = np.nonzero(ov == m)[0]
        w = sorted(set(min(bin(int(k)).count('1'), M - bin(int(k)).count('1')) for k in where))
        print('type (Y in S7: %d, Z in S7: %d): the core has %d signings; least overlap with its twist over the patterns that are not constant: %d (for %d patterns; the numbers of elements they move, or of those they do not: %s; one: %s); %.0f s' % (a, b, n, m, len(where), w, pat(int(where[0])), time.time() - t0), flush=True)
        if least_all is None or m < least_all: least_all = m
print('the least over all types: %d; the whole bad set (with the 26 signings of F17 and F19) has at least this overlap' % least_all)
