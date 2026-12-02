"""Z20, a step of proof (Proposition 5): for a 3-split (k1,k2,k3) of twenty elements into three even classes, the largest
number II_row of signings c of S'(C) that have a witness at the split level and at least one pair of classes (s,t) whose
signing (c|K_s, -c|K_t) is of the kind E (in N'(K_s u K_t) and bad at some e > 1 prime to 15), given only:
  the class sums a_t (|a_t| <= k_t, a_t even), not all equal, a_1 + a_2 + a_3 != 0;
  every difference a_s - a_t is 0, or +-10 (Lemma A: not of the kind E), or a sum of the kind E for k_s + k_t elements:
      none for at most 12 (Fact E); +-14 for 14 (Fact E14); +-14, +-4 for 16 (Fact E16); +-14, +-4, +-18, +-6 for 18 (Fact E18+);
  the signings of the kind E of n elements number at most 0, 2, 8, 32 for n <= 12, 14, 16, 18 (Fact E, Fact E14, Fact E16, Lemma N18 (a)).
The count: order the three pairs; for a pair p = (s,t), the signings c whose FIRST pair of the kind E is p are given by
eta = (c|K_s, -c|K_t) (at most epsilon(k_s + k_t) of them; eta fixes a_s and a_t) and by c|K_r, a signing of K_r with a
sum a_r that makes the triple feasible; so at most epsilon * max over (a_s, a_t) of sum over a_r of C(k_r, (k_r + a_r)/2).
The program takes the least total over the six orders of the pairs.  Also prints E(k1,k2,k3) = sum over u != 0 of the
products of binomials (three equal class sums, not 0), and the table of Theorem 6."""
from itertools import permutations
from math import comb
def SE(n):
    return set() if n <= 12 else {14, -14} if n == 14 else {14, -14, 4, -4} if n == 16 else {14, -14, 4, -4, 18, -18, 6, -6}
def EPS(n):
    return 0 if n <= 12 else 2 if n == 14 else 8 if n == 16 else 32
def allowed(n):
    return {0, 10, -10} | SE(n)
def sums(k): return range(-k, k + 1, 2)
def feasible(k, a):
    if a[0] == a[1] == a[2] or sum(a) == 0: return False
    for s in range(3):
        for t in range(s + 1, 3):
            if a[s] - a[t] not in allowed(k[s] + k[t]): return False
    return True
def ii_row(k):
    pairs = [(0, 1), (0, 2), (1, 2)]
    best = None
    for order in permutations(pairs):
        total = 0; detail = []
        for idx, (s, t) in enumerate(order):
            r = 3 - s - t; n = k[s] + k[t]; mx = 0; arg = None
            for as_ in sums(k[s]):
                for at in sums(k[t]):
                    if as_ - at not in SE(n): continue
                    tot = 0
                    for ar in sums(k[r]):
                        a = [0, 0, 0]; a[s], a[t], a[r] = as_, at, ar
                        if not feasible(k, a): continue
                        if any(a[s2] - a[t2] in SE(k[s2] + k[t2]) for (s2, t2) in order[:idx]): continue
                        tot += comb(k[r], (k[r] + ar) // 2)
                    if tot > mx: mx, arg = tot, (as_, at)
            total += EPS(n) * mx; detail.append(((k[s], k[t]), EPS(n), mx, arg))
        if best is None or total < best[0]: best = (total, detail)
    return best
def E(k):
    return sum(comb(k[0], (k[0] + u) // 2) * comb(k[1], (k[1] + u) // 2) * comb(k[2], (k[2] + u) // 2) for u in range(-20, 21, 2) if u != 0 and all(abs(u) <= x for x in k))
ROWS = [((16, 2, 2), 4 * 2208, "4·2208: Lemma 2 (b); R16a's Lemma W20 with Remark W20' (ii); Lemma B (s = 0 for (6,6,4) under H)"),
        ((14, 4, 2), 7368, "T20's column III"),
        ((12, 6, 2), 7408, "T20's column III (Lemma P126)"),
        ((12, 4, 4), 36 * 146, "36·146: Lemma 2 (b); R1244's Statement O12+"),
        ((10, 8, 2), 7008, "T20's column III (Lemma P108)"),
        ((10, 6, 4), 6 * 828, "6·828: R1064's Lemma A read for Z (Lemma C)"),
        ((8, 8, 4), 4512, "T20's column III (6·752, Lemma P88')"),
        ((8, 6, 6), 4544, "R866's Lemma III866")]
if __name__ == '__main__':
    assert [E(k) for k, _, _ in ROWS] == [22880, 24024, 23760, 26334, 23520, 26640, 26656, 27232], "E differs from T20's column"
    print('3-split | E | III | II_row (pairs: (sizes), epsilon, largest number of third parts, at sums) | E + III | E + III + 72 + II_row')
    worst = 0
    for k, iii, how in ROWS:
        tot, det = ii_row(k)
        row = E(k) + iii + 72 + tot; worst = max(worst, row)
        print(k, '|', E(k), '|', iii, '|', tot, det, '|', E(k) + iii, '|', row, '|', how)
    print('largest:', worst)
    assert worst == 31850
    assert ii_row((8, 6, 6))[0] == 2 and ii_row((16, 2, 2))[0] == 64
    # the class of sixteen (6,6,4) under H: no feasible triple at all with differences in {0, +-10} only (unions of at most twelve)
    k = (6, 6, 4); feas = [(a, b, c) for a in sums(6) for b in sums(6) for c in sums(4) if feasible(k, (a, b, c))]
    print('(6,6,4), sixteen elements: feasible triples of class sums (differences 0 or +-10, not all equal, sum not 0):', feas)
