# Referee RB, second look: Remark F4 by an exhaustive count of my own.
# Every multiset of four elements of Z_n containing 0 (as every ordered triple (a, b, c) beside 0), every divisor d > 1
# of n, every signing with the first sign + (the others are their negatives):
#  (1) a signing with a sum other than 0 is bad at no d;
#  (2) a signing of sum 0 is bad at d exactly if the four elements fall into two pairs, each of two elements congruent
#      modulo d with opposite signs (the "more exactly" of the remark, with its converse).
# "bad at d": the signed sum of x^(b mod d) is 0 modulo Phi_d (integer vectors); a random integer form first, then every
# candidate with the full vectors: exact.
import sys, time, random
from math import comb
import numpy as np
import rbcore as C

T0 = time.time()
tlimit = float(sys.argv[1])
rng = random.Random(2468)
mods = [9, 15, 21, 25, 27, 33, 35, 39, 45, 49, 51, 55, 57, 63, 65, 75, 77, 81, 85, 91, 95, 99, 105, 115, 117, 119, 121, 125, 133, 135,
        143, 147, 153, 155, 161, 165, 169, 175, 187, 189, 195, 209, 221, 225, 231, 243, 245, 255, 273, 275, 285, 315, 325, 343, 345, 357, 375, 385]
pats = [(s1, s2, s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
tot_multisets = 0
tot_triples = 0
done_mods = []
nbad_sum0 = 0
nviol = 0
for n in mods:
    if time.time() - T0 > tlimit:
        break
    res = np.arange(n)
    for d in C.divisors(n):
        if d == 1:
            continue
        V = C.xpows(d)[res % d]                      # n x phi
        phi = V.shape[1]
        coef = np.array([rng.randrange(-(1 << 20), (1 << 20) + 1) for _ in range(phi)], dtype=np.int64)
        h = V @ coef
        cong = (res[:, None] - res[None, :]) % d == 0   # cong[b, c]
        for (s1, s2, s3) in pats:
            sm = 1 + s1 + s2 + s3
            grid = s2 * h[:, None] + s3 * h[None, :]
            for a in range(n):
                H = h[0] + s1 * h[a] + grid
                cand = np.argwhere(H == 0)
                badm = np.zeros((n, n), dtype=bool)
                if len(cand):
                    S = V[0] + s1 * V[a] + s2 * V[cand[:, 0]] + s3 * V[cand[:, 1]]
                    ok = ~S.any(axis=1)
                    badm[cand[ok, 0], cand[ok, 1]] = True
                if sm != 0:
                    if badm.any():
                        nviol += 1
                        print('VIOLATION (1): n=%d d=%d a=%d signs %s' % (n, d, a, (s1, s2, s3)))
                else:
                    # pairs of opposite signs: the first element (sign +) goes with an element of sign -
                    pred = np.zeros((n, n), dtype=bool)
                    a0 = (a % d == 0)
                    if s1 == -1:      # {0,a} and {b,c}
                        if a0:
                            pred |= cong
                    if s2 == -1:      # {0,b} and {a,c}
                        pred |= ((res % d == 0)[:, None]) & (((res - a) % d == 0)[None, :])
                    if s3 == -1:      # {0,c} and {a,b}
                        pred |= (((res - a) % d == 0)[:, None]) & ((res % d == 0)[None, :])
                    if not np.array_equal(pred, badm):
                        nviol += 1
                        print('VIOLATION (2): n=%d d=%d a=%d signs %s' % (n, d, a, (s1, s2, s3)))
                    nbad_sum0 += int(badm.sum())
    tot_multisets += comb(n + 2, 3)
    tot_triples += n ** 3
    done_mods.append(n)
    print('n=%d done: %d ordered triples, %d multisets containing 0; elapsed %.0f s' % (n, n ** 3, comb(n + 2, 3), time.time() - T0), flush=True)
print('moduli done: %d: %s' % (len(done_mods), done_mods))
print('ordered triples beside 0 in all: %d ; multisets of four elements containing 0 in all: %d' % (tot_triples, tot_multisets))
first11 = [9, 15, 21, 25, 27, 35, 45, 49, 63, 75, 105]
if all(x in done_mods for x in first11):
    print("of these on the text's eleven moduli: %d multisets" % sum(comb(x + 2, 3) for x in first11))
print('bad signings of sum 0 met (ordered, first sign +, per divisor): %d' % nbad_sum0)
print('VIOLATIONS: %d' % nviol)
