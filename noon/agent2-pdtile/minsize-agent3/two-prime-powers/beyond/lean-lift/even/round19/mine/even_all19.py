"""agent3, 30 November 2026.  Nineteen elements on even moduli, all kinds at once (the method of
seventeen/mine/even_all17.py).  By T19's Theorem 2 (if it stands) a multiset with 65526 bad signings on an odd modulus
has: two single elements of 3 (S3), four of 5 (S5), six of 7 (S7), twelve different elements, and seven further
elements (K); the class of nine of 11 is S3, S5 and three further elements A (of S7 or K), the ten others single; the
class of seven of 13 is S3, S5 and one further element z, which is NOT in the class of nine of 11; the class of three
of 17 (T17) is any three elements; nothing is asked at 19.  Its bad signings, as sign vectors, are then (the text's
Theorem 2 with Propositions M1 and M2):
 E3, E5, E7 (S_p has one sign e and all signs add up to e*p); E357 (e_p on S_p for p = 3, 5, 7, the seven of K add up
 to e_3 + e_5 + e_7); F11() (the ten single elements of 11 have one sign v, the class of nine adds up to v);
 F11(3,5) (v on the ten, e_3 on S3, e_5 on S5, the three of A add up to v + e_3 + e_5); F13() (the twelve single
 elements of 13 have v, the class of seven adds up to v); F13(3,5) (v on the twelve, e_3 on S3, e_5 on S5,
 z = v + e_3 + e_5 where that is a sign); F17() (the sixteen single elements of 17 have v, the three add up to v).
The freedom, up to renaming the elements within S3, S5, S7, K: how many of A lie in S7; whether z lies in S7 or in K;
which cells the three elements of T17 lie in.
On Z_(2L), L odd, a signing is bad iff it or its twist by the parities of the elements is bad modulo L; so the lift by
a parity pattern chi has 2*65526 - |Bad meet chi.Bad| bad signings.  For every kind: the bad set, its size (it must be
65526), and by a Walsh transform the least overlap over the patterns other than the two constant ones.
usage: even_all19.py check        (one kind only: the picture's multiset; its described set against a count by a test)
       even_all19.py all          (every kind)"""
import sys, time, itertools, collections
import numpy as np
M = 19; N = 1 << M
S3, S5, S7, K = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11], [12, 13, 14, 15, 16, 17, 18]
idx = np.arange(N, dtype=np.int64)
SGN = (1 - 2 * ((idx[:, None] >> np.arange(M)[None, :]) & 1)).astype(np.int8)        # bit i set = sign - on element i
TOT = SGN.sum(axis=1, dtype=np.int16)
def ssum(T): return SGN[:, list(T)].sum(axis=1, dtype=np.int16)
def const(T, e): return (SGN[:, list(T)] == e).all(axis=1)
def bad_set(A, z, T17):
    """the bad signings of the kind (A: the three further elements of the class of nine of 11; z; T17), as a mask"""
    T11 = S3 + S5 + list(A); S11 = [i for i in range(M) if i not in T11]
    T13 = S3 + S5 + [z];     S13 = [i for i in range(M) if i not in T13]
    S17 = [i for i in range(M) if i not in T17]
    bad = np.zeros(N, dtype=bool)
    for e in (1, -1):
        for Sp, p in ((S3, 3), (S5, 5), (S7, 7)): bad |= const(Sp, e) & (TOT == e * p)
    sK = ssum(K)
    for e3, e5, e7 in itertools.product((1, -1), repeat=3): bad |= const(S3, e3) & const(S5, e5) & const(S7, e7) & (sK == e3 + e5 + e7)
    s11, sA, s13, s17 = ssum(T11), ssum(A), ssum(T13), ssum(T17)
    for v in (1, -1):
        bad |= const(S11, v) & (s11 == v); bad |= const(S13, v) & (s13 == v); bad |= const(S17, v) & (s17 == v)
        for e3, e5 in itertools.product((1, -1), repeat=2):
            bad |= const(S11, v) & const(S3, e3) & const(S5, e5) & (sA == v + e3 + e5)
            if abs(v + e3 + e5) == 1: bad |= const(S13, v) & const(S3, e3) & const(S5, e5) & (SGN[:, z] == v + e3 + e5)
    return bad
def wht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def least_overlap(bad):
    F = wht(bad); ov = wht(F * F) // N; assert ov[0] == ov[N - 1] == int(bad.sum())
    inner = ov[1:N - 1]; m = int(inner.min()); return m, int((inner == m).sum()), int(np.argmin(inner)) + 1
