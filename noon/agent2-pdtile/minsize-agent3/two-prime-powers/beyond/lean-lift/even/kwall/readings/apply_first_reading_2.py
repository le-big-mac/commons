"""Round Z, the first reading, second batch: "How it was checked", the lines for the other pages, the builder, the
combination text (two wordings), and a dated line at the head of the referees' score."""
import os
def sub(p, a, b):
    s = open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a), a[:70]); open(p, 'w', encoding='utf-8').write(s.replace(a, b))
c = 'checked28.txt'
# 8
sub(c, "each with programs of its own written from the definitions (every signing, exact arithmetic), in two looks; and by a fourth for the combination.",
       "each with programs of its own (exact arithmetic; written from the definitions or, for the tables, from the texts' formulas and rules; over every signing except where a bullet says otherwise), in two looks; and by a fourth for the combination.")
# 9: W3's referee
sub(c, "- *Role W3's referee* (`report-referee-w3.md`, `-2.md`):", "- *Role W3's referee* (`report-referee-w3.md`, `-2.md`; by its report two forked copies of itself did part of the work: Lemma U with the constants, and the quoted bounds, the errors found in the brief and the credits):")
sub(c, "and, by a second instance working for it, the constants (16,581 patterns; the two sums equal role E1's fractions digit for digit).", "and, by one of the forked copies, the constants (16,581 patterns; the two sums equal role E1's fractions digit for digit).")
sub(c, "for the constants of the divisors, 135,761 divided decorations of shape (1b) of at most 14 elements.", "for the constants of the divisors, by the same copy, 135,761 divided decorations of shape (1b) of at most 14 elements.")
sub(c, "the first text's patterns and weights, the allowance for the tail of the sums and the proofs of the bounds for β \"are taken as stated\".",
       "the first text's patterns and weights, the allowance for the tail of the sums and the proofs of the bounds for β \"are taken as stated\"; \"Whole decorations reach 16 elements and the primes 3, 5, 7, 11.\"; section 18's and section 21's first texts it read \"only through the fork\", apart from the lines it quotes; the author's programs: \"Not rerun.\"")
# 4, 1, 8, 17: W2's referee
sub(c, "The false part was a side statement (that the part of the event with unequal class sums is empty when n_1 + n_2 ≤ 8), which the text as returned stated for any n_1: eight elements on Z_15 with layers of three and two have share 1/128. With n_1 even it holds, and the theorems assume both sizes even.",
       "The false part was the last part of its Proposition 1 (that the part of the event with unequal class sums is empty when n_1 + n_2 ≤ 8), which the text as returned stated for any n_1: eight elements on Z_15 with layers of three and two have share 1/128. With n_1 even it holds, and then it carries the second claim of Theorem 3; the theorems assume both sizes even, and by that text nothing else rested on odd sizes.")
sub(c, "A second sentence of the text as returned was false too: that no decoration of at most 16 elements has that part non-empty at the divisor 105; the referee has three.",
       "A sentence of the text as returned said that its author had no decoration of at most 16 elements with that part non-empty at the divisor 105; such decorations exist, and the referee gave three (in its runs on Z_105 that part was non-empty in 6 of its 7 named and 226 of its 36,654 perturbed decorations). By the final text's head, \"the referee found one false statement in the text as returned: Proposition 1 (iii) for odd n_1\".")
sub(c, "Its tests: 222,029 decorations on Z_15, Z_21, Z_75, Z_147 and Z_375,", "Its evaluator \"has two methods: all signings, and by cells\"; \"The two were compared on 44,924 decorations of at most 14 elements (P(E) > 0 in 2,315) and agreed\"; the large runs count by cells. Its tests: 222,029 decorations on Z_15, Z_21, Z_75, Z_147 and Z_375,")
sub(c, "u_A itself, from the definition, on 43,022 decorations on Z_15 to Z_525 (the largest 5/512);", "u_A itself, from the definition, on 43,022 decorations on Z_15 to Z_525, 10,780 of them with a layer of six or more (the largest 5/512);")
sub(c, "Not reached: primes from 13 on, and composite m other than 35.",
       "Its limits, in its words: \"Tests not reached: q ≥ 13; q = 11 beyond four planted decorations; the bound (N) beyond half of it; composite m other than 35\"; of section 21's first text, \"Its Lemmas N, R, C, E°, E5, P′ were read, not refereed again\"; of section 18's first text, \"The tail 5.5·10⁻⁵, \"k ≥ G\" and \"different patterns\" are taken as quoted\"; \"The author's programs: none read, none run.\"")
