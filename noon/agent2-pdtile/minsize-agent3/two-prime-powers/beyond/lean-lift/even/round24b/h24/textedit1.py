import re
s = open('part1.md').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a)); s = s.replace(a, b)
# renumber: old 4 (table) -> 5, old 5 (theorem) -> 6, old 6 (corollary) -> 7
rep("**Statement 6 (Corollary H24c", "**Statement 7 (Corollary H24c")
rep("*Given: Statement 5; N24's Lemma N24 with (b).*", "*Given: Statement 6; N24's Lemma N24 with (b).*")
rep("**Statement 5 (Theorem H24: twenty-four elements that are not heavy).** *Given: Statements 1 to 4;", "**Statement 6 (Theorem H24: twenty-four elements that are not heavy).** *Given: Statements 1 to 5;")
rep("and by its case in Statement 4:", "and by its case in Statement 5:")
rep("**Statement 4 (Fact L5⁺:", "**Statement 5 (Fact L5⁺:")
rep("for Statement 5 (e)", "for Statement 6 (e)")
rep("and no statement here changes: Statement 5 says where", "and no statement here changes: Statement 6 says where")
rep("Lemma N24 (e) only for Statement 6 (e) (|A(B)| ≤ 2048 when 11 has no live level, |A(B)| ≤ 8 and N_7(B) = ∅ when 7 has none)", "Lemma N24 (e) only for Statement 6 (e), in these words of its statement: \"On a modulus prime to 7: |A(B)| ≤ 8\"")
# Statement 3 (d): 68 is met
rep("five equal sums on H; 64 is met: part 3);", "five equal sums on H; 68 is attained: part 3);")
# the new Statement 4, before the table
new4 = """**Statement 4 (Lemma V: two even full groups; U20's (E3) with two groups).** *Given: Statement 1 (c); (F1) in both directions, (F2), Lemma G (i), (iii); Fact E; (8.2), (8.4), (8.6).* Let i be the lowest level of 5 with a pure signing, and suppose that level i has at least two full groups and that no class of B modulo 5^i has exactly one element. Then level i has exactly two full groups, both even, with at most four other elements; every class modulo 5^i has two, four or six elements; no level below i is live; and **N′(B) = (Pure_i(B) \\ F_0(B)) ∪ A(B)**, so |N′(B)| ≤ P(S) + 2056 ≤ **3688 = 1632 + 2056** (1632 at (4,4,2,2,2)+(2,2,2,2,2)).

"""
rep("**Statement 5 (Fact L5⁺:", new4 + "**Statement 5 (Fact L5⁺:")
# the table statement: case C split
rep("- *C* (at least two full groups, and either a class of one element and at least five groups, or no class of one element): 98. **In case C Tool 1's number is at most 2016** (at (9,1^4)+(1^5) with three classes of two in three groups and at (1^5)+(1^5) with classes (10,2,2) in three groups; then 1680); when there is no class of one element, there are exactly two full groups, both even, every class has two, four or six elements, and Tool 1's number is at most 1632 (at (4,4,2,2,2)+(2,2,2,2,2)).",
    "- *V* (at least two full groups and no class of one element): 7; there are then exactly two full groups, both even, with largest size at most 6 and largest plus least at most 8, the classes outside have two or four elements, and Tool 1's number is at most 1632 (at (4,4,2,2,2)+(2,2,2,2,2); then 1630, 1568);\n- *C* (at least two full groups, a class of one element and at least five groups): 91. **In case C Tool 1's number is at most 2016** (at (9,1^4)+(1^5) with three classes of two in three groups and at (1^5)+(1^5) with classes (10,2,2) in three groups; then 1680).")
rep("Each is in exactly one of these cases:", "Each is in exactly one of these seven cases:")
# the theorem: cases
rep("*M:* at most 12364. *C:* N_5(B)", "*M:* at most 12364. *V:* at most 3688. *C:* N_5(B)")
rep("**Statement 2 (Lemma M: a level of 5 with a class of one element and at most four groups).** *Given: Statement 1;", "**Statement 2 (Lemma M: a level of 5 with a class of one element and at most four groups).** *Given: Statement 1 (a), (b);")
open('part1.md', 'w').write(s)

s = open('part2.md').read()
rep("**Proof of Statement 6.** N24's Lemma N24 with (b) for the heavy lists; Statement 5 for the others;", "**Proof of Statement 7.** N24's Lemma N24 with (b) for the heavy lists; Statement 6 for the others;")
rep("**Proof of Statement 5.** (a) is the last line", "**Proof of Statement 6.** (a) is the last line")
rep("**Proof of Statement 4.** The program", "**Proof of Statement 5.** The program")
rep("S is one of the 661 structures of Statement 4.", "S is one of the 661 structures of Statement 5.")
new4p = """**Proof of Statement 4.** By (P) every full group is odd or even. A full group without a class of one element has at least ten elements, an odd one at least fifteen (five odd sizes of at least 3): two full groups are both even (15 + 10 > 24), a third does not fit, and at most four elements lie outside them. A full group has then at most fourteen elements and four classes of at least two beside any class: its classes have two, four or six elements and its largest and least sizes add up to at most 8 (a largest size 6 leaves eight for the four others). The classes outside have even size (by (P)), at most four. So every class modulo 5^i is even, and no level below i is live (Statement 1 (c)). Let ε ∈ N′(B), bad at e′ = 5^k·e″ > 1 with all levels live, 5 ∤ e″ ((F2)). k = 0: ε ∈ A(B). k ≥ 1: k ≥ i. k = i, x of order e″: in each full group, for a least class Q and any class c, (ε|c, −ε|Q) is a signing of at most eight elements, an even number, bad at e″: sum 0 (Fact E); a class outside has slice 0 and sum 0 (Fact E); so every group has five equal sums and ε is bad at 5^i ((F1), x = 1): ε ∈ Pure_i(B) \\ F_0(B). k > i: as in the proof of Statement 3 (e), ε|c ∈ N(c) for every class c modulo 5^i; each has two, four or six elements, so sum 0 ((8.2), (8.4), (8.6)): ε ∈ F_0(B), which is excluded. Both sets lie in N′(B). The numbers: `tabh24.py` (asserted). ∎

"""
rep("**Proof of Statement 5.** The program", new4p + "**Proof of Statement 5.** The program")
rep("that in case C a structure without a class of one element has exactly two full groups, both even, with largest size at most 6, and classes outside of at most four elements; that in case C a structure with a class of one element has at least five groups.",
    "that a structure of case V has exactly two full groups, both even, with largest size at most 6, largest plus least at most 8, and classes outside of at most four elements; that a structure of case C has at least five groups.")