def pat(c): return ''.join('-' if (c >> i) & 1 else '+' for i in range(M))
def kinds():
    """one (A, z, T17) for every kind, up to renaming the elements within S3, S5, S7 and K"""
    out = []
    for j in range(4):                                   # how many of A lie in S7
        A = S7[:j] + K[:3 - j]
        for zc in ('S7', 'K'):
            rest = [i for i in (S7 if zc == 'S7' else K) if i not in A]
            if not rest: continue
            z = rest[0]
            cells = [S3, S5, [i for i in S7 if i in A], [i for i in S7 if i not in A and i != z], [i for i in K if i in A], [i for i in K if i not in A and i != z], [z]]
            seen = set()
            for T17 in itertools.combinations(range(M), 3):
                key = tuple(sum(1 for t in T17 if t in c) for c in cells)
                if key in seen: continue
                seen.add(key); out.append((tuple(A), z, T17, (j, zc, key)))
    return out
if __name__ == '__main__':
    t0 = time.time(); mode = sys.argv[1]
    if mode == 'check':
        # the picture's multiset: positions of its sets as the nineteen-element text's named19.out prints them
        B = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]; L = 4849845
        cls = lambda p: collections.Counter(b % p for b in B)
        single = lambda p: [i for i, b in enumerate(B) if cls(p)[b % p] == 1]
        big = lambda p: [i for i, b in enumerate(B) if cls(p)[b % p] > 1]
        s3, s5, s7, t11, t13, t17 = single(3), single(5), single(7), big(11), big(13), big(17)
        k = [i for i in range(M) if i not in s3 + s5 + s7]
        print('S_3 %s  S_5 %s  S_7 %s  K %s  T_11 %s  T_13 %s  T_17 %s' % (s3, s5, s7, k, t11, t13, t17))
        perm = s3 + s5 + s7 + k                           # position in my numbering -> position in B
        inv = {b: a for a, b in enumerate(perm)}
        A = [inv[i] for i in t11 if i not in s3 + s5]; z = [inv[i] for i in t13 if i not in s3 + s5][0]; T17 = [inv[i] for i in t17]
        bad = bad_set(A, z, T17); print('the described set has %d signings (A = %s, z = %d, T17 = %s)' % (int(bad.sum()), A, z, T17))
        # a count by the test modulo a prime, at every divisor of L (as nineteen/look19.py), in my numbering
        Bp = [B[i] for i in perm]
        def is_prime(n):
            for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                if n % p == 0: return n == p
            d, s = n - 1, 0
            while d % 2 == 0: d //= 2; s += 1
            for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                x = pow(a, d, n)
                if x in (1, n - 1): continue
                for _ in range(s - 1):
                    x = x * x % n
                    if x == n - 1: break
                else: return False
            return True
        kk = (1 << 50) // L
        while True:
            kk += 1
            if is_prime(kk * L + 1): P = kk * L + 1; break
        h = 2
        while True:
            g = pow(h, (P - 1) // L, P)
            if all(pow(g, L // q, P) != 1 for q in (3, 5, 7, 11, 13, 17, 19)): break
            h += 1
        divs = [1]
        for p in (3, 5, 7, 11, 13, 17, 19): divs = divs + [d * p for d in divs]
        ex = np.zeros(N, dtype=bool); S64 = SGN.astype(np.int64)
        for d in divs:
            gd = pow(g, L // d, P); v = np.array([pow(gd, b % d, P) for b in Bp], dtype=np.int64); ex |= ((S64 @ v) % P) == 0
        print('by the test at every divisor: %d; the two sets are %s' % (int(ex.sum()), 'EQUAL' if (ex == bad).all() else 'DIFFERENT'))
        m, c, a = least_overlap(bad); print('least overlap of the described set with a twist of itself: %d (for %d patterns); a pattern (my numbering): %s; %d s' % (m, c, pat(a), time.time() - t0))
    else:
        KS = kinds(); print('kinds: %d' % len(KS), flush=True); res = collections.Counter(); worst = None
        for A, z, T17, key in KS:
            bad = bad_set(A, z, T17); n = int(bad.sum()); assert n == 65526, (key, n)
            m, c, a = least_overlap(bad); res[m] += 1
            if worst is None or m < worst[0]: worst = (m, key, pat(a)); print('   least overlap %d (for %d patterns): kind %s; a pattern %s; %d s' % (m, c, key, pat(a), time.time() - t0), flush=True)
        print('every kind has 65526 signings in its described set; kinds by their least overlap (overlap: kinds): %s' % sorted(res.items()))
        print('the least over all kinds: %d; so a lift of a multiset with 65526 to twice an odd modulus has at most %d bad signings (twice 65526 is 131052)' % (worst[0], 2 * 65526 - worst[0]))
