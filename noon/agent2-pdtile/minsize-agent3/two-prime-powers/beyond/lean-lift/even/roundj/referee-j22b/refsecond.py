# Referee j22b, second look: the rows formed again by a program of my own.
# T22's rows (18,4), (20,2); T20's row (18,2) and its whole table (first numbers = the Rules alone; last numbers = as
# it now stands); T18's table (the largest row with and without the three lemmas); the row (14,4,4) without Lemma W7;
# the room of 580 and of the pairs of (12,6,4); Remarks F1 to F7 and the marked sum 131510.
import re
from math import comb
EVEN = "/home/agent3/lean/lift-check/even/"
nass = 0
def ok(cond, what):
    global nass
    assert cond, what
    nass += 1
    print("  ok: " + what)

def table(path, first_head):
    """rows of the first table whose head line begins with first_head: {3-split: [cells]}"""
    L = open(EVEN + path, encoding="utf-8").read().split("\n")
    i = next(k for k, l in enumerate(L) if l.startswith(first_head))
    rows = {}
    for l in L[i + 2:]:
        if not l.startswith("| ("):
            break
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        rows[c[0]] = c
    return rows
def nums(cell):
    return [int(x) for x in re.findall(r"(?<![0-9(,^])\d{2,}(?![0-9,)])|(?<![0-9(,^])\d(?![0-9,)])", re.sub(r"\([^)]*\)", " ", cell))]

