# Second look.  Referee r888b's own check of Statement O1 (referee r888a's argument), Lemma S888 (g) and Remark V (V6):
# the ways with fives, the lists, every sum.  Written from the statement.
from lib888 import LARGE, lst, add

N24 = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
       (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (16, 2, 2, 2, 2): 26984, (8, 6, 6, 2, 2): 27256,
       (8, 8, 4, 2, 2): 27144, (12, 6, 2, 2, 2): 27096, (10, 8, 2, 2, 2): 26696}
OLD = {(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}
FIRST3 = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2)]
FIVES = (5, 5, 2, 2, 2)
BASE = 396162 + 57248

def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in comps(total - x, parts - 1):
            yield (x,) + rest

ROWS = list(comps(8, 5))

def kind(s):
    L = lst(s)
    if L in LARGE:
        return "large"
    if L == FIVES:
        return "fives"
    return "other"

# the numbers for a union and the pairs
assert max(70 + 8, 92 + 8 + 2) == 102 and 16 + 92 + 8 + 2 == 118 and max(70 + 8, 70 + 8 + 2) == 80 and 16 + 70 + 8 + 2 == 96
def pair(n1, n2):
    return min(n1 * (n2 // 2), n2 * (n1 // 2))
assert (pair(102, 102), pair(118, 102), pair(118, 118)) == (5202, 6018, 6962)
assert (pair(80, 80), pair(96, 80), pair(96, 96)) == (3200, 3840, 4608)
o1a = 3 * 5202; o1b = 6018 + 6018 + 5202; o1c = 6962 + 6018 + 6018; o1d = 3 * 6962
assert (o1a, o1b, o1c, o1d) == (15606, 17238, 18998, 20886)
print("(O1a)", o1a, BASE + o1a + 30928, "| (O1b)", o1b, BASE + o1b + 30928, "to spare", 501954 - (BASE + o1b + 30928),
      "| (O1c)", o1c, "heavy", BASE + o1c + 29056, "not heavy", BASE + o1c + 24868, "(with 24870:", BASE + o1c + 24870, ")",
      "| (O1d)", o1d, BASE + o1d + 24868, "(with 24870:", BASE + o1d + 24870, ")", "| (O1e)", BASE + 15104 + 30928, BASE + 14352 + 30928)
assert (BASE + o1a + 30928, BASE + o1b + 30928, BASE + o1c + 29056, BASE + o1c + 24868, BASE + o1d + 24868, BASE + 15104 + 30928, BASE + 14352 + 30928) == \
       (499944, 501576, 501464, 497276, 499164, 499442, 498690)
# the ten lists other than the first three, with and without N24's two propositions
others = [L for L in N24 if L not in FIRST3]
print("largest N24 (b) number outside the first three lists:", max(N24[L] for L in others), "; without the two propositions:", max(OLD.get(L, N24[L]) for L in others))
assert max(N24[L] for L in others) == 29056 == max(OLD.get(L, N24[L]) for L in others)

# ---- the ways with two fives at one level
part = {}
for k1 in ROWS:
    for k2 in ROWS:
        if lst(add(k1, k2)) == FIVES:
            part.setdefault(k1, []).append(k2)
npairs = sum(len(v) for v in part.values())
n2 = 0; third = {"large": 0, "fives": 0, "other": 0}; heavy_other = 0; heavy_lists = {}; nh_other = 0
sizes3 = set(); forced = set(); worst = (-1, None); lists_two_ge6 = True
for k1, l2 in part.items():
    for k2 in l2:
        for k3 in l2:
            n2 += 1
            s = add(k1, k2, k3)
            assert 16 not in add(k2, k3)                       # the third union does not lie in one class
            kd = kind(add(k2, k3))
            third[kd] += 1
            heavy = all(x % 2 == 0 for x in s)
            if heavy:
                assert sum(1 for x in s if x >= 6) >= 2
                assert lst(s) not in ((8, 4, 4, 4, 4), (10, 4, 4, 4, 2))
                if lst(s) == (6, 6, 4, 4, 4):
                    assert kd == "large"
                    forced.add((lst(k1), lst(k2), lst(k3)))
            if kd == "fives":
                sizes3.add(lst(s))
                assert not heavy
            if kd == "other":
                if heavy:
                    heavy_other += 1
                    L = lst(s)
                    assert L not in FIRST3
                    heavy_lists[L] = heavy_lists.get(L, 0) + 1
                    b = BASE + o1c + N24[L]
                    b_old = BASE + o1c + OLD.get(L, N24[L])
                    assert b <= 501464 and b_old <= 501464
                    if b > worst[0]:
                        worst = (b, L)
                else:
                    nh_other += 1
print("pairs (k_1, k_2) whose sum is an order of (5,5,2,2,2):", npairs)
print("ways with A_12 and A_13 fives at one level:", n2, "; the third union:", third, "; B heavy and the third union neither:", heavy_other,
      "; not heavy and neither:", nh_other)
print("   heavy lists met there (list, ways):", sorted(heavy_lists.items(), reverse=True), "; the largest bound", worst)
print("   under (6,6,4,4,4) the ways (rows sorted):", forced, "and the third union is large (asserted)")
print("   three fives: the sizes of B:", sizes3)
assert sizes3 == {(6, 6, 6, 3, 3)}

# ---- Lemma S888 (g) and Remark V (V6)
g = (3 * 3200, 2 * 3840 + 3200, 4608 + 2 * 3840, 3 * 4608)
assert g == (9600, 10880, 12288, 13824)
v6 = [BASE + 11712 + 30928, BASE + g[0] + 30928, BASE + g[1] + 30928, BASE + g[2] + 29056, BASE + g[2] + 24868, BASE + g[3] + 24868]
print("(V6): large union", v6[0], "; no fives", v6[1], "; one", v6[2], "; two, heavy", v6[3], "; two, not heavy", v6[4], "; three", v6[5], "; largest", max(v6),
      "; to spare", 501954 - max(v6))
assert max(v6) == 496050 and v6[1:4] == [493938, 495218, 494754] and v6[5] == 492102
# Remark M
print("Remark M:", 498162 - 57248 + 52640, 498162 - 57248 + 39200, "; (V4) closes while III <=", 501954 - 396162 - 20886 - 30928)
assert (498162 - 57248 + 52640, 498162 - 57248 + 39200, 501954 - 396162 - 20886 - 30928) == (493554, 480114, 53978)
print("o1ref: every assertion passed")
