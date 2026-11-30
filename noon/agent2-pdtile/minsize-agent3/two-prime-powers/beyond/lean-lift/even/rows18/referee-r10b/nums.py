"""Referee r10b: the constants of the text's 3-tree side and assembly, recomputed (no multisets; brute force over signings)."""
from fractions import Fraction as Fr
from itertools import product, combinations
from math import comb

# |E|: signings with three equal class sums, not 0, classes of 10, 4, 4 (brute force over the numbers of minus signs)
E = sum(comb(10, a) * comb(4, b) * comb(4, c) for a in range(11) for b in range(5) for c in range(5)
        if 10 - 2 * a == 4 - 2 * b == 4 - 2 * c != 0)
F0 = sum(comb(18, 9) for _ in range(1))
print("|E| =", E, "; signings of sum 0:", F0)

# the rows of N1's proof of Theorem 5 as I read them, II and III outside F_0 in units of 1/512 (fractions as the proof has them)
rows = {
    (10,): (0, 0), (9, 1): (0, 0),
    (8, 2): (0, Fr(1, 2) * Fr(4, 128) * 512),
    (7, 3): (0, Fr(5, 32) * Fr(1, 4) / 2 * 512 + Fr(4, 64) * Fr(1, 4) * 512),
    (6, 4): (0, Fr(3, 8) * Fr(1, 32) * 512),
    (5, 5): (0, Fr(3, 16) ** 2 / 2 * 512 + Fr(1, 16) ** 2 / 2 * 512 + Fr(3, 16) * Fr(1, 16) * 512),   # II inside "both L"
    (8, 1, 1): (Fr(1, 2) * Fr(13, 256) * 512, 0), (7, 2, 1): (0, 0),
    (6, 3, 1): (Fr(3, 8) * Fr(1, 16) * 512, 0),
    (5, 4, 1): (Fr(1, 16) * Fr(10, 32) * 512, 0),
    (6, 2, 2): (2 * Fr(comb(6, 4), 64) * Fr(1, 4) ** 2 * 512, Fr(1, 4) * Fr(1, 32) * 512),
    (5, 3, 2): (Fr(1, 16) * Fr(1, 8) * 512, Fr(1, 2) * Fr(1, 4) * Fr(3, 16) / 2 * 512 + Fr(1, 2) * Fr(1, 4) * Fr(1, 16) * 512),
    (4, 4, 2): (2 * Fr(1, 4) ** 3 * 512, 0),
    (4, 3, 3): (Fr(1, 16) * Fr(3, 8) * 512, Fr(3, 8) * Fr(1, 16) * Fr(1, 2) * 512),
}
text = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0,
        (6, 3, 1): 24, (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
n1sum = {(10,): 1, (9, 1): 1, (8, 2): 9, (7, 3): 19, (6, 4): 7, (5, 5): 17, (8, 1, 1): 14, (7, 2, 1): 1, (6, 3, 1): 13,
         (5, 4, 1): 11, (6, 2, 2): 20, (5, 3, 2): 15, (4, 4, 2): 17, (4, 3, 3): 19}       # the "Sum" of each row in N1's proof
parts10 = sorted({tuple(sorted((a, b, 10 - a - b), reverse=True)) for a in range(11) for b in range(11 - a)})
parts10 = sorted({tuple(x for x in p if x) for p in parts10}, reverse=True)
assert sorted(rows) == sorted(parts10) and len(parts10) == 14
diff = []
for k in parts10:
    mine = 2 * (rows[k][0] + rows[k][1])
    assert rows[k][0] + rows[k][1] + 1 == n1sum[k], k
    if mine != text[k]: diff.append((k, mine, text[k]))
print("rows of N1's proof, II and III together, in signings of 1024:", {k: int(2 * (rows[k][0] + rows[k][1])) for k in parts10})
print("  differences from the text's list:", diff, "; largest:", max(int(2 * (a + b)) for a, b in rows.values()), "; each row + 1/512 equals the row's Sum in N1")
print("38*6*6 =", 38 * 36, "; T18's (R2): (252+40)*6*6 - 252*36 =", (comb(10, 5) + 40) * 36 - comb(10, 5) * 36)

# the two weight formulas of Lemma W (2), by brute force over all signings with five equal class sums +-2 and all choices of Y
WT = {0: 6, 2: 4, 4: 1}
def weights(sizes):
    cls = []; pos = 0
    for s in sizes: cls.append(list(range(pos, pos + s))); pos += s
    sgn = [e for e in product((1, -1), repeat=14) if len({sum(e[i] for i in c) for c in cls}) == 1 and sum(e) != 0]
    big = [c for c in cls if len(c) > 2]
    res = {}
    for Y in combinations(range(14), 4):
        key = tuple(len(set(Y) & set(c)) for c in big)
        w = sum(WT[abs(sum(e[i] for i in Y))] for e in sgn)
        res.setdefault(key, set()).add(w)
    return len(sgn), res
k, res = weights((4, 4, 2, 2, 2))
bad = [(key, v) for key, v in res.items() if v != {2 * (16 + 12 * sum(key) - key[0] * key[1])}]
print("(4,4,2,2,2): %d signings with five equal sums not 0; weight by (p, q): %s; formula 2*(16+12(p+q)-pq) fails at: %s; largest %d"
      % (k, {key: sorted(v) for key, v in sorted(res.items())}, bad, max(max(v) for v in res.values())))
k, res = weights((6, 2, 2, 2, 2))
print("(6,2,2,2,2): %d signings with five equal sums not 0; weight by p: %s; largest %d" % (k, {key[0]: sorted(v) for key, v in sorted(res.items())}, max(max(v) for v in res.values())))

# T18's (R4) for (10,4,4) and the sums of Theorem R
NP = {8: 0, 14: 34}; M4 = comb(4, 2)
tX = NP[14] * NP[14] / 2; uX = min(tX, NP[14] * M4, NP[14] * M4); tY = NP[14] * NP[8] / 2; uY = 0
print("T18's (R4): |S'| <=", min(tX + tY + tY, uX + uY + uY + min(tX, tY, tY)), "; T18's row:", E, "+ 204 + 1440 + 544 =", E + 204 + 1440 + 544)
Nb = {"(4,4,4,4,2)": 544, "(6,4,4,2,2)": 512, "(6,6,2,2,2)": 482, "(8,4,2,2,2)": 480, "(10,2,2,2,2)": 484, "at most 256": 456}
Sb = {"(4,4,4,4,2)": 82, "(6,4,4,2,2)": 122, "(6,6,2,2,2)": 140, "(8,4,2,2,2)": 130, "(10,2,2,2,2)": 140, "at most 256": 170}
sums = {k: Nb[k] + Sb[k] for k in Nb}
print("sums:", sums, "largest", max(sums.values()))
tot = E + 1368 + max(sums.values())
print("row:", tot, "; with sum 0:", tot + comb(18, 9), "; below 57604 by", 57604 - tot - comb(18, 9), "; closed at", 57604 - comb(18, 9), "; room for S'+N':", 57604 - comb(18, 9) - E - 1368)
print("170 = 2 + 6*28 =", 2 + 6 * 28, "; 122 =", 2 + 6 * 20, "; second road: 484 + 170 =", 484 + 170, ", row", E + 1368 + 654)
print("off T18's 9148:", 9148 - tot, "=", 1440 - 1368, "+", 204 + 544 - max(sums.values()))
print("with T18's Remark N18' (ii) (at most 428 when at most 256 at powers of 5) and T14's Remark N14' (W <= 140): other case", 428 + 170, "or", 428 + 140, "; (6,4,4,2,2) by W <= 140 alone:", 512 + 140)
