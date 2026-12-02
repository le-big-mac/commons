# Check (e): every sum and product of every quoted statement formed again; |E| of each open row by the formula of (R4);
# the table of the rows' numbers against the box's; check (b): the wording of each row statement, by program.
import re, json, sys
from math import comb

Q = json.load(open("quotes.json", encoding="utf-8"))


def exprs(t):
    """every 'a + b·c + … = n' and 'a·b = n' and 'max(…) = n' of the text, formed again"""
    res = []
    for m in re.finditer(r"max\(([0-9+·, ]+)\) = \**(\d+)", t):
        vals = [eval(x.replace("·", "*")) for x in m.group(1).split(",")]
        res.append((m.group(0), max(vals), int(m.group(2))))
    for m in re.finditer(r"(?<![0-9(,·+] )(?<![0-9·^])(?<!\^\d)((?:\d+·)*\d+(?: \+ (?:\d+·)*\d+)+|(?:\d+·)+\d+) = \**(\d+)", t):
        res.append((m.group(0), eval(m.group(1).replace("·", "*")), int(m.group(2))))
    return res


tot = 0
bad = 0
print("(e) sums, products and maxima of the quoted blocks, formed again:")
for key, q in Q.items():
    ex = exprs(q["text"])
    for s, mine, theirs in ex:
        tot += 1
        ok = mine == theirs
        bad += (not ok)
        print("   %-16s %-62s %s" % (key, s.replace("*", ""), "ok" if ok else "DIFFERENT: %d" % mine))
print("   %d expressions, %d differences" % (tot, bad))
assert bad == 0

# ---- further arithmetic that the statements state in words
def E(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-22, 23, 2) if s != 0 and abs(s) <= z)

Z22 = comb(22, 11)
ROWS = {  # row: (statement key, the number outside F_0 as the statement has it, |E| as the statement has it)
    (18, 2, 2): ("r18a_thm", 131498, 87516),
    (14, 4, 4): ("r1444_thm", 131450, 100100),
    (12, 6, 4): ("r1264_thm", 130880, 100980),
    (10, 8, 4): ("r1084_thm", 131154, 100800),
    (10, 6, 6): ("r1066_thm", 131388, 103230),
    (8, 8, 6): ("r886_thm", 130704, 103616),
}
print()
print("(e) |E| of each open row by the formula of (R4), and the row's number + C(22,11) = %d:" % Z22)
box = Q["box"]["text"]
allmax = 0
for sp, (key, num, e) in ROWS.items():
    t = Q[key]["text"]
    assert str(num) in t and str(e) in t, (sp, key)
    assert E(*sp) == e, (sp, E(*sp), e)
    total = num + Z22
    assert str(total) in t, (sp, total)
    print("   %-10s |E| = %6d (formula: %6d)   at most %6d outside F_0, %6d in all (both numbers stand in the quoted statement); to 131498: %d"
          % (sp, e, E(*sp), num, total, 131498 - num))
    assert num <= 131498
    if sp != (18, 2, 2):
        allmax = max(allmax, num)
closed_max = 131166
assert "131166" in Q["t22_ties"]["text"] and "836598" in Q["t22_ties"]["text"]
print("   the largest closed row of T22: 131166, 836598 in all (quoted); the largest number of a row other than (18,2,2): %d, that is %d in all"
      % (max(allmax, closed_max), max(allmax, closed_max) + Z22))
assert max(allmax, closed_max) + Z22 == 836882 and "836882" in box
assert 131498 + Z22 == 836930 and "836930" in box and 2 ** 22 == 4194304 and "4194304" in box
assert 2 * comb(18, 10) == 87516 and 4 * 8432 == 33728
assert 7184 + 1248 + 96 == 8528 and '8528' in Q['r18a_z18sums']['text'] and 'at most 96' in Q['r18a_z18sums']['text']
from fractions import Fraction
assert Fraction(836930, 4194304) == Fraction(418465, 2097152) and "418465/2097152" in box
print("   836930/4194304 = 418465/2097152; 2·C(18,10) = 87516; 4·8432 = 33728; 3^5·5·7·11 =", 3 ** 5 * 5 * 7 * 11)
assert 3 ** 5 * 5 * 7 * 11 == 93555
inrow = max(130988, 131390, 131304)
for x in (130988, 131390, 131304):
    assert str(x) in Q["r18a_thm"]["text"]
