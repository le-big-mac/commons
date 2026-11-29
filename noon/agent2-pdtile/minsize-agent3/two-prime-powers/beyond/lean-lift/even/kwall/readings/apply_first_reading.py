"""Round Z: the first reading (report-reader.md; 32 findings, 26 required; the offered ones taken where they change a
sentence) applied to the sources of section 28 and of the lines that go with it.  Run once; the texts as read are in
as-first-read/."""
import os
def load(p): return open(p, encoding='utf-8').read()
class T:
    def __init__(self, p): self.p = p; self.s = load(p)
    def sub(self, a, b):
        assert self.s.count(a) == 1, (self.p, self.s.count(a), a[:70]); self.s = self.s.replace(a, b)
    def line(self, start, new):
        L = self.s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
        assert len(k) == 1, (self.p, len(k), start); L[k[0]] = new; self.s = '\n'.join(L)
    def after_line(self, start, new):
        L = self.s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
        assert len(k) == 1, (self.p, len(k), start); L[k[0]+1:k[0]+1] = new; self.s = '\n'.join(L)
    def done(self): open(self.p, 'w', encoding='utf-8').write(self.s)

d = T('section-28.draft.md')
# 21, 29, 32: the box
d.sub("then u_A(D) < 0.0218474, whatever the sizes; and u_A(D) < U_1* < 0.0183225 if n_1 + n_2 ≤ 8. (Section 21's first text gives 0.042208 for all sizes; section 27's role E1 has U_1* for n_1, n_2 ≤ 4.)",
      "then u_A(D) < 0.0218474, whatever the sizes; and u_A(D) < U_1* if n_1 + n_2 ≤ 8, where U_1* is the constant of section 27's role E1 (0.0183225, rounded up; exactly 0.018322497…). (The weights of section 21's first text sum to less than 0.042208 for all even sizes, by role E1's program; section 27's role E1 has U_1* for n_1, n_2 ≤ 4.)")
d.sub("Then x(B) ≤ 1/32 for n = 6 and for n = 8 (attained when 3 divides the modulus),", "Then x(B) ≤ 1/32 for n = 6 and for n = 8 (attained only when 3 divides the modulus; otherwise x = 0),")
d.sub("where the chain of section 17's first text gives 0.1113 to 0.1548.", "where the chain of section 17's first text gives 0.1113 (for ten elements) to 0.1548, and the late remark of section 17's third text 5/64 and 153/2048 for ten and twelve.")
# 3
d.sub("and role W3's Theorem 2 and role W1's text each say that it would follow for every decoration under hypotheses, which the proved bounds do not meet (role W2 has 0.0218474 where they suppose 0.0183225; role W1 has 17/256 for ten elements where role W3 supposes 15/256).",
      "and role W3's Theorem 2 (c) and role W1's statement 7 each say that it would follow under hypotheses, which the proved bounds do not meet (role W2 has 0.0218474 where role W1's statement 7 supposes 0.0183225 and role W3's (c) supposes 0.018322498, or 0.02 in its last form; role W1 has 17/256 for ten elements where the first form of role W3's (c) supposes 15/256; role W1's statement 7 is, in its words, \"a check, not a theorem of mine\", for the pairs of sizes up to 100).")
# 5, 19
d.sub("(role E1's constant U_1* < 0.0183225 is a sum of largest weights over all patterns, which no one decoration has together; the record decoration of section 21 has 90113/8388608 = 0.010742 there, by role E1's text).",
      "(Role W1's statement 7 says the first half in its own words, under its hypothesis that 0.0183225 holds for all even layers: \"the layers of six or more elements are not what holds the bound at 1 + (4/3)(1/8 + U)\"; role W3's text says the second half of the case where both its targets hold: \"what is left then is u_A for pairs\". Role E1's constant U_1* is a sum of largest weights over all patterns, for which that text has no joint bound; the record decoration of section 21 has 90113/8388608 = 0.010742 there, by role E1's text.)")
