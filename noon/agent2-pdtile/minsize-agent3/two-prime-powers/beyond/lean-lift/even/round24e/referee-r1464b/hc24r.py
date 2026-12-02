# Referee's own recomputation of the constants of Statements 5 and 6 (from the text's definitions).
import sys
from math import comb
import numpy as np
import cnt24

def compositions(total, caps):
    if len(caps) == 1:
        if total <= caps[0]:
            yield (total,)
        return
    for a in range(min(total, caps[0]) + 1):
        for rest in compositions(total - a, caps[1:]):
            yield (a,) + rest

W1 = {0: 7, 1: 16, 2: 21, 3: 16, 4: 7}      # w + 1 by the number m of signs -u on Z
for m in range(5):
    tau = -(4 - 2 * m)
    assert W1[m] == comb(6, (6 + tau) // 2) + 1 == comb(6, (6 - tau) // 2) + 1

def by_formula(L, z):
    """sum of w + 1 over the signings of A with five equal class sums 2u, u = +-1; the class of size s has (s-2)/2 signs -u"""
    poly = [1]
    for s, zc in zip(L, z):
        neg = (s - 2) // 2
        p = [comb(zc, k) * comb(s - zc, neg - k) if 0 <= neg - k <= s - zc else 0 for k in range(zc + 1)]
        new = [0] * (len(poly) + len(p) - 1)
        for i, a in enumerate(poly):
            for j, b in enumerate(p):
                new[i + j] += a * b
        poly = new
    n = sum(poly)
    return 2 * sum(c * W1[m] for m, c in enumerate(poly)), 2 * n, poly

def by_count(L, z):
    """the same by an exact count on Z_5: A = the classes, Z = the first z_c elements of class c (bits 14..17)"""
    X = []; Z = []
    for c, (s, zc) in enumerate(zip(L, z)):
        Z += [c] * zc; X += [c] * (s - zc)
    A = X + Z
    idx = cnt24.bad_idx(A, 5)
    s = cnt24.sums_table(18)
    idx = idx[s[idx] != 0]
    pc = np.array([bin(t).count("1") for t in range(16)])
    m = pc[idx >> 14]            # number of signs -1 on Z
    tau = -(4 - 2 * m)
    w = np.array([comb(6, (6 + int(t)) // 2) for t in tau])
    return int((w + 1).sum()), len(idx)

LISTS = [((4, 4, 4, 4, 2), 512, 8192, 32), ((6, 4, 4, 2, 2), 480, 8352, 32), ((6, 6, 2, 2, 2), 450, 7830, 32), ((8, 4, 2, 2, 2), 448, 7840, 32), ((10, 2, 2, 2, 2), 420, 7332, 64)]
text_W = [8864, 9024, 8502, 8512, 8676]
tops = []
for (L, nsig, top, oth), tw in zip(LISTS, text_W):
    vals = []
    for z in compositions(4, L):
        f, n, poly = by_formula(L, z)
        c, n2 = by_count(L, z)
        assert f == c and n == n2 == nsig, (L, z, f, c, n, n2)
        vals.append((f, z, poly))
    vals.sort(reverse=True)
    best = vals[0][0]
    where = [v[1] for v in vals if v[0] == best]
    print("list %s: %d signings with five equal sums +-2; %d places of Z (formula = exact count on Z_5 for each: asserted); largest sum of w+1: %d at %s (m-distribution for one u: %s); next %d at %s; least %d; text: %d; with 21*%d: %d (text %d)" % (
        L, nsig, len(vals), best, where, vals[0][2], next(v[0] for v in vals if v[0] < best), next(v[1] for v in vals if v[0] < best), vals[-1][0], top, oth, best + 21 * oth, tw))
    assert best == top and best + 21 * oth == tw
    tops.append(best + 21 * oth)
print("21*456 = %d, 21*288 = %d; max of all: %d (text 9576); 21*544 = %d; + 2178: %d (text 13602) and %d (text 11754)" % (21 * 456, 21 * 288, max(tops + [21 * 456, 21 * 288]), 21 * 544, 21 * 544 + 2178, max(tops + [21 * 456, 21 * 288]) + 2178))
assert max(tops + [21 * 456, 21 * 288]) == 9576
# with T18's Remark N18' (ii): 428 below 141, 288 in (140, 256]
alt = max(tops + [21 * 428, 21 * 288])
print("with T18's Remark N18' (i): 21*450 = %d; with its (ii): max(21*428 = %d, 21*288, the five lists) = %d, so S' <= %d and the row %d" % (21 * 450, 21 * 428, alt, alt + 2178, 384384 + 71376 + alt + 2178 + 30928))
E = sum(comb(14, (14 + s) // 2) * comb(6, (6 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
print("|E| =", E, "; sum 0:", sum(comb(14, a) * comb(6, b) * comb(4, c) for a in range(15) for b in range(7) for c in range(5) if 2 * (a + b + c) == 24), comb(24, 12))
T = 501954; F = 2704156
for name, parts in [("Lemma III with S (1)", (384384, 71376, 13602, 30928)), ("the theorem", (384384, 71376, 11754, 30928)), ("not heavy, P146', S (1)", (384384, 6 * 14216, 13602, 17440)), ("not heavy, III and S (2)", (384384, 71376, 11754, 17440)),
                    ("not heavy, P146 (14616), S (1) [the map's row]", (384384, 6 * 14616, 13602, 17440))]:
    s = sum(parts)
    print("%-45s %s = %d; below %d: %d; bad signings %d; below 3206110: %d" % (name, " + ".join(map(str, parts)), s, T, T - s, F + s, 3206110 - F - s))
room = T - 384384 - 30928
print("pairs allowed: with 13602: %d (6*%d = %d <= %d); with 11754: %d" % ((room - 13602) // 6, (room - 13602) // 6, 6 * ((room - 13602) // 6), room - 13602, (room - 11754) // 6))
print("6*11896 = %d, 6*11856 = %d, difference %d; 71376+11754+30928 - (71136+8160+29432) = %d; 3206110-3197268 = %d; 498442-493112 = %d" % (6 * 11896, 6 * 11856, 6 * 40, 71376 + 11754 + 30928 - 71136 - 8160 - 29432, 3206110 - 3197268, 498442 - 493112))
