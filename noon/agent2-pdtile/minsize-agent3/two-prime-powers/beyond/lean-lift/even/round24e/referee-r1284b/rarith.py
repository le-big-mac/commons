# rarith.py -- the constants of Statements 2 to 5, formed again by the referee (no formula of the author's program).
# The weights of Lemma S1284+ are formed from the DEFINITION: sixteen elements on Z_5 with the three lists, N_5 = the
# signings outside F_0 that are bad at 5 (by rcount.badset), and the class of four Z = every 4-subset of the sixteen.
import itertools
from math import comb
import numpy as np
import rcount

fails = []


def chk(ok, what):
    if not ok:
        fails.append(what)
        print("DIFFERS:", what)


# |E|
E = 0
for i1 in range(13):
    for i2 in range(9):
        for i3 in range(5):
            s1, s2, s3 = 12 - 2 * i1, 8 - 2 * i2, 4 - 2 * i3
            if s1 == s2 == s3 != 0:
                E += comb(12, i1) * comb(8, i2) * comb(4, i3)
F0 = sum(comb(12, a) * comb(8, b) * comb(4, c) for a in range(13) for b in range(9) for c in range(5) if (12 - 2 * a) + (8 - 2 * b) + (4 - 2 * c) == 0)
print("|E| =", E, " |F_0| =", F0, " C(24,12) =", comb(24, 12))
chk(E == 382536 and F0 == 2704156 == comb(24, 12), "|E| or |F_0|")
T = 3206110 - F0
chk(T == 501954, "501954")
# Lemma III1284
chk(6 * 11152 == 66912 and 6 * 10988 == 65928 and 6 * 10896 == 65376, "6 times the pairs")
chk((T - E - 17456 - 30928) // 6 == 11839 and (T - E - 17456 - 30928) == 71034, "the row needs 11839")
# Lemma S1284
chk(136 * 4 == 544 and 136 * 70 == 9520 and 8 * comb(12, 7) == 6336 and 6 * comb(12, 6) == 5544 and 8 * comb(12, 6) == 7392, "S1284 products")
chk(544 + 9520 + 6336 == 16400 and 544 + 9520 + 7392 == 17456, "S1284 sums")
# T22's (R4') for the row, with NP(20) = 2178, NP(16) = 136, NP(12) = 8, M(4) = 6, M(8) = 70, M(12) = 924
NP = {20: 2178, 16: 136, 12: 8}
M = {4: 6, 8: 70, 12: 924}
x, y, z = 12, 8, 4
tX = NP[x + y] * NP[x + z] // 2; tY = NP[y + x] * NP[y + z] // 2; tZ = NP[z + x] * NP[z + y] // 2
uX = min(tX, NP[x + y] * M[z], NP[x + z] * M[y]); uY = min(tY, NP[y + x] * M[z], NP[y + z] * M[x]); uZ = min(tZ, NP[z + x] * M[y], NP[z + y] * M[x])
r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
print("(R4): t =", (tX, tY, tZ), "u =", (uX, uY, uZ), " (R4) gives", r4, " (R4') gives", r4p, "by the classes", (tX + uY + uZ, tY + uX + uZ, tZ + uX + uY))
chk(r4p == 17456 and (tZ, uX, uY) == (544, 9520, 7392), "(R4') for the row")
# Lemma S1284+ : the weights from the definition
w8 = {t: comb(8, (8 + t) // 2) for t in (-4, -2, 0, 2, 4)}
ia = np.arange(1 << 16)
sA = 16 - 2 * rcount.popc(ia)
res = {}
for lst in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    A = [c for c, s in enumerate(lst) for _ in range(s)]
    n5 = rcount.badset(A, 5) & (sA != 0)
    idx = np.nonzero(n5)[0]
    chk((np.abs(sA[idx]) == 10).all(), "a signing of N_5 with a sum other than +-10")
    signs = 1 - 2 * ((idx[:, None] >> np.arange(16)) & 1)
    best = {}
    tally = {}
    for Z in itertools.combinations(range(16), 4):
        tau = -signs[:, list(Z)].sum(axis=1)
        W = int(sum(w8[int(t)] for t in tau))
        place = tuple(sum(1 for zz in Z if A[zz] == c) for c in range(5))
        tally.setdefault(W, set()).add(place)
    top = max(tally)
    res[lst] = (len(idx), top, sorted(tally[top]))
    print("one full group %s on Z_5: |N_5| = %d; over all %d placings of the class of four the weight of N_5 is at most %d, at the placings (elements of Z in the classes) %s; the weights that occur: %s"
          % (lst, len(idx), comb(16, 4), top, sorted(tally[top]), sorted(tally, reverse=True)[:6]))
chk(res[(4, 4, 4, 2, 2)][:2] == (128, 7168) and res[(4, 4, 4, 2, 2)][2] == [(0, 0, 4, 0, 0), (0, 4, 0, 0, 0), (4, 0, 0, 0, 0)], "(4,4,4,2,2): 2*3584 at Z = a class of four only")
chk(res[(6, 4, 2, 2, 2)][:2] == (120, 7168) and res[(6, 4, 2, 2, 2)][2] == [(4, 0, 0, 0, 0)], "(6,4,2,2,2): 2*3584 at Z inside the class of six only")
chk(res[(8, 2, 2, 2, 2)][:2] == (112, 6720) and res[(8, 2, 2, 2, 2)][2] == [(4, 0, 0, 0, 0)], "(8,2,2,2,2): 2*3360 at Z inside the class of eight only")
chk(118 * 70 == 8260 and 7168 + 560 == 7728 and 6720 + 560 == 7280 and 78 * 70 == 5460 and 96 * 70 == 6720, "S1284+ products")
chk(max(8260, 7728, 7280, 5460) == 8260 and max(6720, 7728, 7280, 5460) == 7728, "S1284+ maxima")
chk(544 + 8260 + 6336 == 15140 and 544 + 7728 + 6336 == 14608, "S1284+ sums")
# Theorem and variants
sums = {"theorem": E + 66912 + 16400 + 30928, "(V1)": E + 66912 + 17456 + 30928, "(V2)": E + 65928 + 16400 + 30928,
        "(V3) not heavy": E + 66912 + 16400 + 17440, "(V3) (12,4,4,2,2)": E + 66912 + 16400 + 28552,
        "(V4)": E + 66912 + 15140 + 30928, "(V4) with N16'": E + 66912 + 14608 + 30928,
        "(V3) (12,4,4,2,2) without N24's Proposition P24 (28584)": E + 66912 + 16400 + 28584}
for k, v in sums.items():
    print("%s: %d outside F_0, %d below 501954, %d in all" % (k, v, T - v, v + F0))
chk([sums[k] for k in ("theorem", "(V1)", "(V2)", "(V3) not heavy", "(V3) (12,4,4,2,2)", "(V4)", "(V4) with N16'")] == [496776, 497832, 495792, 483288, 494400, 495516, 494984], "the seven sums")
chk(T - 496776 == 5178 and F0 + 496776 == 3200932 and T - 497832 == 4122, "5178, 3200932, 4122")
# Remark L
chk(F0 + E + 65376 + 7200 + 27392 == 3186660 and 3187812 - 3186660 == 1152 == 8 * 144 and 3187820 - 3187812 == 8, "Remark L (1), (2)")
chk(3187820 - F0 == 483664 and 483664 - (3186660 - F0) == 1160 and 3206110 - 3187820 == 18290 and 3200932 - 3187820 == 13112 == 496776 - 483664, "Remark L (2), (3)")
chk(7200 + 28552 == 35752 and 16400 + 30928 == 47328 and 16400 + 28552 == 44952 and 14608 + 28552 == 43160 and 7200 + 27392 == 34592, "Remark L (3)")
chk(483288 < 483664, "not heavy below the count")
chk(6 * 6 * 2 * 2 == 144 and 4 + 4 == 8, "1152 = 8 * 144")
print("differences:", len(fails))

# ---- not in the text (the like of R1084's Statement Y): W_Y for Y u Z one full group (4,2,2,2,2) on Z_5, by the number a of
# elements of the class of four that lie in Z, from the definition (every 4-subset Z of the twelve)
w12 = {t: comb(12, (12 + t) // 2) for t in (-4, -2, 0, 2, 4)}
A = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
i12 = np.arange(1 << 12)
s12 = 12 - 2 * rcount.popc(i12)
n5 = rcount.badset(A, 5) & (s12 != 0)
idx = np.nonzero(n5)[0]
signs = 1 - 2 * ((idx[:, None] >> np.arange(12)) & 1)
bya = {}
for Z in itertools.combinations(range(12), 4):
    tau = -signs[:, list(Z)].sum(axis=1)
    W = int(sum(w12[int(t)] for t in tau))
    a = sum(1 for zz in Z if A[zz] == 0)
    bya.setdefault(a, set()).add(W)
print("twelve elements, one full group (4,2,2,2,2) on Z_5: |N_5| = %d; W_Y by the number a of elements of the class of four in Z: %s" % (len(idx), {a: sorted(v) for a, v in sorted(bya.items())}))