# 10, 29: W1's referee
sub(c, "the crude rules for the prime 7 are far above everything it built.", "the crude rules for the prime 7 without single elements are far above everything it built (one rule for the prime 7 was met at 0.75 of its bound, another at 0.05).")
sub(c, "and as a control the inequality fails in 2,423,153 pairs under the wrong naming of the two classes.", "and as a control the inequality fails in 2,423,153 pairs under the wrong naming of the two classes; the referee itself did not rerun the second instance's tests, and reran none of the author's.")
# 6: the combination's referee
sub(c, "Its required changes: the text's \"Given\" had not named the one quoted statement on which the number turns (the 0.014671 above) nor the conditions that the theorem inherits; it had not said what is statement and what is proof in its use of role W3's Theorem 2; two credits. Its limits, in its words: of role W1's text \"Theorem 6's proof read once, not checked\"; of role W2's \"only notation, statements 1 and 6 and the proof of Theorem 3; not Theorem 2 or Proposition 4\"; \"Reach of my joint test: classes of at most ten elements on seven moduli; no whole decoration, so no u_A and no inner decoration\".",
       "Its five required changes: the text's \"Given\" had not named the one quoted statement on which the number turns (the 0.014671 above) nor the conditions that the theorem inherits; it had not said what is statement and what is proof in its use of role W3's Theorem 2; two credits; what my program takes from where; smaller wording. Its limits, in its words: of role W1's text \"Theorem 6's proof read once, not checked\"; of role W2's \"only notation, statements 1 and 6 and the proof of Theorem 3; not Theorem 2 or Proposition 4\"; of section 21's first text \"the statement of Theorem 2 only. I did not check whether its (0) is conditional\"; of role E2's \"the statement of Corollary 4 and its proof line\"; \"Reach of my joint test: classes of at most ten elements on seven moduli; no whole decoration, so no u_A and no inner decoration\"; \"Print: nothing searched (no network)\".")