print("T22's table:")
t22 = table("round22/t22/result.final.md", "| 3-split | equal sums | II other | III | N' | row |")
ok(len(t22) == 52, "52 rows parsed")
O18, O20, N22 = 8984, 34434, 8206
r184, r202 = t22["(18,4)"], t22["(20,2)"]
ok(nums(r184[3]) == [6 * O18] and nums(r184[4]) == [N22] and nums(r184[5]) == [6 * O18 + N22] == [62110], "(18,4) printed: 6*8984 + 8206 = 62110")
ok(nums(r202[3]) == [2 * O20] and nums(r202[4]) == [N22] and nums(r202[5]) == [2 * O20 + N22] == [77074], "(20,2) printed: 2*34434 + 8206 = 77074")
ok(comb(4, 2) == 6 and comb(2, 1) == 2, "6 and 2 are the numbers of signings of sum 0 of four and of two elements")
ok(6 * 9278 + N22 == 63874 and 2 * 35538 + N22 == 79282, "with 9278 and 35538: 63874 and 79282")
ok(6 * 9772 + N22 == 66838 and 2 * 35558 + N22 == 79322, "with 9772 and 35558 (as returned): 66838 and 79322")
ok((131498 - N22) // 6 == 20548 and (131498 - N22) // 2 == 61646, "thresholds 20548 and 61646")
ok(6 * 20548 + N22 <= 131498 < 6 * 20549 + N22 and 2 * 61646 + N22 <= 131498 < 2 * 61647 + N22, "the thresholds are exact")
ok(2 * 40012 + N22 == 88230 and 88230 <= 131498, "with 40012: (20,2) reads 88230, closed")
closed22 = [k for k, c in t22.items() if nums(c[5])[-1] <= 131498]
ok(len(closed22) == 46 and max(nums(t22[k][5])[-1] for k in closed22) == 131166, "46 closed rows, the largest 131166")

print("T20's table:")
t20 = table("round20/t20/result.final.md", "| 3-split | equal sums | II other | III | N′ | row |")
ok(len(t20) == 44, "44 rows parsed")
r182 = t20["(18,2)"]
ok(nums(r182[3]) == [2 * O18] and nums(r182[4]) == [2178] and nums(r182[5]) == [20146], "(18,2) printed: 2*8984 + 2178 = 20146")
ok(2 * 9278 + 2178 == 20734 and 2 * 9772 + 2178 == 21722, "with 9278: 20734; with 9772: 21722")
reach20 = 219190 - comb(20, 10)
ok(reach20 == 34434 and (reach20 - 2178) // 2 == 16128, "T20's row (18,2) is closed while O(18) <= 16128")
first = {k: nums(c[5])[0] for k, c in t20.items()}
last = {k: nums(c[5])[-1] for k, c in t20.items()}
openfirst = {k: v for k, v in first.items() if v > reach20}
ok(len(first) - len(openfirst) == 35 and len(openfirst) == 9, "by the first numbers (the Rules alone): 35 closed, 9 open")
want = {"(8,6,6)": 40012, "(15,5)": 38600, "(10,6,4)": 38006, "(12,6,2)": 37090, "(8,8,4)": 37058, "(10,8,2)": 37050, "(17,3)": 36966, "(16,2,2)": 35538, "(12,4,4)": 34872}
ok(openfirst == want, "the nine open rows by the Rules alone are those of T20's sentence, the largest 40012")
ok(max(first.values()) == 40012, "the largest first number of the 44 rows is 40012")
openlast = {k: v for k, v in last.items() if v > reach20}
ok(openlast == {"(16,2,2)": 35538, "(8,6,6)": 35380, "(10,6,4)": 35236, "(12,4,4)": 34872} and max(last.values()) == 35538, "as it now stands: 40 closed, 4 open, the largest 35538 at (16,2,2)")
# as returned: the numbers before the sign for the referees' statements
ret = {}
for k, c in t20.items():
    parts = [p for p in c[5].split(";") if "§" not in p]
    ret[k] = nums(parts[-1])[-1]
ok(max(ret.values()) == 35558 and ret["(10,6,4)"] == 35558, "as returned (the numbers before §): the largest 35558 at (10,6,4)")
ok(comb(20, 10) + 35538 == 220294 and comb(20, 10) + 35558 == 220314, "220294 and 220314")
# the row (18,2) is the only row of T20's table in which a class of eighteen stands
ok([k for k in t20 if k.startswith("(18,")] == ["(18,2)", "(18,1,1)"], "rows of T20 with a class of eighteen: (18,2) and (18,1,1)")
print("     (18,1,1): cells", t20["(18,1,1)"][1:6])

print("T18's table:")
t18 = table("round19/t18/result.final.md", "| 3-split | equal sums | II other | III | N′ | row |")
ok(len(t18) == 37, "37 rows parsed")
f18 = {k: nums(c[5])[0] for k, c in t18.items()}
l18 = {k: nums(c[5])[-1] for k, c in t18.items()}
ok(max(l18.values()) == 9278 and l18["(14,2,2)"] == 9278, "with the second numbers the largest row is 9278 at (14,2,2)")
ok(max(f18.values()) == 9772 and f18["(10,6,2)"] == 9772, "with the first numbers the largest row is 9772 at (10,6,2)")
ok(sorted(k for k in t18 if f18[k] != l18[k]) == sorted(["(15,3)", "(10,6,2)", "(8,8,2)"]), "the rows with two numbers are (15,3), (10,6,2), (8,8,2)")
ok(comb(18, 9) + 9278 == 57898, "48620 + 9278 = 57898")

print("The row (14,4,4):")
ok(6 * (168 + 254 + 34) == 2736, "6*(168 + 254 + 34) = 2736")
ok(max(1728 + 8206, 2472 + 7714, 2472 + 7998) == 10470 and 100100 + 20880 + 10470 == 131450, "Theorem R1444 (i): 131450")
ok(100100 + 20880 + max(1728 + 8206, 2736 + 7714, 2736 + 7998) == 131714 and 131714 > 131498, "without Lemma W7: 131714, open")
ok(131498 - 100100 - 10470 == 20928 == 36 * 581 + 12 and 36 * 580 == 20880 and 36 * 582 > 20928, "the 580 has room of one (36*581 + 12 = 20928)")
print("The row (12,6,4):")
ok((131498 - 100980 - 8206 - 3022) // 6 == 3215 and (131498 - 100980 - 8206 - 3400) // 6 == 3152 and 100980 + 6 * 3152 + 3400 + 8206 == 131498, "3215 pairs with 3022, 3152 with 3400 (131498 exactly)")
ok(6 * 3112 == 18672 and 100980 + 18672 + 3022 + 8206 == 130880, "Theorem R1264: 130880")

print("Remarks F2, F3:")
order = [836930, 836882, 836820, 836598, 836586, 836312, 836136]
nums7 = {"(18,2,2)": 131498, "(14,4,4)": 131450, "(10,6,6)": 131388, "46 closed": 131166, "(10,8,4)": 131154, "(12,6,4)": 130880, "(8,8,6)": 130704}
ok(sorted((v + 705432 for v in nums7.values()), reverse=True) == order, "the seven numbers in order: " + str(order))
ok(836930 - 836882 == 48 and 836930 - 835916 == 1014, "48 and 1014")
print("Remarks F4 to F7 and the marked sum:")
ok(max(131378, 131388, 131154, 130880, 130704, 131166) + 705432 == 836820 and max(131390, 131388) + 705432 == 836822 and 836930 - 836822 == 108, "F4: 836822, 108 below; next 836820")
ok(87516 + 33728 + 2048 + 8204 == 131496 and 87516 + 33728 + 2048 + 7694 == 130986 and 4 * 8432 == 33728, "F5: 131496 and 130986")
ok(121244 + 2048 + 8204 == 131496 and 87516 + 33728 == 121244, "R18b's sum 121244 + 2048 + 8204 = 131496 is the same sum")
ok(max(131390, 130986, 131450) + 705432 == 836882, "F6: 836882 on a modulus that 35 does not divide")
ok(836928 % 2 == 0 and 836930 - 2 == 836928, "F7: 836928 is the next even number below 836930")
ok(2048 + 120 == 2168 and 87516 + 4 * 8528 + 2168 + 7714 == 131510 and 131510 - 131498 == 12 and 131498 - 87516 - 4 * 8528 - 7714 == 2156, "marked sum: 2168, 131510, 12 above; (iii) allows 2156")
ok(87516 + 4 * 8528 + 2168 + 7682 == 131478, "for the list (8,4,4,4,2) the same sum is 131478, closed")
ok(87516 + 4 * 8528 + 2178 + 7998 == 131804, "131804 (R18a's part 7)")
print("assertions made: %d; all held" % nass)
