# Every sum, difference, fraction, percentage and product of section 41 and its short pieces, recomputed.
from fractions import Fraction as Fr
from math import comb, isqrt
ok = True
def chk(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok = ok and cond

S0 = comb(22, 11)
chk("C(22,11) = 705432 (the signings of sum 0)", S0 == 705432)
chk("2^22 = 4194304", 2 ** 22 == 4194304)
chk("836930/4194304 = 418465/2097152", Fr(836930, 4194304) == Fr(418465, 2097152) and Fr(836930, 4194304).denominator == 2097152)
print("     836930/4194304 = %.6f" % (836930 / 4194304))
chk("about 0.1995", round(836930 / 4194304, 4) == 0.1995)
chk("131498 = 836930 - 705432", 836930 - 705432 == 131498)
tab = {"(18,2,2)": (836930, 0), "(14,4,4)": (836882, 48), "(10,6,6)": (836820, 110), "(10,8,4)": (836586, 344),
       "(12,6,4)": (836312, 618), "(8,8,6)": (836136, 794), "46 others": (836598, 332)}
for k, (a, s) in tab.items():
    chk("table %s: %d and %d to spare" % (k, a, s), 836930 - a == s)
sums = {"(14,4,4)": ([100100, 20880, 10470], 131450, 836882), "(10,6,6)": ([103230, 17104, 11054], 131388, 836820),
        "(12,6,4)": ([100980, 18672, 3022, 8206], 130880, 836312), "(8,8,6)": ([103616, 16192, 2690, 8206], 130704, 836136),
        "(10,8,4)": ([100800, 17952, 4196, 8206], 131154, 836586), "(18,2,2)": ([87516, 33728, 2048, 8206], 131498, 836930),
        "(16,4,2)": ([91520, 3264, 28176, 8206], 131166, 836598)}
for k, (parts, s, tot) in sums.items():
    chk("sum %s: %s = %d, with 705432: %d" % (k, " + ".join(map(str, parts)), s, tot), sum(parts) == s and s + S0 == tot)
chk("33728 = 4*8432", 4 * 8432 == 33728)
chk("87516 = 2*C(18,10)", 2 * comb(18, 10) == 87516)
# the sets E of the five rows: sum over s != 0 of C(x,(x+s)/2) C(y,(y+s)/2) C(z,(z+s)/2)
def E(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-22, 23, 2) if s != 0
               and abs(s) <= min(x, y, z))
for (x, y, z), e in {(18, 2, 2): 87516, (14, 4, 4): 100100, (10, 6, 6): 103230, (12, 6, 4): 100980, (8, 8, 6): 103616,
                     (10, 8, 4): 100800, (16, 4, 2): 91520}.items():
    chk("equal sums other than 0 for (%d,%d,%d): %d" % (x, y, z, e), E(x, y, z) == e)