# 20: Given
d.sub("with the sums as role E1's program printed them and one constant got by a subtraction), its Theorem P (section 21's third text: its Theorem 1 and an inequality from inside its proof), role E2's Corollary 4 (i) for the decorations that are not of shape (1b), and the first text's division.",
      "with the sums as role E1's program printed them and one constant got by a subtraction, and role E1's Theorem A (c) with its constant U_1* for layers of two or four), its Theorem P (section 21's third text: its Theorem 1 and an inequality from inside its proof), role E2's Corollary 4 (i) for the decorations that are not of shape (1b), section 21's first text's division, and role E1's Lemma 2.")
d.sub("from a remark that was added late there and has since been read by that text's referee)", "from a remark that was added late there and has since been read and passed by that text's referee)")
d.line("- *Role W2's Theorem 3*:", "- *Role W2's Theorem 3*: its Proposition 1 (role E1's step (★), the proof of its Lemma 3 and its Lemma 3a) and its Theorem 2 (from section 21's first text its cells and slices, its Lemmas N and R, the two bounds in the proof of its Lemma C, and the first paragraph, one formula and the last case of the proof of its Lemma P′); that text's Lemmas C, E° and E5; for the second claim role E1's Lemma 3 (ii); and its sums with their tail (from section 18's first text, through role E1's Theorem A (c)).")
d.line("- *Role W1's Theorems 5 and 6*:", "- *Role W1's Theorems 5 and 6*: from section 17's third text its slice criterion, its step-down, its count of live levels, its Lemmas P and G, the idea and two rules of its Proposition 5 and its remark on deeper levels; from section 17's first text Theorems A and B and its bounds for β; β(3) to β(8); role E1's Lemma 2; for the shapes of equality in Theorem 5 also the proof of β(6) in section 17's first text and (X6) of section 21's third text. Its Lemma B (used in Theorem W for the events away from 3): Theorem 2 (0) of section 21's first text and role E1's Lemma 3a. Its Lemma D (used in Theorem W in three rows): its Lemmas A, B and C and Theorems 5 and 6.")
# 12
d.sub("(by the combination's referee; any bound up to 0.04996 for ten elements would do).",
      "(by the combination's referee; any bound up to 0.04996 for ten elements would do). Nobody of this round read the proof of that theorem: role W1 \"only the statement … whether it is conditional I did not check\"; its referee notes that \"by that text's own Status its constant includes a tail from\" section 18's first text, and that the number \"is not tested beyond y = 1/512\"; the combination's referee read \"the statement of Theorem 2 only\". The theorem was refereed with section 21's first text.")
# 27: role W3's bullet
d.sub("the cost of a layer is then the chance Z of that event with both sign sums 0 and the chance G with sums not both 0, bounded by products (its Lemma G) of the numbers x of the two classes;",
      "the cost of a layer is then the chance Z of that event with both sign sums 0 and the chance G with sums not both 0, bounded by products (its Lemma G) of the numbers x and c of the two classes;")
d.sub("With the bounds for x that the earlier texts give, the recursion alone does not get below 1.247776", "With the bounds for x that the earlier texts give, and the first text's 0.042208 for the divisors, the recursion alone does not get below 1.247776")
# 28: role W2's bullet
d.sub("The other part is empty for n_1 + n_2 ≤ 8 and is not for larger layers:", "The other part is empty for n_1 + n_2 ≤ 8 and need not be for larger layers:")
d.sub("For d = 3·q^j it bounds the other part by a count over cells with a Hölder constant (its Theorem 2; for one cell and q = 5 a sharper bound, its Proposition 4), and sums the weights over all patterns (its Theorem 3): 0.0218474.",
      "For d = 3·q^j it bounds the other part by a count over cells with a Hölder constant (its Theorem 2), and sums the weights over all patterns (its Theorem 3): 0.0218474. (Its Proposition 4, for one cell and q = 5, lowers the bound for the whole event through the part with equal sums; the 0.0218474 does not use it.)")
