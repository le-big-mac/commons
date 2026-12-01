# Referee's own arithmetic and table for the row (8,8,6): written from the text's definitions.
from math import comb
from itertools import product

def p(k, s):
    # number of signings of k elements with sum s
    if abs(s) > k or (k + s) % 2:
        return 0
    return comb(k, (k + s) // 2)

# Statement C: |E|
E = sum(p(8, s) * p(8, s) * p(6, s) for s in range(-6, 7) if s != 0)
print("E", E, [ (s, p(8, s) * p(8, s) * p(6, s)) for s in (2, 4, 6)])
F0 = comb(22, 11)
print("F0", F0, "all", 2 ** 22)
rec = 836930
print("room outside F0 for the record", rec - F0)

# (R4) of T20 for the row: NP(16)=136, NP(14)=34
tX = 136 * 34 // 2
tY = 34 * 34 // 2
print("R4: t_X, t_Y, sum", tX, tY, 2 * tX + tY)

# Lemma S886 (d), (e), (f)
d1 = 22 * 96 + 578
d2 = 27 * 96 + 34
d3 = 32 * 80 + 34
print("d:", d1, d2, d3)

# the table of Statement U16 (ii)
lists = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
N5 = {}
tot_vec = 0
worst = 0
worst_at = None
big_a = []
maxab = {}
rows = []
for L in lists:
    n5 = 2
    for c in L:
        n5 *= p(c, 2)
    N5[L] = n5
    cnt = 0
    for kX in product(*[range(c + 1) for c in L]):
        if sum(kX) != 8:
            continue
        cnt += 1
        kXp = tuple(c - k for c, k in zip(L, kX))
        def amax(kA, kB):
            # largest number of signings of N_5 with a given part on the part with vector kA; kB = the other part
            best = 0
            for sig in product(*[range(-k, k + 1, 2) for k in kA]):
                v = 0
                for u in (1, -1):
                    t = 1
                    for c in range(5):
                        t *= p(kB[c], 2 * u - sig[c])
                        if t == 0:
                            break
                    v += t
                if v > best:
                    best = v
            return best
        a = amax(kX, kXp)
        b = amax(kXp, kX)
        cap = 16 * (n5 + 8)
        s = min(cap, 34 * a + 128) + min(cap, 34 * b + 128)
        rows.append((L, kX, a, b, s))
        if s > worst:
            worst, worst_at = s, (L, kX, a, b)
        if a > 30:
            big_a.append((L, kX, a, b))
        maxab[L] = max(maxab.get(L, 0), a + b)
    print("list", L, "N5", n5, "vectors", cnt, "largest a+b", maxab[L], "largest a", max(r[2] for r in rows if r[0] == L))
    tot_vec += cnt
print("vectors in all", tot_vec)
print("largest sum of the two minima", worst, "at", worst_at)
print("a > 30 at:", big_a)
# all vectors with the sum of minima above 1400
print("sums above 1300:", sorted([(r[4], r[0], r[1], r[2], r[3]) for r in rows if r[4] > 1300], reverse=True)[:12])
# without the minimum with 16 n_1
print("largest 34a+128+34b+128:", max(34 * (r[2] + r[3]) + 256 for r in rows))
e = worst + 578
print("(e):", e, " (f):", max(d1, d2, d3, e))
S = max(d1, d2, d3, e)
print("theorem:", E, 16192, S, 8206, "sum", E + 16192 + S + 8206, "total", F0 + E + 16192 + S + 8206, "spare", rec - F0 - (E + 16192 + S + 8206))
# Remark V
v1 = max(22 * 118 + 578, 27 * 118 + 34, 32 * 102 + 34, e)
print("V1", 22 * 118 + 578, 27 * 118 + 34, 32 * 102 + 34, e, "->", v1, E + 16192 + v1 + 8206, rec - F0 - (E + 16192 + v1 + 8206))
v2 = max(30 * 96 + 578, 31 * 96 + 34, d3, e)
print("V2", 30 * 96 + 578, 31 * 96 + 34, d3, e, "->", v2, E + 16192 + v2 + 8206, rec - F0 - (E + 16192 + v2 + 8206))
v3list = (30 * 118 + 578, 31 * 118 + 34, 32 * 102 + 34, e)
v3 = max(v3list)
print("V3", v3list, "->", v3, E + 16192 + v3 + 8206, E + 16192 + v3 + 7998, (E + 16192 + v3 + 8206) - (rec - F0), (E + 16192 + v3 + 7998) - (rec - F0))
print("V4", E + 16192 + S + 7998)
print("V5", E + 16192 + 5202 + 8206, E + 35848 + S + 8206)
# (R2) for the row: prod(Z+O) - prod Z with O(8)=8, O(6)=2
print("R2:", (70 + 8) * (70 + 8) * (20 + 2) - 70 * 70 * 20)
print("Remark X:", 103616 + 1684 + 16192 + 7032, F0 + 103616 + 1684 + 16192 + 7032, 833956 - 833704, 836930 - 833956, 103616 + 16192 + 2690 + 7144)
# my E-items: U16 (iii) with 10 or 8
for w in (10, 8):
    print("both special with n_1 <=", w, ":", 32 * w + 34)
