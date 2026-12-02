# Referee j22b: every sum of block (2), of the equality paragraph, of the table rows for (18,2,2) and of part 6,
# formed again; each number is first looked up in the line of the statement of the final text that it is said to be of.
import re, sys
from math import comb
from fractions import Fraction

EVEN = "/home/agent3/lean/lift-check/even/"


def lines(p):
    return open(EVEN + p, encoding="utf-8").read().split("\n")


def stmt(L, head_regex, upto=None):
    """the line that begins with the head, joined with the following bullet lines"""
    for i, l in enumerate(L):
        if re.match(head_regex, l):
            out = [l]
            j = i + 1
            while j < len(L) and not re.match(r"\*\*\d+\. |#", L[j]):
                out.append(L[j])
                j += 1
            return " ".join(out)
    raise SystemExit("no line for " + head_regex)


nass = 0


def has(text, *nums):
    global nass
    for x in nums:
        assert re.search(r"(?<![0-9])" + re.escape(str(x)) + r"(?![0-9])", text), ("not in the statement", x)
        nass += 1


def eq(a, b, what):
    global nass
    assert a == b, (what, a, b)
    nass += 1
    print("  ok: %s = %s" % (what, b))


R = lines("round22/r18a/result.final.md")
T = stmt(R, r"\*\*12\. Theorem R22")
print("R18a, Theorem R22 (final text):")
has(T, 87516, 33728, 2048, 8206, 131498, 1538, 130988, 8528, 7714, 131390, 2178, 7498, 131304, 836930, 4194304, 136014)
eq(87516 + 33728 + 2048 + 8206, 131498, "(ii) 87516 + 33728 + 2048 + 8206")
eq(87516 + 33728 + 1538 + 8206, 130988, "(ii) other cases 87516 + 33728 + 1538 + 8206")
eq(87516 + 4 * 8528 + 2048 + 7714, 131390, "(iii) 87516 + 4*8528 + 2048 + 7714")
eq(87516 + 4 * 8528 + 2178 + 7498, 131304, "(iv) 87516 + 4*8528 + 2178 + 7498")
eq(2 * comb(18, 10), 87516, "|T| = 2*C(18,10)")
eq(4 * 8432, 33728, "4*8432")
eq(comb(22, 11), 705432, "C(22,11)")
eq(705432 + 131498, 836930, "705432 + 131498")
eq(2 ** 22, 4194304, "2^22")
eq(Fraction(836930, 4194304), Fraction(418465, 2097152), "836930/4194304")
eq(3 ** 5 * 5 * 7 * 11, 93555, "3^5*5*7*11")

Z = stmt(R, r"\*\*8\. Lemma Z18")
print("R18a, Lemma Z18:")
has(Z, 7184, 1248, 8528, 6006, 136, 580, 8462, 6960, 170, 1368, 8498, 7056, 178, 8482, 8412, 9228, 8914, 9038, 8578, 8432)
eq(7184 + 1248 + 96, 8528, "(6,6,6) 7184 + 1248 + 96")
eq(6006 + 136 + 4 * 580, 8462, "(14,2,2)")
eq(6960 + 170 + 1368, 8498, "(10,4,4)")
eq(7056 + 178 + 1248, 8482, "(8,6,4)")
eq(7056 + 178 + 6 * 224, 8578, "(8,6,4) with 224 for 208")
eq(6 * 208, 1248, "6*208")

H = stmt(R, r"\*\*10\. Lemma H22")
has(H, 8432, 2048, 8302, 8330, 8304, 1154, 256, 280, 1538)
eq(4 * 96 + 1154, 1538, "H22 (c) 4*96 + 1154")
eq(1026 + 128, 1154, "1026 + 128")
N = stmt(R, r"\*\*11\. Lemma NH")
has(N, 3600, 3466, 330, 92, 7498, 4100, 514, 4614)
eq(3600 + 3466 + 330 + 92 + 8 + 2, 7498, "NH (b)")
eq(4100 + 514, 4614, "NH (a)")
U = stmt(R, r"\*\*3\. Lemma U20")
has(U, 92, 26, 120)
eq(92 + 26 + 2, 120, "U20 (b)")