d.sub("its guess that role E1's weights hold for all even layers (which would give U_1* for every layer) is supported only by searches.",
      "its guess that role E1's weights hold for all even layers (which would give U_1* for every layer) is supported only by searches: its own and, in the final text's words, \"at composite m by the referee's runs alone, and these reach one modulus only\".")
# 11
d.sub("its (M): at most 1/256 at every divisor 3·5^j.",
      "its (M): at most 1/256 at every divisor 3·5^j. The referee offered this reading and did not require it; the sentence went into the text after the second look, and the referee has not read it as made. Role E1 had (M) for layers of two or four. Neither the referee nor the author checked what the first text derives from (M), nor whether later texts have overtaken it (that text wanted it for a bound 1.2524).")
# 2, 29: role W1's bullet
d.sub("a bound for the chance G that uses the depths and is about half of one of the two main terms of the product bound", "a bound for the chance G that uses the depths and is smaller than the product bound by about half of one of its two main terms")
d.sub("a table computed as a maximum over shapes under five rules, sorted by the largest prime at which a signing is bad", "a table computed as a maximum over shapes under a handful of rules, sorted by the largest prime at which a signing is bad")
d.sub("The bounds are 1.6 to 2 times the largest values seen for ten to fourteen elements; no exact value is proved from ten on.",
      "The bounds are 1.6 to 2 times the largest values seen for ten to fourteen elements, and more beyond (the referee's largest values for sixteen to twenty-two elements are \"all below 0.44·x̄*(n)\"); no exact value is proved from ten on.")
# 7, 25, 32: the combination's bullet
d.sub("(it takes role W3's module for the quantities of that text)", "(it imports role W3's module for t_1, c_n, ξ, that text's bounds for x and its constants; the second route's Φ and the rows above 240 are written in it after role W3's program)")
d.sub("What the parts give without each other, by the same program: W3 with W2's constant 1.205414 (binding (6, 14), by the route without recursion); W3 with W1's bounds 1.211346 (binding (2, 6)); all three with the product bound in place of Lemma D 1.193470 (binding (10, 10)).",
      "What the parts give without each other: W3 with W2's constant 1.205414 (binding (6, 14), by the route without recursion; a run of role W3's own program, whose printed line, and my board posts of 22:49 and 23:53 UTC, have 1.205415, one unit of the last place more than the rounding up); and by my program: W3 with W1's bounds and its Lemma D 1.211346 (binding (2, 6)); all three with the product bound in place of Lemma D 1.193470 (binding (10, 10)).")
d.sub("and of W1's table only the values for 10 to 18 elements are needed (the referee's count).", "and of W1's table only the values for 10, 14, 16 and 18 elements are needed (the referee's count, at its second look).")
# 15: Whose, the leads and the counts
d.sub("the recursion in its rough form with the two events, the passage from a class to its third, the product bounds and the idea of a table over all pairs.",
      "the recursion in its rough form with the two events, the passage from a class to its third, the remark that a layer can be flat through a relation other than equal class sums, the product bounds, and a table over all pairs of sizes against the fixed point of pairs (a table over all pairs with a tail is, for powers of 3, already in section 21's third text, by role W3's account).")
d.sub("Two things in that brief were wrong, and roles W1 and W3 each found the first for itself:", "Two things in that brief were wrong; roles W1 and W3 each found the first for itself, and role W3 the second:")
d.sub("(at 78 with the bounds of the late remark of section 17's third text, by its referee);",
      "(at 78 with the bounds of the late remark of section 17's third text for ten and twelve elements, by role W1's referee, recounted by the author; both counts with the product bound and with 0.0183225 supposed for every layer, as in my table);")