print("   inside (18,2,2), outside case (alpha): at most max(130988, 131390, 131304) = %d, that is %d in all; 836882 < 836928: %s" % (inrow, inrow + Z22, 836882 < 836928))
assert inrow + Z22 == 836822
# the forms that the texts name beside the statements taken (numbers looked up in the finals by quotes.py; sums here)
forms = [("R1444 (ii)", 100100 + 20880 + 10398, 131378), ("R1264 form 0", 100980 + 18672 + 3536 + 8206, 131394),
         ("R1084 (V1)", 100800 + 17952 + 4532 + 8206, 131490), ("R1066+ (i)", 103230 + 17104 + 11086, 131420),
         ("R886 (V1)", 103616 + 16192 + 3298 + 8206, 131312), ("R886 (V3)", 103616 + 16192 + 4118 + 8206, 132132),
         ("R18a (iii)", 87516 + 4 * 8528 + 2048 + 7714, 131390), ("R18a (iv)", 87516 + 4 * 8528 + 2178 + 7498, 131304),
         ("R18a (iv) without T20's Remark R1", 87516 + 4 * 8528 + 2196 + 7498, 131322),
         ("R18a (iii) with 2196 for 2048 (A not heavy, without T20's Remark R1)", 87516 + 4 * 8528 + 2196 + 7714, 131538)]
print()
print("(e) the other forms named in parts 1 and 4:")
for name, mine, theirs in forms:
    print("   %-70s %d %s" % (name, mine, "ok" if mine == theirs else "DIFFERENT from %d" % theirs))
    assert mine == theirs

# ---- (b) the wording of each row statement
print()
print("(b) each row statement: worded for every multiset of twenty-two elements of its row on an odd modulus, counted outside F_0:")
need = {
    "t22_thm": ["For every multiset B of twenty-two elements on an odd modulus the number of bad signings outside F_0(B) is at most the number of the column \"row\", by the 3-split"],
    "r18a_thm": ["Let B be a multiset of twenty-two elements on an odd modulus whose 3-split is (18,2,2).",
                 "every multiset of twenty-two elements with first split (18,2,2) has at most 131498 bad signings outside \"sum 0\"",
                 "if B is one full group (6,4,4,4,4) at a level of 5", "if B is heavy with one of the nine other lists", "if B is not heavy"],
    "r1444_thm": ["Let B be a multiset of twenty-two elements on an odd modulus whose 3-split is (14,4,4).", "bad signings outside F_0"],
    "r1264_thm": ["Every multiset B of twenty-two elements on an odd modulus whose 3-split is (12,6,4) has at most", "bad signings outside F_0"],
    "r1084_thm": ["Every multiset B of twenty-two elements on an odd modulus whose 3-split is (10,8,4) has at most", "bad signings outside F_0"],
    "r1066_thm": ["For every multiset B of twenty-two elements on an odd modulus with 3-split (10,6,6):", "bad signings outside F_0"],
    "r886_thm": ["For every multiset B of twenty-two elements on an odd modulus with 3-split (8,8,6):", "bad signings outside F_0"],
}
for key, phrases in need.items():
    for p in phrases:
        assert p in Q[key]["text"], (key, p)
    print("   %-10s the phrases stand in the quoted statement: %s" % (key, " | ".join("“%s”" % p[:95] for p in phrases)))
print("sums22.py: done, every assertion held")

# ---- the first terms of R18a's Lemma Z18 are |E| of eighteen elements by the same formula; 7184 + 1248 = 8432
def E18(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-18, 19, 2) if s != 0 and abs(s) <= z)
zt = Q["r18a_z18sums"]["text"]
print()
print("(e) the first terms of R18a's Lemma Z18 by the formula for |E| of eighteen elements:")
for sp, v in [((6, 6, 6), 7184), ((14, 2, 2), 6006), ((10, 4, 4), 6960), ((8, 6, 4), 7056)]:
    assert E18(*sp) == v and str(v) in zt, (sp, E18(*sp), v)
    print("   %s: %d (formula: %d)" % (sp, v, E18(*sp)))
assert 7184 + 1248 == 8432 and 4 * 8432 == 33728
print("   7184 + 1248 = 8432, the number of case (alpha); 4·8432 = 33728")
print("sums22.py: the added checks held")

# ---------- after the two referees' reports: the sums of the reports and of the texts looked up for them, formed again (ASSERTED)
print()
print("(after the reports) sums formed again:")
C18, C20 = comb(18, 9), comb(20, 10)
def say(name, mine, theirs):
    print("   %-108s %s" % (name, "ok" if mine == theirs else "DIFFERENT: %s against %s" % (mine, theirs)))
    assert mine == theirs, (name, mine, theirs)