chk("510, 108, 194 to spare", (131498 - 130988, 131498 - 131390, 131498 - 131304) == (510, 108, 194))
chk("R18a (ii) other cases 87516 + 33728 + 1538 + 8206 = 130988", 87516 + 33728 + 1538 + 8206 == 130988)
chk("R18a (iii) 87516 + 4*8528 + 2048 + 7714 = 131390", 87516 + 4 * 8528 + 2048 + 7714 == 131390)
chk("R18a (iv) 87516 + 4*8528 + 2178 + 7498 = 131304", 87516 + 4 * 8528 + 2178 + 7498 == 131304)
chk("48, 120, 174, 458 to spare in (14,4,4)", (131498 - 131450, 131498 - 131378, 131498 - 131324, 131498 - 131040) == (48, 120, 174, 458))
chk("145740 + 705432 = 851172", 145740 + S0 == 851172)
chk("40 + 6 + 6 = 52 and 46 + 6 = 52", 40 + 6 + 6 == 52 and 46 + 6 == 52)
chk("418465^2 * 22 = 3852485036950", 418465 ** 2 * 22 == 3852485036950)
chk("2097152^2 = 4398046511104", 2097152 ** 2 == 4398046511104)
chk("418465^2 * 22 < 2097152^2", 418465 ** 2 * 22 < 2097152 ** 2)
chk("851172^2 * 22 = 15938863018848", 851172 ** 2 * 22 == 15938863018848)
chk("4194304^2 = 17592186044416", 4194304 ** 2 == 17592186044416)
chk("851172^2 * 22 < 4194304^2", 851172 ** 2 * 22 < 4194304 ** 2)
k = isqrt(2097152 ** 2 // 22)
print("     floor(2097152/sqrt 22) =", k)
chk("1 divided by sqrt 22 is more than 447,114 in 2,097,152 (and less than 447,115)", 447114 ** 2 * 22 < 2097152 ** 2 < 447115 ** 2 * 22)
chk("1673860 = 2*836930", 2 * 836930 == 1673860)
chk("1 - 2*beta(22) = 630111/1048576", 1 - 2 * Fr(836930, 4194304) == Fr(630111, 1048576))
print("     630111/1048576 = %.6f ; 418465/1048576 = %.6f ; 418465/2097152 = %.6f" % (630111 / 1048576, 418465 / 1048576, 418465 / 2097152))
chk("about 0.601", round(630111 / 1048576, 3) == 0.601)
chk("(20%) and (40%)", round(100 * 418465 / 2097152) == 20 and round(100 * 418465 / 1048576) == 40)
chk("93555 = 3^5*5*7*11 and 187110 = 2*93555", 3 ** 5 * 5 * 7 * 11 == 93555 and 2 * 93555 == 187110)
chk("96 divisors of 187110", sum(1 for d in range(1, 187111) if 187110 % d == 0) == 96)
# counts of the round
req = {"t22": 7, "r18a": 12, "r18b": 8, "w18": 7, "u20": 7, "r1444": 10, "r1066": 6, "r1084": 4, "r1264": 4, "r886": 10}
off = {"t22": 19, "r18a": 18, "r18b": 5, "w18": 11, "u20": 6, "r1444": 4, "r1066": 8, "r1084": 18, "r1264": 13, "r886": 8}
chk("75 required and 110 offered are the sums of the ten", sum(req.values()) == 75 and sum(off.values()) == 110)
chk("22 referees = 3 + 3 + 2*8; 44 reports", 3 + 3 + 2 * 8 == 22 and 2 * 22 == 44)
chk("owner note: 1 + 2 + 2 + 5 = 10 instances; 46 + 5 + 1 = 52 cases", 1 + 2 + 2 + 5 == 10 and 46 + 5 + 1 == 52)
# sheets
sheets = {"plan": ([(0.70, 1), (0.25, 0), (0.60, 1), (0.50, 1), (0.60, 0)], 0.185),
          "brief reader": ([(0.75, 1), (0.60, 0), (0.50, 1), (0.80, 1)], 0.178),
          "round": ([(0.90, 1), (0.15, 0), (0.80, 1), (0.60, 1), (0.35, 1), (0.40, 1), (0.50, 1), (0.50, 1), (0.45, 1), (0.40, 1),
                     (0.30, 1), (0.35, 1), (0.05, 1), (0.25, 1)], 0.325),
          "referees": ([(0.70, 1), (0.50, 1), (0.85, 1), (0.40, 0), (0.35, 1), (0.55, 1), (0.05, 0)], 0.164)}
items = wrong = 0
for name, (rows, brier) in sheets.items():
    b = sum((p - o) ** 2 for p, o in rows) / len(rows)
    w = sum(1 for p, o in rows if (p < 0.5 and o == 1) or (p > 0.5 and o == 0))
    items += len(rows); wrong += w
    print("     sheet %-13s items %2d  wrong side %d  Brier %.4f (the score file: %.3f)" % (name, len(rows), w, b, brier))
    chk("Brier score of the sheet '%s'" % name, round(b, 3) == brier)
chk("four sheets, 30 items, 11 on the wrong side, 8 of 14 on the round's", items == 30 and wrong == 11)
# the two multisets as they stand in the section file, against the lists that my programs counted
import re
sec = open("/home/agent3/pq2/rule-drafts/round-sec41/section-41.draft.md", encoding="utf-8").read()
m1 = re.search(r"\*\*\[([0-9, ]+)\] on Z_187110 has 1673860 bad signings of 4194304, twice 836930\*\*", sec)
lst = [int(x) for x in m1.group(1).split(",")]
MINE = [38207, 44540, 44540, 65930, 65930, 67814, 67814, 82098, 82098, 113038, 113038, 131762, 153956, 153956,
        164486, 164486, 167360, 167360, 185534, 185534, 186602, 186602]
chk("the multiset on Z_187110 as the section file has it is the one that my program counted (22 elements)", lst == MINE and len(lst) == 22)
m2 = re.search(r"the eleven pairs at \[([0-9, ]+)\] on Z_93555", sec)
rec = [int(x) for x in m2.group(1).split(",")]
chk("the record's eleven pairs as the section file has them are the ones that my program counted",
    rec == [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047])
chk("the section's multiset reduces modulo 93555 to the record's eleven pairs", sorted(x % 93555 for x in lst) == sorted(rec * 2))
# the texts' lines: words, minutes, replacements as the section has them, summed
tx = re.findall(r"(\d+) words, sha256 beginning `([0-9a-f]{16})` \(as returned (\d+) words; (\d+) minutes; (two|three) referees; at the second looks (\d+) replacements required and (\d+) offered\)", sec)
chk("ten texts' lines in the section", len(tx) == 10)
chk("the section's ten lines sum to 75 required and 110 offered; 22 referees; minutes from 51 to 90",
    sum(int(t[5]) for t in tx) == 75 and sum(int(t[6]) for t in tx) == 110 and sum(3 if t[4] == "three" else 2 for t in tx) == 22
    and min(int(t[3]) for t in tx) == 51 and max(int(t[3]) for t in tx) == 90)
print("     words of the ten finals as the section has them, summed:", sum(int(t[0]) for t in tx), " as returned:", sum(int(t[2]) for t in tx))
print("ALL OK" if ok else "SOMETHING FAILS")