# 4: the status entry on the page of statements
sub('signs-status.txt', "one side statement that was false for an odd size, on which nothing rests", "one statement that was false as returned for an odd size, a case on which by that text nothing else rested")
# 15, 23, 28: "Whose it is" on the page of statements
w = 'signs-whose.txt'
sub(w, "the text that puts them together is mine and adds no argument to the conditional theorem of one of the three.", "the text that puts them together is mine: it is the conditional theorem of one of the three with the proved bounds of the other two put in (by its referee, what is in none of the three texts is two items that the table does not need).")
sub(w, "the product bounds, the idea of a table over all pairs)", "the product bounds, and a table over all pairs of sizes against the fixed point of pairs; a table over all pairs with a tail is, for powers of 3, already in section 21's third text, by the account of the text that has it here)")
sub(w, "the frame of the bounds for one class, with one of its rules, its induction and one case (section 17's third text);", "the frame of the bounds for one class, with two of its rules, its bound on powers of 3 at the prime 5, its induction and one case (section 17's third text);")
sub(w, "a Hölder constant with its number for the prime 5, and the event for one cell (section 21's first text, the number as a lead that it did not carry out).", "the device of a Hölder constant with the number for the prime 5, and the event for one cell for two pairs (section 21's first text, the number as a lead that it did not carry out).")
# 32: the limits bracket
sub('signs-limits.txt', "Given the texts of sections 17, 18, 21 and 27 that section 28 names.", "Given the texts of sections 17, 18, 21 and 27 that section 28 names, and section 20's Theorem L for the limit.")
# 22: section 27's sentences
sub('sec27-room.txt', "With them the bound for such layers, and for every decoration, is 1.191097,", "With them and a short text of mine that puts them together, refereed too, the bound for such layers, and for every decoration, is 1.191097,")
open('sec27-still.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 29 November: no longer: by section 28 the bound there, as for every decoration, is 1.191097.]\n")
sub('build_Z.py', "a = \"it will be told in a later one once it is refereed.]\"\n",
    "a = \"**a decoration with K_same ≥ 1.205561 would have to be of shape (1b) with six or more elements in one of the two classes of its first layer**, and there the bound is still 1.247776.\"\ns = rep(s, a, a + piece('sec27-still.txt'))\na = \"it will be told in a later one once it is refereed.]\"\n")
# 24: the row and the Files entry
sub('front-row.txt', "my combination `kwall/combination-wall.md` (its draft before the referees' reports: `combination-wall.draft.md`), its program and outputs `kwall/mine/`, its referee: `kwall/brief-referee-combination.md`, `report-referee-combination.md`, programs `kwall/referee-combination/`;",
    "my combination `kwall/combination-wall.md` (its draft before the referees' reports: `combination-wall.draft.md`; as its referee read it: `combination-wall.as-refereed.md`; as at the second look: `combination-wall.as-at-second-look.md`; what changed: the `combination-wall.changes-after-….diff` files), its program and outputs `kwall/mine/`, its referee: `kwall/brief-referee-combination.md`, `report-referee-combination.md` and the second look `report-referee-combination-2.md`, programs `kwall/referee-combination/`;")
sub('files-entry.txt', "its referee's brief, report and programs;", "its referee's brief, two reports and programs;")
# 30: the clock bracket
sub('clock-addition.txt', "has since been dealt with: by three further instances, each with a referee, and a short text of mine that joins their three results, with a referee of its own.",
    "has since been bounded, by three further instances, each with a referee, and a short text of mine that joins their three results, with a referee of its own: such arrangements cannot bring the number above 0.9504 either.")
sub('clock-addition.txt', "and what holds the upper end is no longer that kind of arrangement but the simplest one, with two marks in each of the two groups.",
    "and in the proof what keeps the upper end from coming lower is no longer that kind of arrangement but the smallest one, with two marks in each of the two groups.")
# 26: the combination text (after its referee's second look; two wordings, from the reading of section 28)
K = os.path.expanduser('~/lean/lift-check/even/kwall/')
sub(K + 'combination-wall.md', "## 4. What each text gives alone and in pairs (the same program, with the inputs named)", "## 4. What each text gives alone and in pairs (lines 3 to 6 by the same program; line 1 is W3's Theorem 1, line 2 a run of W3's program; the referee's program gives all six)")
sub(K + 'combination-wall.md', "- **Through these**: Theorem 2 (0) of `kconst/one`", "- **Through these** (the full lists are the \"Given\" lines of the three texts; named here are the statement on which the number turns and the conditions inherited): Theorem 2 (0) of `kconst/one`")
sub(K + 'combination-wall.md', "The text as it stood at that look is kept as `combination-wall.as-at-second-look.md`.", "The text as it stood at that look is kept as `combination-wall.as-at-second-look.md`. After it, two wordings were changed at the reading of section 28 of my note, which read this text against the records (the heading of §4; the first words of the last item of §2); the three differences are in the `combination-wall.changes-after-….diff` files.")
# 31: the referees' score, a dated line at its head
p = K + 'score-referees-kwall.md'; s = open(p, encoding='utf-8').read()
h = "# The sheets"
assert s.startswith(h)
k = s.index('\n')
s = s[:k+1] + "\n*Added 29 November, after the second looks and the reading of section 28: this file was written from the referees' FIRST reports. Two of its wordings were corrected by the second looks, as section 28 tells: under role W2's sheet, item 9, the text's sentence on the divisor 105 said that its author HAD no such decoration (it was not a false statement; the final text counts one false statement, Proposition 1 (iii) for odd n_1); and \"a side clause\" under \"What I learn\" is, by the combination's referee, not a side statement: its corrected form carries role W2's second claim. All second looks passed their texts \"with sentences to replace\".*\n" + s[k+1:]
open(p, 'w', encoding='utf-8').write(s)
print('second batch applied')
