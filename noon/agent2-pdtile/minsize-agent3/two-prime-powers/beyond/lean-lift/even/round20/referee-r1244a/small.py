# Referee's small checks: constants; named multisets of twelve; four elements (8.4) and Fact Q's consequence; the example for III \ F_0.
import math, itertools, random
import numpy as np
import rf_lib as L
import row20

# (1) constants of my part
E = sum(math.comb(12, (12 + s) // 2) * math.comb(4, (4 + s) // 2) ** 2 for s in (-4, -2, 2, 4))
print("E =", E, "; C(20,10) =", math.comb(20, 10), "; 219190 - C(20,10) =", 219190 - math.comb(20, 10))
assert E == 26334 and math.comb(20, 10) == 184756
print("36*146 =", 36 * 146, "; 36*144 =", 36 * 144, "; 36*154 =", 36 * 154, "; 26334+5256+600+2178 =", 26334 + 5256 + 600 + 2178,
      "; 184756 + 34368 =", 184756 + 34368, "; 219190 - 219124 =", 219190 - 219124)
room = 34434 - 26334 - 600 - 2178
print("room for III outside N' with 600 and 2178:", room, "= 36 *", room / 36, "; so |O*(C)| <=", room // 36, "is needed")
print("5544 - 5256 =", 5544 - 5256, "; 816 - 600 =", 816 - 600, "; 34872 - 34368 =", 34872 - 34368)

# (2) named multisets of twelve
named = [("T12's multiset", 45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]),
         ("T12's 1076", 45, [5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20]),
         ("T12's 1046", 45, [5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38]),
         ("the referee's (3,3,2,2,2) at 5", 45, [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]),
         ("class of twelve of the brief's best, less 2 and divided by 3", 945, None)]
best = [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533]
j0, sizes, parts = L.split3(best, 2835)
C = [best[i] for i in parts[0]]
r = C[0] % 3
named[-1] = (named[-1][0], 945, sorted((x - r) // 3 for x in C))
for name, n, X in named:
    p = L.pieces(X, n)
    bad = int(L.all_bad(X, n).sum())
    c5 = sorted([sum(1 for x in X if x % 5 == t) for t in range(5)], reverse=True)
    print(name, "Z_%d" % n, X, "3-split", p['split'], "level", p['j'], "II\\F0", p['II'], "III\\F0", p['III'], "O*", p['O'], "N'", p['Np'],
          "bad", bad, "= 924 +", bad - 924, "; classes modulo 5:", c5, "; O* and N' disjoint:",
          not ((p['a_II'] | p['a_III']) & ~p['a_f0'] & p['a_N']).any(), "; Lemma T first case failures:", p['below_not_in_N'])

# (3) four elements: every bad signing has sum 0 and is bad at every divisor of d  (N1's (8.4), T14's Fact Q)
rng = random.Random(5)
S4 = L.signs(4)
sums4 = S4.sum(axis=1)
cnt = 0
fails = 0
badfound = 0
def four_check(X, n):
    global cnt, fails, badfound
    cnt += 1
    at = {d: L.bad_at(X, d) for d in L.divisors(n)}
    for d in at:
        b = at[d]
        if b.any():
            badfound += int(b.sum())
            if (sums4[b] != 0).any():
                fails += 1
            for g in L.divisors(d):
                if (b & ~at[g]).any():
                    fails += 1
for n in [9, 15, 21, 27, 33, 39, 45, 63]:
    for X in itertools.combinations_with_replacement(range(n), 3):
        four_check([0] + list(X), n)
exh = cnt
for _ in range(4000):
    n = rng.choice([75, 81, 105, 135, 147, 165, 189, 225, 315, 405, 495, 945, 1155])
    base = [rng.randrange(n) for _ in range(2)]
    X = [0] + [rng.choice(base + [rng.randrange(n)]) if rng.random() < 0.7 else (rng.choice(base) + (n // rng.choice(L.divisors(n)[1:])) * rng.randrange(5)) % n for _ in range(3)]
    four_check(X, n)
print("four elements: %d multisets (all %d containing 0 on Z_9, 15, 21, 27, 33, 39, 45, 63; %d built on larger moduli), bad signing-divisor pairs met %d; "
      "failures of 'sum 0' or of 'bad at every divisor of d': %d" % (cnt, exh, cnt - exh, badfound, fails))
assert fails == 0

# (4) III \ F_0 against III \ (F_0 u N'(B)): the class of twelve two levels below the first split
T12X = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
for name, n, C, Y, Z in [("C = 3 * T12's on Z_135 (j_C = j_0 + 1), Y = 1 x 4, Z = 2 x 4", 135, [3 * x for x in T12X], [1] * 4, [2] * 4),
                         ("C = 9 * T12's on Z_405 (j_C = j_0 + 2), Y = 1 x 4, Z = 2 x 4", 405, [9 * x for x in T12X], [1] * 4, [2] * 4),
                         ("C = 9 * T12's on Z_405, Y = 136 x 4, Z = 137 x 4", 405, [9 * x for x in T12X], [136] * 4, [137] * 4)]:
    r = row20.analyse(C, Y, Z, n)
    print(name, ":", {k: r[k] for k in ['j0', 'jC', 'out', 'E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O', 'splitC']})