rep("""*At least two full groups and no class of one element.* Case C: two even full groups, and every class modulo 5^i has two, four or six elements (Statement 4). A signing bad at 5^k, k > i, restricted to a class c modulo 5^i is bad at 5^k (as in the proof of Statement 3 (e)), so it has sum 0 on every class ((8.2), (8.4), (8.6)) and lies in F_0(B). So again N_5(B) \\ F_0(B) = Pure_i(B) \\ F_0(B), of P(S) ≤ 1632 signings.
*In case C:* by N24's Lemma C24,""", """*At least two full groups and no class of one element.* Statement 4: at most 3688.
*In case C:* by N24's Lemma C24,""")
rep("So |N′(B)| ≤ max(14572, 17440, 11016, 14942, 12364, 16588) = 17440.", "So |N′(B)| ≤ max(14572, 17440, 11016, 14942, 12364, 3688, 16588) = 17440.")
rep("""(e) *A modulus prime to 11:* |A(B)| ≤ 2048 (N24's Lemma N24 (e)). In case E24,""", """(e) *A modulus prime to 11:* 11 has no live level, so A_11(B) = ∅, and by the statement of N24's Lemma A24: |A(B)| ≤ 2016 unless B is one of the four full groups of (A7), and for these A_17(B) = A_19(B) = ∅ and A_13(B) holds only signings of the kind b = 0, which exist only if level a_11 of 11 has the form (E5) ((A13)): none here. So A(B) = A_7(B) and |A(B)| ≤ 2048 (N24's proof of its (e) has the same lines). In case E24,""")
rep("the other cases have at most 16588. *A modulus prime to 7:* |A(B)| ≤ 8 (N24's Lemma N24 (e)) and N_7(B) = ∅ (7 has no live level).", "the other cases have at most 16588, and (a) 14572. *A modulus prime to 7:* |A(B)| ≤ 8 (N24's Lemma N24 (e), in the words of its statement) and N_7(B) = ∅ (7 has no live level, and a signing of N_7(B) is bad at a divisor whose levels are live and whose largest prime is 7).")
rep("Cases E⁺, O24, M: the numbers of (b) with 8 for 2056, at most 12870 + 16 + 8.", "Cases E⁺, O24, M, V: the numbers of (b) with 8 for 2056, at most 12870 + 16 + 8.")
open('part2.md', 'w').write(s)
for f in ('part5.md', 'part6.md', 'part7.md'):
    s = open(f).read()
    if f == 'part5.md':
        rep("- **Statement 4:** the table is the like", "- **Statement 4** is U20's (E3) once more, for two even full groups (U20's own (E3) has one full group; at twenty-two two even full groups hold twenty elements too, and U20's Theorem E sends them to its crude last case).\n- **Statement 5:** the table is the like")
        rep("Mine: the finer form of a structure (the groups that are not full are counted), the sorting into six cases, and the numbers 2016 and 1632 of case C.", "Mine: the finer form of a structure (the groups that are not full are counted), the sorting into seven cases, and the numbers 2016 and 1632 of cases C and V.")
        rep("- **Statement 5:** the case list is U20's Theorem E", "- **Statement 6:** the case list is U20's Theorem E")
        rep("that N24's own sum 14572 closes every structure that Statements 2 and 3 leave", "that N24's own sum 14572 closes every structure that Statements 2, 3 and 4 leave")
        rep("- **Statement 6** is a reading aid, the like of U20's Statement 9.", "- **Statement 7** is a reading aid, the like of U20's Statement 9.")
    if f == 'part6.md':
        rep("1. **The case list against the table (Statement 4 and the proof of Statement 5 (b)).**", "1. **The case list against the table (Statement 5 and the proof of Statement 6 (b)).**")
        rep("`tabh24.py` asserts that each of the 661 is in exactly one case", "`tabh24.py` asserts that each of the 661 is in exactly one case")
        rep("(and Statement 5 (a) only if by more than 2868)", "(and Statement 6 (a) only if by more than 2868)")
        rep("5. **Statement 5 (d), the converse:**", "5. **Statement 6 (d), the converse:**")
        rep("6. **Statement 5 (e)** was written last.", "6. **Statement 6 (e)** was written last.")
    if f == 'part7.md':
        rep("every multiset with it has the structure of Statement 5 (c)", "every multiset with it has the structure of Statement 6 (c)")
    open(f, 'w').write(s)
print('text edits made')
