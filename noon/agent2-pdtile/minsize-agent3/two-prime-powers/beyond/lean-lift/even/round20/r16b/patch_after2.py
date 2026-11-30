"""one-off edit after the referee's report: parts 3 to 7 (static text)."""
import sys
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, s.count(old), old[:70]); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
N18A8 = sys.argv[1]
edit('part3a.md', [
("""and its consequences: η and η′ injective on S, |S| ≤ 544, |S| ≤ min(|N′(A)|, |N′(A′)|).""",
 """and its consequences: η and η′ injective on S, |S| ≤ 544, |S| ≤ min(|N′(A)|, |N′(A′)|). **(Changed after the report, its changes 1 and 2.)** (HU) is false, and so is the injectivity in general. In rounds two to six the program tested them as this item says, and no family built a signing without a least divisor: those runs say nothing for (HU). In the seventh round (after the report) the program tests (HS), |S| ≤ 544, as the hypothesis on S; it counts the multisets in which A or A′ has a signing without a least divisor and those on which η or η′ is not injective on S; and it asserts the clauses added after the report: (K) Fact K with the first sentence of Lemma I6, on A and on A′; (I20) |S| ≤ |N′(A)| + |Exc(A)|, and the same with A′; (I2) Lemma S20⁺ (0⁺): η injective on S if A is one full group (4,4,4,4,2) at a level of 5, likewise η′ and A′; (I6) η injective on S if no level of 5 is live for A, likewise η′ and A′; (V5) Remark V5; (Hb) with 64 and 36 for 128 and 68; (Ha2) in the wider form of the report's change 5."""),
("""and `test20.py` is the last.""", """`test20.round6.py`, and `test20.py` is the last, as it ran in the seventh round (seeds 71 to 76, after the report, two processes at a time), with the mode **"bx"**: R16a's B_X and its like on Z_15015 (A = A_X, P any two elements of it, P′ congruent to P modulo 55 and 91, or 65 and 77, crosswise, as in B_X)."""),
])
s = open('part3a.md', encoding='utf-8').read().rstrip('\n') + """
- After the report: `ax.py` (R16a's A_X and B_X counted by my programs: N′(A_X), the divisors of every signing of it, the signings without a least divisor; the pieces of B_X and the numbers of different η and η′ on S); `z1001.py` (the referee's multiset of twenty elements on Z_1001 with the kinds 11 and 13 together, and its 190 sub-multisets of eighteen); `rec2.py` (Remark R20′ (2⁺) on the three records).

"""
open('part3a.md', 'w', encoding='utf-8').write(s)
s = open('part3b.md', encoding='utf-8').read()
s = """**The hypotheses in the tests (added after the report, its change 2).** The lines above that say "failures of the hypotheses: none" are true of the runs and say less than they seem to: in rounds two to six the "hypotheses" were (HU) and the injectivity of η and η′ on S, and **both fail**: (HU) on R16a's A_X, the injectivity on R16a's B_X (`ax.py`, above). The families of rounds two to six never built a signing without a least divisor, so they could not see it. The seventh round has a family built on A_X: there A has 4 signings without a least divisor in every multiset, η or η′ is not injective on S in some of them (the list has the numbers), and the new Lemma I20, Fact K and Lemma I6 are asserted on them without a failure. (HS) and (HN) did not fail in any run; for (HS) that says little, since outside the family on A_X no η with two preimages was built.

""" + s
open('part3b.md', 'w', encoding='utf-8').write(s)
edit('part3b.md', [
("""| 20 MET and 6 MET on built structures; the sum 26 not met |""", """| 20 MET and 6 MET on built structures; the sum 26 MET (after the report, its change 6: the referee's multiset on Z_1001 has 20 at 77 and 6 at 91, counted by `z1001.py`; as returned: "the sum 26 not met") |"""),
("""(the clause "\\|S\\| ≤ 544", printed as a failure of (HU) if it failed) | MET (544: the records) |""", """(the clause "\\|S\\| ≤ 544") | MET (544: the records) |"""),
("""| Lemma S20 (0): an η with two preimages lies in E_x(A) | no η with two preimages was met | |""", """| Lemma S20 (0): an η with two preimages lies in E_x(A) | under its hypothesis no η has two preimages (Lemma S20⁺ (0⁺)); an η with two preimages was met only in the family on A_X, where (0) does not apply | |"""),
("""| Lemma S20 (b): 128, and 68 | `test20.py` (Hb) | NOT met: 32 is the largest in both cases |""", """| Lemma S20 (b): 64 (as returned: 128), and 68 | `test20.py` (Hb: 128 and 68 in rounds two to six; 64 and 36 in the seventh) | NOT met: 32 is the largest in both cases |"""),
("""Ha2: (a′) for every C of 3-split (6,6,4), the sixth round) | asserted, no failure (the list has the number of multisets under Ha2) |""", """Ha2: (a′) for every C of 3-split (6,6,4), with "none" in the sixth round and with "at most one" in the seventh) | asserted, no failure (the list has the numbers of multisets under Ha2) |"""),
("""| Lemma D, Lemma I20 | (HU) and the injectivity are asserted on every multiset | no failure |""", """| Lemma D; Lemma I20 in its new form: \\|S\\| ≤ \\|N′(A)\\| + \\|Exc(A)\\| | `test20.py` (I20), seventh round. (As returned this line read "(HU) and the injectivity are asserted on every multiset: no failure"; both fail on A_X and B_X: the paragraph above) | not met with equality: B_X has \\|S\\| = 28 against 30 + 4; an η with two preimages occurs (`ax.py`, and the family "bx") |"""),
("""| 32 MET; of the 8, 6 met (family "k11A") |""", """| 32 MET; """ + N18A8 + """ |"""),
("""| the arithmetic of the tables | `rows16.py`, `tables20.py` | asserted |""", """| Fact K (the sums ±14; ±4, ±18; ±6 by kind, the forms of e′, the chain) and Lemma I6, first sentence (ADDED) | `test20.py` (K), on A and A′ of every multiset of the seventh round | asserted, no failure; the kinds 11 and 13 and the signings without a least divisor occur in the family on A_X |
| Lemma S20⁺ (0⁺) (ADDED): η injective if A is one full group (4,4,4,4,2) | `test20.py` (I2), seventh round | asserted, no failure (the list has the number of multisets) |
| Lemma S20⁺ (b2⁺) (ADDED): 36; and 34026 | `test20.py` (Hb), seventh round; 34026 through (R) | NOT met: 32 is the largest; the largest Bad \\ F_0 with C meeting all five classes is in the table (cases b1, b2) |
| Lemma I6 (ADDED): η injective if no level of 5 is live for A | `test20.py` (I6), seventh round | asserted, no failure (the list has the number of multisets) |
| Remark V5 (ADDED): at most 31872 without a live level of 5 for B | `test20.py` (V5), seventh round | the list has the largest value met |
| Remark R20′ (2⁺) (ADDED): \\|E(A)\\| = \\|E(A′)\\| = 32, E_x empty | `rec2.py`, on the three records | holds for the three records (asserted) |
| (HS): \\|S\\| ≤ 544 | `test20.py`, every multiset, as "\\|S\\| ≤ 544" | 544 met only where Lemma S20 (0) applies; in the family on A_X the list has the largest \\|S\\| |
| the arithmetic of the tables | `rows16.py`, `tables20.py` | asserted |"""),
])
edit('part3c.md', [
("""(3) **No two signings of S with one η were met in any multiset** (η and η′ were injective on S every time), so the parts that count "at most two-to-one" (Lemma D, Lemma S20 (0) and (b), Theorem R20 (v)) are tested only through their bounds, and Lemma S20 (0)'s sentence "an η with two preimages lies in E_x(A)" is not probed by a positive case.""",
 """(3) (Changed after the report.) Two signings of S with one η were met only in the seventh round's family built on R16a's A_X; in rounds one to six η and η′ were injective on S every time. So before the report the parts that count "at most two-to-one" were tested only through their bounds; and the bound of the new Lemma I20 was not met with equality."""),
("""(5) (HU) is asserted on the two sub-multisets of eighteen of every multiset counted; that is a test of a consequence on few structures, not of the lemma.""",
 """(5) (Changed after the report.) (HU), which the programs of rounds two to six asserted on the two sub-multisets of eighteen of every multiset, is false; those families had no signing without a least divisor. (HS) is tested on every multiset, but signings without a least divisor are built only in the family on A_X, where |S| stays far below 544: the tests say nothing on whether (HS) can fail."""),
])
edit('part45.md', [
("""(nothing here uses Lemma U16; (HU) is its statement for eighteen)""", """(nothing here uses Lemma U16; (HU), the false hypothesis of the text as returned, was its statement for eighteen)"""),
("""**Lemma I20** is R14a's Lemma I given (HU).""", """**Lemma I20** as returned was R14a's Lemma I given (HU), which is false; in its new form it is the referee's wording of what Lemma D gives, and R16a's Lemma I20 (a)."""),
("""**The hypotheses (HN), (HU)**: the brief's leads ("a Lemma N20", "a statement for EIGHTEEN elements ... of the kind of Lemma U16"), in the form my proof needs.""", """**The hypotheses**: (HN) is the brief's lead ("a Lemma N20") in the form my proof needs; (HU), as returned, was the brief's other lead ("a statement for EIGHTEEN elements ... of the kind of Lemma U16") and is false (R16a's A_X); (HS), which stands in its place, is the referee's wording."""),
])
s = open('part45.md', encoding='utf-8').read()
a = s.index("\n## 5. Whose is what")
s = s[:a].rstrip('\n') + """
- **After the report** (second sitting): the report `round20/report-referee-r16b.md` read whole; of the referee's folder only the list of its files. **R16a as returned**: the statements of its part 1 (from its small facts to its Remark R20″) and its lines on A_X and B_X read; its proofs not read. **T20 as returned**: the statement of its Lemma N20 read, nothing else. **The three reports** `report-referee-r16a1.md`, `report-referee-r16a2.md`, `report-referee-t20a.md`: their heads and the lines that Remark X quotes. R10 and T19 are still not opened: the credits of the report's change 4 are taken on the referee's word. Nothing of R16a, T20 or these reports is used in a lemma or theorem; the statements added after the report rest on this text's own "Given" and on the referee's arguments, which I checked line by line.
""" + s[a:]
s = s.rstrip('\n') + """
- **Credits after the report (its change 4, in its words where it gives words).** "The one count that is new, n(10) = 10" is not new: R10's proof of Fact O has the same four cases and the 20. For "only the first live level of 7", T19's Lemma L7 (nineteen elements) is to be named. For Lemma S20 (0), (F.4) and Lemma E20: R16a has the like statements from this morning, independently (Lemma I20 (b) with U18 (III), Lemma V18, Fact E20), and T20 has the like of Lemma E20 (Lemma N20 (a)). So of what part 5 called mine "as far as I know", what stays is: the count through the pattern Q5 and the kinds 11 and 13 in Lemma S20 (0), (a) as an argument of its own (R16a reaches the same 544 by its Lemma U18), and in Lemma E20 the step for ((6,3,3,1^8); 0) and the parity step for q = 13, as far as the referee's search and mine go.
- **The referee's** (added after the report; each marked where it stands): Fact K (in its words not new in content: R16a's Fact E18⁺), Lemma I6, Lemma S20⁺, Remark V5, Remark R20′ (2⁺), the 64 of Lemma S20 (b), the wider Lemma H20 (a′), the sentence in the last step of the proof of Lemma E20, the hypothesis (HS) and the wording of the new Lemma I20; the multiset on Z_1001 with the kinds 11 and 13 together (its copy B's). **R16a's**: the multisets A_X and B_X, the fact that (HU) is false, and Exc(A) as a word. **Mine**: Theorem R20 (vi) as a consequence, and Remark X.
"""
open('part45.md', 'w', encoding='utf-8').write(s)
edit('part67.md', [
("""the one count that is new, n(10) = 10 (eleven elements at powers of 7: at most 20 signings), and the claim""", """the count n(10) = 10 (eleven elements at powers of 7: at most 20 signings; not new: by the report it stands in R10's proof of Fact O), and the claim"""),
("""The bounds 128 and 68 of (b) are not met (32 is the most my counts have), so they are tested only from above.""", """The bounds of (b), 64 (as returned 128) and 68, are not met (32 is the most my counts have), so they are tested only from above."""),
("""(HU) is asserted on the two eighteen-element sub-multisets of every multiset counted, with no failure, which is no proof.""", """(HS) did not fail on any multiset, which says little (part 3); (HU), which stood here as returned and which my programs asserted "with no failure", is false."""),
("""(HU), the least-divisor lemma for eighteen elements: not attempted; Lemma S20 (0) shows how far a group (4,4,4,4,2) of A goes without it.""", """(HS), |S| ≤ 544 where neither A nor A′ is one full group (4,4,4,4,2): not attempted beyond Theorem R20 (vi), which leaves the multisets for which each of A and A′ has a live level of 5. (As returned this item named (HU), "the least-divisor lemma for eighteen elements: not attempted". It is false: there is no such lemma.)"""),
])
s = open('part67.md', encoding='utf-8').read()
a = s.index("1. **Lemma S20 (0)**")
s = s[:a] + """0. **(Added after the report; first, because nobody has read it.)** The statements added after the report: (i) Fact K, the case q = 11: that for r even σ(T) − v = ±7 by (Z), and the two sub-cases "no even subclass" and "one"; the case q = 13: that 11 does not divide e″; (ii) Lemma I6: the step through the minimal members of D(η), which is mine; (iii) Lemma S20⁺ (b2⁺): that "bad at a multiple of 5 with its top levels live" puts η among the 2 signings of (F.4); (iv) Theorem R20 (vi): that the multisets left are exactly those named; (v) Remark X: it reads R16a and T20 as returned, by their statements only, and quotes reports; it is a comparison, not a proof.
""" + s[a:]
s = s.rstrip('\n') + """
- **Tried first, and false (added after the report).** (HU), a least-divisor statement for eighteen elements of the kind of R14a's Lemma U16, was my hypothesis for |S| ≤ 544 outside the structure (4,4,4,4,4). I tested it and its consequence, the injectivity of η on S, on every multiset of rounds two to six and wrote "no failure". R16a's A_X refutes it; my families had no signing bad at two divisors of which neither divides the other. What would have caught it: listing, as R16a did, the sums that each pair of primes allows (55 and 91 share the sum 6; 65 and 77 the sum 18) before taking the statement as a hypothesis.
"""
open('part67.md', 'w', encoding='utf-8').write(s)
print('parts 3 to 7 edited after the report')