M = stmt(R, r"\*\*14\. Remark M")
print("R18a, Remark M:")
has(M, 510, 108, 194, 223, 123, 144, 8555, 8576, 2156, 2026, 2076, 2196, 131322, 7692, 8470, 2456, 1344, 146)
eq(131498 - 130988, 510, "to spare, other cases of (ii)")
eq(131498 - 131390, 108, "to spare, (iii)")
eq(131498 - 131304, 194, "to spare, (iv)")
room = 131498 - 87516 - 33728
eq(room, 10254, "131498 - 87516 - 33728")
eq((2048 - 1154) // 4, 223, "(ii) outside (alpha): largest excess")
eq((room - 2048 - 7714) // 4, 123, "(iii): largest excess")
eq((room - 2178 - 7498) // 4, 144, "(iv): largest excess")
eq(131498 - 87516 - 4 * 8528 - 7714, 2156, "(iii) allows |S| up to")
eq(1906 + 120, 2026, "1906 + 120")
eq(2076 + 120, 2196, "2076 + 120")
eq(2196 - 2156, 40, "40 too many")
eq(87516 + 4 * 8528 + 2196 + 7498, 131322, "(iv) without Remark R1")
eq(131498 - 87516 - 4 * 8528 - 2178, 7692, "(iv) needs N' at most")
eq(6006 + 8 + 2456, 8470, "(14,2,2) in case (alpha) with T18's 2456")
eq(7056 + 178 + 1344 - 8432, 146, "(8,6,4) with 1344: excess")
eq(146 - 123, 23, "23 too many for (iii)")
eq(146 - 144, 2, "2 too many for (iv)")
eq(6960 + 204 + 1368, 8532, "(10,4,4) with T18's 204")
eq(6960 + 170 + 1440, 8570, "(10,4,4) with T18's 1440")

print("Equality (part 3 of the text), by the numbers of the seven statements:")
others_in_row = max(130988, 131390, 131304)
eq(others_in_row, 131390, "the most outside case (alpha) in the row (18,2,2)")
eq(others_in_row + 705432, 836822, "131390 + 705432")
# as returned (130990, 131390, 131306): the same maximum
eq(max(130990, 131390, 131306), 131390, "the same with the numbers as returned")
rows = {"(14,4,4)": 131450, "(12,6,4)": 130880, "(10,8,4)": 131154, "(10,6,6)": 131388, "(8,8,6)": 130704, "46 closed": 131166}
# each of the six numbers looked up in the line of its theorem
has(stmt(lines("round22/r1444/result.final.md"), r"\*\*7\. Theorem R1444"), 131450, 836882, 100100, 20880, 10470)
has(stmt(lines("round22/r1264/result.final.md"), r"\*\*5\. Theorem R1264"), 130880, 836312)
has(stmt(lines("round22/r1084/result.final.md"), r"\*\*5\. Theorem R1084"), 131154, 836586)
has(stmt(lines("round22/r1066/result.final.md"), r"\*\*6\. Theorem R1066"), 131388, 836820)
has(stmt(lines("round22/r886/result.final.md"), r"\*\*6\. Theorem R886"), 130704, 836136)
t22 = re.sub(r"\s+", " ", open(EVEN + "round22/t22/result.final.md", encoding="utf-8").read())
has(t22, 131166, 836598)
eq(max(rows.values()), 131450, "the largest number of another row")
eq(131450 + 705432, 836882, "131450 + 705432")
eq(100100 + 20880 + 10470, 131450, "R1444 (i)")
assert 836822 < 836882 < 836930
nass += 1
print("  ok: 836822 < 836882 < 836930: more than 836882 forces the row (18,2,2) and, in it, case (alpha)")
print("  mine: more than 836822 in the row (18,2,2) forces case (alpha); 836930 - 836882 =", 836930 - 836882, "; 836930 - 836822 =", 836930 - 836822)
# by the modulus
eq(87516 + 33728 + 2048 + 8204 + 705432, 836928, "prime to 11: 87516 + 33728 + 2048 + 8204 + 705432")
eq(max(836928, 836882), 836928, "every first split on a modulus that 93555 does not divide")

print("Part 6 and part 3, thresholds:")
eq((131498 - 8206) // 6, 20548, "O(18) may be at most")
eq((131498 - 8206) // 2, 61646, "O(20) may be at most")
eq(comb(18, 9) + 20548, 69168, "b(18) may be at most")
eq(comb(20, 10) + 61646, 246402, "b(20) may be at most")
eq(6 * 9278 + 8206, 63874, "(18,4) with 9278")
eq(2 * 35538 + 8206, 79282, "(20,2) with 35538")
eq(comb(18, 9) + 8984, 57604, "C(18,9) + O(18)")
eq(comb(20, 10) + 34434, 219190, "C(20,10) + O(20)")
print("Mine (not in the text): what (iii) reads without Lemma U20 (c), where A is one full group (6,4,4,4,2):")
eq(2048 + 120, 2168, "|S| <= |N'(A)| + |Exc(A)| <= 2048 + 120")
eq(87516 + 4 * 8528 + 2168 + 7714, 131510, "(iii) with 2168")
eq(131510 - 131498, 12, "above 131498 by")
eq(87516 + 4 * 8528 + (2178 + 120) + 7498, 131424, "(iv) with |S| <= 2178 + 120")
eq(87516 + 4 * 8528 + 2178 + 7998, 131804, "(iv) with N22 (c)'s 7998 in the place of Lemma NH's 7498")
print("assertions made: %d; all held" % nass)
