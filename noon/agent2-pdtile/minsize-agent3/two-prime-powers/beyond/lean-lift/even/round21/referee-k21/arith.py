# The arithmetic of K21's text, and two remarks of the referee, recomputed (every line asserted).
from math import comb
import itertools
import tab

A = []
def ok(name, cond):
    assert cond, name
    A.append(name)

ok("E_3, E_5, E_7", (2 * comb(19, 10), 2 * comb(17, 9), 2 * comb(15, 8)) == (184756, 48620, 12870))
ok("E_357", 2 * comb(9, 6) + 6 * comb(9, 5) == 924)
ok("246246", 184756 + 48620 + 12870 == 246246 and 246246 + 924 == 247170)
ok("1292", 994 + 272 + 20 + 6 == 1292 and 247170 + 1292 == 248462)
ok("247570", 246246 + 1020 + 278 + 20 + 6 == 247570)
ok("the share", 248462 * 1048576 == 124231 * 2097152 and 2 ** 21 == 2097152)
ok("levels", [20 // (q - 1) for q in (11, 13, 17, 19, 23)] == [2, 1, 1, 1, 0])
ok("single elements", [2 * q - 21 for q in (11, 13, 17, 19)] == [1, 5, 13, 17])
ok("sizes of A and U", [23 - q for q in (13, 17, 19)] == [10, 6, 4] and 21 - 13 == 8 and 3 * 11 - 2 == 31)
# sums of the sets
ok("sums of E_357", sorted({abs(3 * a + 5 * b + 7 * c) for a in (1, -1) for b in (1, -1) for c in (1, -1)}) == [1, 5, 9, 15])
ok("sums of F_11(3,5)", sorted({abs(11 + 3 * a + 5 * b) for a in (1, -1) for b in (1, -1)}) == [3, 9, 13, 19])
ok("sums of F_13(3,5)", sorted({abs(13 + 3 * a + 5 * b) for a in (1, -1) for b in (1, -1)}) == [5, 11, 15, 21])
ok("70 and 20", 2 * comb(5, 4) + 6 * comb(5, 3) == 70 and 2 * 1 + 6 * 3 == 20 and 2 * comb(11, 6) == 924 and 2 * comb(9, 5) == 252)
ok("F_17, F_19", 2 * comb(5, 3) == 20 and 2 * 3 * 3 == 18 and 2 * 3 == 6 and 2 * 2 == 4)
# Theorem 2: all sums of the ten kinds of sets, which sums occur twice
sets = {"E3": [3], "E5": [5], "E7": [7], "E357": [15, 1, 5, 9], "F11": [11], "F11(35)": [19, 9, 13, 3], "F13": [13],
        "F13(35)": [21, 11, 15, 5], "F17": [17], "F19": [19]}
shared = {}
for a, b in itertools.combinations(sets, 2):
    for s in set(sets[a]) & set(sets[b]):
        shared.setdefault(s, []).append((a, b))
ok("shared sums", sorted(shared) == [3, 5, 9, 11, 13, 15, 19])
ok("sum 5 three sets", sorted(shared[5]) == [("E357", "F13(35)"), ("E5", "E357"), ("E5", "F13(35)")])
ok("the three pairs between the Z_q", shared[11] == [("F11", "F13(35)")] and shared[13] == [("F11(35)", "F13")]
   and shared[19] == [("F11(35)", "F19")])
ok("W against Z", shared[3] == [("E3", "F11(35)")] and shared[9] == [("E357", "F11(35)")] and shared[15] == [("E357", "F13(35)")])
# Proposition T3
sol = {2: [], 4: []}
for d17, d19, c, cp in itertools.product((0, 1), (0, 1), range(4), range(4)):
    if d19 == 1 and cp == 3:
        continue
    loss = 2 * d17 + 2 * d19 + c * (c + 1) + 2 * cp
    if loss in sol:
        sol[loss].append((d17, d19, c, cp))
ok("four and seven", len(sol[2]) == 4 and len(sol[4]) == 7)
ok("T3 (2)", min(994 - 944, 272 - 258, 20 - 12, 6 - 0) == 6 and 247170 + 1292 - 6 == 248456 and 247570 < 248456)
# Proposition 4, Proposition 5
ok("Proposition 4", (1020 - 994) + (278 - 272) == 32 < 924)
ok("Proposition 5", 924 + 20 + 6 == 950 and 924 + 70 + 6 == 1000 and 924 + 70 + 20 == 1014
   and 246246 + 950 + 258 + 26 == 247480 and 246246 + 1000 + 272 + 26 == 247544 and 246246 + 994 + 278 + 26 == 247544
   and 246246 + 1014 + 258 + 26 == 247544 and 246246 + 1014 + 272 - 2 + 26 == 247556
   and 246246 + 1014 + 278 - 8 + 26 == 247556)
ok("the kind: three primes that do not fit", all(a + b + c - 3 == 24 for a, b, c in ((3, 5, 19), (3, 7, 17), (3, 11, 13))))
print("identities asserted:", len(A))

# Referee's remark 1: for which numbers k of single elements of the full group of 11 is some F_11 nonempty?
byk = {}
for r in tab.table(11):
    k = r[4][0]
    byk[k] = max(byk.get(k, 0), r[0])
lo = {}
for r in tab.loose(11):
    k = r[4][0]
    lo[k] = max(lo.get(k, 0), r[0])
print("q = 11: the largest |Z_11| by the number k of single elements of the full group (pairwise disjoint):", sorted(byk.items()))
print("q = 11: the same, loose bound (each pair alone):", sorted(lo.items()))
assert all(v == 0 for k, v in lo.items() if k <= 5) and lo[6] > 0
print("so with at most five single elements of 11 every F_11(P; v, e) is empty (ASSERTED), and with six it is not")
# Referee's remark 2: the second and third loose values, by structure, for 11 and 13
for q in (11, 13):
    l = sorted(tab.loose(q), key=lambda r: -r[0])
    print(f"q = {q}: loose values from the top: {[(r[0], r[1]) for r in l[:4]]}")
    assert [r[0] for r in l[:3]] == ([1020, 834, 760] if q == 11 else [278, 228, 200])