# T20's row (18,2) by its Rule (R2): 2·O(18) + 2178
say("T20's row (18,2) with the joined O(18) = 8984: 2·8984 + 2178 = 20146", 2 * 8984 + 2178, 20146)
say("T20's Remark 18: with T18's 9278: 2·9278 + 2178 = 20734", 2 * 9278 + 2178, 20734)
say("T20's Remark 18: 'any O(18) ≤ 16128 would do': 2·16128 + 2178 = 34434 = 219190 − C(20,10)", 2 * 16128 + 2178, 219190 - C20)
say("referee j22a: with T18's 9772 as returned: 2·9772 + 2178 = 21722 (at most 34434: closed)", 2 * 9772 + 2178, 21722)
assert 21722 <= 34434 and 21722 <= 35558
say("T22's (18,4) with 9772: 6·9772 + 8206 = 66838", 6 * 9772 + 8206, 66838)
say("T22's (20,2) with 35558: 2·35558 + 8206 = 79322", 2 * 35558 + 8206, 79322)
say("T20's upper ends: 184756 + 35538 = 220294 and 184756 + 35558 = 220314", (C20 + 35538, C20 + 35558), (220294, 220314))
say("T18: 48620 + 9278 = 57898", C18 + 9278, 57898)
say("mine: with the 40012 of T20's 'By the Rules alone' for O(20): 2·40012 + 8206 = 88230 (at most 131498)", 2 * 40012 + 8206, 88230)
assert 88230 <= 131498 and 40012 <= 61646
# R1444 without Lemma W7 (its part 6)
say("R1444, part 6: 6·(168 + 254 + 34) = 2736", 6 * (168 + 254 + 34), 2736)
say("R1444, part 6: 100100 + 20880 + max(1728 + 8206, 2736 + 7714, 2736 + 7998) = 131714 (open)", 100100 + 20880 + max(1728 + 8206, 2736 + 7714, 2736 + 7998), 131714)
assert 131714 > 131498
say("the room of R1444's 580: (131498 − 100100 − 10470) = 20928 = 36·581 + 12", (131498 - 100100 - 10470, 36 * 581 + 12), (20928, 20928))
assert 100100 + 36 * 581 + 10470 <= 131498 < 100100 + 36 * 582 + 10470
say("R1264: 6·3215 + 3022 + 8206 = 30518 = 131498 − 100980; sub-case (ii) 3712 > 3215", (6 * 3215 + 3022 + 8206, 3712 > 3215), (131498 - 100980, True))
# the order of the rows (referee j22a) and the lead of the record
order = sorted([836930, 131450 + Z22, 131388 + Z22, 131166 + Z22, 131154 + Z22, 130880 + Z22, 130704 + Z22], reverse=True)
say("referee j22a: the rows in order", order, [836930, 836882, 836820, 836598, 836586, 836312, 836136])
say("referee j22a: 836930 − 836882 = 48 and 836930 − 835916 = 1014", (836930 - 836882, 836930 - 835916), (48, 1014))
# referee j22b's sums
say("referee j22b: with 131378 for (14,4,4): the most outside case (α) is max(131378, 131388, 131390) + 705432 = 836822 = 836930 − 108",
    (max(131378, 131388, 131166, 131154, 130880, 130704, 131390) + Z22, 836930 - 108), (836822, 836822))
say("referee j22b: case (α) on a modulus prime to 11: 87516 + 33728 + 2048 + 8204 = 131496", 87516 + 33728 + 2048 + 8204, 131496)
say("referee j22b: case (α) on a modulus prime to 7: 87516 + 33728 + 2048 + 7694 = 130986", 87516 + 33728 + 2048 + 7694, 130986)
assert "= 7694" in Q["n22_e7"]["text"]
say("referee j22b: on a modulus that 35 does not divide: max(131390, 130986, 131450) + 705432 = 836882", max(131390, 130986, 131450) + Z22, 836882)
say("referee j22b: without Lemma U20 (c), by its reading: 87516 + 4·8528 + (2048 + 120) + 7714 = 131510, 12 above 131498", (87516 + 4 * 8528 + 2048 + 120 + 7714, 131510 - 131498), (131510, 12))
say("R18a, part 7 (and referee j22b): 87516 + 4·8528 + 2178 + 7998 = 131804", 87516 + 4 * 8528 + 2178 + 7998, 131804)
say("R18a, Remark M: (iv) needs Lemma NH with at most 7692: 87516 + 4·8528 + 2178 + 7692 = 131498", 87516 + 4 * 8528 + 2178 + 7692, 131498)
print("sums22.py: the sums after the reports held")

# ---------- after the second looks: what the referees drew then, formed again (ASSERTED)
print()
print("(after the second looks) sums formed again:")
say("referee j22b, second look: the marked sum for the list (8,4,4,4,2), with N22's 7682: 87516 + 4·8528 + 2168 + 7682 = 131478 (at most 131498)", 87516 + 4 * 8528 + 2168 + 7682, 131478)
assert 131478 <= 131498 and 131510 - 131478 == 7714 - 7682
say("referee j22a, second look, for Remark F6: prime to 5: no case (α): at most max(130988, 131390, 131304) = 131390", max(130988, 131390, 131304), 131390)
say("   divisible by 5 and prime to 7: case (α) at most 130986, the other cases at most 131390: max = 131390", max(130986, 131390), 131390)
say("   every other first split at most 131450; so the most is max(131390, 131450) + 705432 = 836882", max(131390, 131450) + Z22, 836882)
say("T21's row (18,3) with Theorem Q's 89204: 62838 + 2·89204 = 241246", 62838 + 2 * 89204, 241246)
print("sums22.py: the sums after the second looks held")