d.sub("used a little beyond its statement in one row where the table does not need it;", "used a little beyond its statement in one row where the table does not need it (by its referee, what is in none of the three texts is two items, neither needed);")
d.sub("for powers of 3 it is the third text's Lemma 2.", "for powers of 3 it is section 21's third text's Lemma 2.")
# 13: Whose, role W2
d.sub("- *Role W2's Proposition 1* is role E1's Lemma 3 restricted to the part with equal class sums; its case of odd cells is the last case of the first text's Lemma P′, unchanged; the device of its Hölder constant is the first text's Lemma E5, and the number for q = 5 stands in that text's list of places where its missing 0.0147 might be found, as a lead that was not carried out, with the condition that role W2's count uses; the one-cell event of its Proposition 4 is in the first text for two pairs.",
      "- *Role W2's Proposition 1* is role E1's Lemma 3 restricted to the part with equal class sums, and its last part (which gives the second claim of Theorem 3, new for layers of six and two) is role E1's own remark on its proof (\"not tested there, not claimed\"); the other part, in a cell that is not odd, is the case a ≠ 0 of the first text's Lemma P′, which bounds it for one cell and adds over the cells; the case of odd cells of role W2's Theorem 2 is the last case of that lemma, unchanged; the device of the Hölder constant is the first text's Lemma E5, and the number for q = 5 stands in that text's list of places where its missing 0.0147 might be found, as a lead that was not carried out, with the condition that role W2's count uses; the one-cell event of its Proposition 4 and the inequality of its proof are in the first text for two pairs, by cases.")
# 14: Whose, role W1
d.line("- *Role W1's lemmas*:", "- *Role W1's lemmas*: the depth and the plan of Lemmas C and D are section 21's third text's, for powers of 3; Lemma A extends two steps of that text to every odd modulus (role W1 did not look for it in role E2's text); the step of Lemma C's proof is Lemma G (i) of section 17's third text; in Lemma B the step for at most eight elements is the argument of role E1's proof of its Lemma 3, applied to one multiset (found by the referee's second instance). *Its Theorem 5*: the bound 1/32 is my brief's lead (β(n) − c_n with the exact β(6) and β(8)); role W1's part is the list of shapes for six, \"read off the two texts' proofs\". *Its Theorem 6*: the frame (one full group for each live level, two of the rules, the remark on deeper levels), the bound on powers of 3 for the subclasses at the prime 5, the induction on the number of elements and the case of five pairs are section 17's third text's, and the congruence modulo 3 of a further rule is section 17's first text's (its Lemma R); role W1's are the outside of a full group as one bad multiset (neither it nor its referee searched the other texts for this), the congruence used with a nonzero sum, one rule for every prime, the bound for deeper levels, and the table to thirty elements. Its text as returned called three of the third text's items its own (the bound at the prime 5, the induction, the case of five pairs); its referee found the places.")
d.after_line("- *Role W1's lemmas*:", ["- *Role W3's Theorem 1, Proposition T and Lemma G*: the device of carrying a fixed point up the chain of inner decorations, which the induction uses for all layers, is role E1's (its Corollary B, last line); the bound for large sizes and the idea of a table over all pairs with a tail are section 21's third text's; Lemma G is the cruder form, without depth, of that text's Lemma 5."])
# 16
d.sub("- *The stripping lemma and the slicing step*, on which all three rest through role E1, are section 21's second text's, as section 27 tells.",
      "- *The stripping lemma and the slicing step*, on which role W3 rests through role E1 (role W2 on the slicing step only; role W1 on neither), are section 21's second text's, as section 27 tells.")
# 18, 19, 29: What is not done
d.sub("(role E1's text says so in its statement 7)", "(role E1's text says so in its statement 7, of the divisors prime to 3)")
d.sub("Exact values of x for ten elements and more. Theorem 6 is not tested from twenty-four elements on.",
      "Exact values of x for ten elements and more, and the cases of equality for eight (role W1: \"NOT determined\"). Theorem 6 is not tested from twenty-four elements on. Nothing of this round was searched in print: the three authors, role W2's referee and the combination's referee say so (\"nothing searched (no network)\"), and I have made no search of my own beyond the three quick ones of section 27, which were for the same quantity.")
d.done()
print('section applied')
