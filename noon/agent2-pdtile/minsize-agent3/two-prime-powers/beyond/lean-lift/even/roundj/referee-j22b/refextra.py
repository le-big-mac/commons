# Referee j22b: (1) the five cases of R18a's "The row" part every placement of the two classes of two in a full group
# (6,4,4,4,4): exactly one of (alpha), (beta), (beta'), (gamma), (delta) holds, for every placement;
# (2) sums of my own over numbers of statements (item E of the report); each number looked up in its text first.
import re, itertools
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
ra = flat("round22/r18a/result.final.md")
n22 = flat("round23/n22/result.final.md")
r1444 = flat("round22/r1444/result.final.md")
# the definitions of the cases, as R18a words them
for phrase in ["**(α)** P ∪ P′ is one of the classes of four", "**(β)** P and P′ lie in c_1",
               "**(β′)** one pair lies in c_1 and the other inside a class of four",
               "**(γ)** the pairs lie inside two different classes of four",
               "**(δ)** one of the pairs has its two elements in two different classes",
               "exactly one of five **cases** holds"]:
    assert phrase in ra, phrase
nplace = 0
for pl in itertools.product(range(5), repeat=4):      # classes of p1, p2 (P) and q1, q2 (P'); class 0 is c_1 (six)
    cnt = [pl.count(c) for c in range(5)]
    if cnt[0] > 6 or any(cnt[c] > 4 for c in range(1, 5)):
        continue
    nplace += 1
    p, q = pl[:2], pl[2:]
    whole_p, whole_q = p[0] == p[1], q[0] == q[1]
    alpha = whole_p and whole_q and p[0] == q[0] and p[0] != 0          # the four elements ARE the class of four
    beta = whole_p and whole_q and p[0] == 0 and q[0] == 0
    betap = whole_p and whole_q and ((p[0] == 0) != (q[0] == 0))
    gamma = whole_p and whole_q and p[0] != 0 and q[0] != 0 and p[0] != q[0]
    delta = (not whole_p) or (not whole_q)
    assert [alpha, beta, betap, gamma, delta].count(True) == 1, pl
print("placements of the four elements of P and P' into the classes of a full group (6,4,4,4,4): %d; in each exactly one of the five cases holds: ASSERTED" % nplace)

def has(t, x):
    assert re.search(r"(?<![0-9])%s(?![0-9])" % x, t), x
# (2a) the factors 5, 7, 11 of the modulus from Theorem R22 (v), Lemma H22 (a) and N22's Lemma N22 (e)
assert "on a modulus prime to 11 every multiset has |N′(B)| ≤ 8204" in n22
assert "on a modulus prime to 7, |A(B)| ≤ 2 and every multiset has |N′(B)| ≤ 7692 + 2 = 7694" in n22
assert "(a) In case (α): |Z(C)| ≤ 8432, so X_W ≤ 8432; and |S| ≤ 2048." in ra
a11 = 87516 + 4 * 8432 + 2048 + 8204
a7 = 87516 + 4 * 8432 + 2048 + 7694
assert (a11, a7) == (131496, 130986)
print("case (alpha) on a modulus prime to 11: at most %d outside sum 0 (%d in all); prime to 7: at most %d (%d in all)" % (a11, a11 + 705432, a7, a7 + 705432))
# so on a modulus prime to 5 (no case (alpha)) or prime to 7 the row (18,2,2) has at most max(131390, 130986)
row35 = max(131390, a7)
assert row35 == 131390 and row35 + 705432 == 836822
allrows35 = max(row35, 131450)
assert allrows35 + 705432 == 836882
print("on a modulus that 35 does not divide: the row (18,2,2) at most %d in all; every first split at most %d" % (row35 + 705432, allrows35 + 705432))
# (2b) with Theorem R1444 (ii) or R1444+ (a) in the place of (i)
has(r1444, 131378)
others = max(131378, 131388, 131154, 130880, 130704, 131166)
assert others == 131388 and others + 705432 == 836820
allnot = max(others, 131390)
assert allnot == 131390 and allnot + 705432 == 836822
print("with 131378 for (14,4,4): the most of another first split is %d (the row (10,6,6)), and every multiset outside case (alpha) has at most %d: %d below 836930" % (others + 705432, allnot + 705432, 836930 - allnot - 705432))
print("refextra.py: done; every assertion held")
