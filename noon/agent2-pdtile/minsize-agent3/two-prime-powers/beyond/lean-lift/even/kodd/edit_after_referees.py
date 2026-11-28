"""Applies the changes after the two referees' reports to result.md and writes the last two sections from the same
strings (so that the list of changes quotes the old and the new wording exactly).  Run once, on the text whose hash
is in result.as-returned.sha256."""
import hashlib, sys
p = 'result.md'
s = open(p, encoding='utf-8').read()
want = open('result.as-returned.sha256').read().split()[0]
assert hashlib.sha256(s.encode('utf-8')).hexdigest() == want, "result.md is not the text as returned"
changes = []   # (place, who, old, new)
def ch(place, who, old, new):
    global s
    assert s.count(old) == 1, (place, s.count(old))
    s = s.replace(old, new)
    changes.append((place, who, old, new))

# 1. Theorem 2, statement
ch("Head, the statement of Theorem 2",
   "referee A, item 1, and referee B, item 1 (the same change; one wording, referee B's)",
   "> changes no V_ε). Then let n_1, n_2 be the numbers of elements ≡ 1, 2 (mod 3). K_other(D) is less than\n> (N) 0.163462 if 3 does not divide the modulus;\n> (S11) **0.661843** if n_1 = n_2 = 1;",
   "> changes no V_ε). Then K_other(D) is less than\n> (N) 0.163462 if 3 does not divide the modulus;\n> otherwise some element is ≢ 0 (mod 3); let n_1, n_2 be the numbers of elements ≡ 1, 2 (mod 3); exactly one of the\n> seven cases holds, and K_other(D) is less than\n> (S11) **0.661843** if n_1 = n_2 = 1;")

# 2. section 8, the parenthesis on Lemma T's inequality
ch("§8, last paragraph, the parenthesis on Lemma T's inequality",
   "referee A, item 2",
   "(with equality for\nevery decoration of shape (S11) in §9, and for the family above up to the prime 11; from 13 on it is strict by\n3·10^(−8), `below_check.out`), so the question there",
   "(with equality for\nevery decoration of shape (S11) in my runs of §9, and for the family above up to the prime 11; from 13 on it is\nstrict by 3·10^(−8), `below_check.out`. The equality is true of my runs only. Referee A: the inequality is strict\nalready at 15 elements on Z_105: D = [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72] has\nK_other(D) = 8195/16384 < 8196/16384 (`kone.py` gives the same), and there are, in its words, \"Nine such cases among\n4,756 decorations of two shaped runs\" of its own; I recomputed the example, `after_referees.out`), so the question there")

# 3. section 8, the table's last column
ch("§8, the table, heading of the last column",
   "referee A, item 3",
   "| primes | elements | K_other | expected number of coincidences |",
   "| primes | elements | K_other | expected number of coincidences, both parities counted (the loss in K_other is half of it, 3.4·10^(−8)) |")

# 4. credits (referee A, item 5)
ch("Head, \"Whose is what\", before its last sentence",
   "referee A, item 5 (credits)",
   "programs and tests. I read the three texts once and searched them for none of these;",
   "programs and tests. Two credits inside these (referee A's wording): the count N_i ≥ N_(i−1) + p − 1 in Lemma U is, by\nthe first text's account, the count in the proof of (T5); and the level-1 case of Lemma Q is the second text's\none-prime lemma (ii), cited here only under Proposition B. I read the three texts once and searched them for none of these;")

# 5. section 4, credit (referee B, item 2): the table row, the sentence after the table, and "Whose is what"
ch("§4, the table, row \"one odd, the other 0\"",
   "referee B, item 2",
   "| one odd, the other 0 | Y_o only (s_1 ≠ s_2; g odd) | (7/6)·(1/3) = 7/18 |",
   "| one odd, the other 0 | Y_o only (s_1 ≠ s_2; g odd) | (7/6)·(1/3) = 7/18 (the third text's number, its mixed case) |")
ch("§4, the paragraph after the table",
   "referee B, item 2",
   "(P(A_o) = P(s_1 = s_2) = c_(n_1+n_2) for odd n_1, n_2, as there.) The first two rows use neither",
   "(P(A_o) = P(s_1 = s_2) = c_(n_1+n_2) for odd n_1, n_2, as there.) Credit (referee B's wording): 7/18 is also the third\ntext's number (its mixed case), not only 53/144; the rows 3/8, 7/36, 1/4, 1/8 are the author's refinements, using the\ninclusion {J ≠ ∅} ⊆ {3 | s_1} ∩ {3 | s_2} that is in that proof. The first two rows use neither")
ch("Head, \"Whose is what\", the clause on §4 (the same credit, where the head says \"mine\")",
   "referee B, item 2",
   "type of the first layer (§4; read off the third text's proof of its Theorem 1), Lemmas U, Q, T, X, Y's parity step,",
   "type of the first layer (§4; read off the third text's proof of its Theorem 1: 53/144 and 7/18 are that text's\nnumbers, the rows 3/8, 7/36, 1/4, 1/8 refinements of mine), Lemmas U, Q, T, X, Y's parity step,")

# 6. section 6, end (referee B, item 3)
ch("§6, last paragraph (the room of (M0))",
   "referee B, item 3",
   "(the bound 1.248953\nknown for all moduli would not, by 0.0022).",
   "(the bound 1.248953\nfor all moduli would not: in K_same its excess over 1.24227 is 0.0067, and 0.0022 is the excess in the bound of (M0);\nthe 1.248953 comes from the brief, not from a text in the list of \"What is used\").")

# 7. the family on Z_1155 by listing all signings (referee B, item 5; referee A's section 3)
ch("§8, the paragraph after the table (the same fact as in §9)",
   "referee B, item 5 (and referee A's report, section 3)",
   "the first is confirmed by listing all signings (it is the largest K_other met in §9), the others\nrest on Proposition P and were not computed by listing signings.",
   "the first is confirmed by listing all signings (it is the largest K_other met in my runs of §9), and the\nsecond has since been counted by listing all 2^22 signings by both referees (§9); the others\nrest on Proposition P and were not computed by listing signings.")

# 8. section 9, the largest K_other found (referee A, item 4; referee B, item 5)
ch("§9, the paragraph \"The largest K_other found\"",
   "referee A, item 4, and referee B, item 5",
   "**The largest K_other found** by listing signings: 337/512 = 0.658203, the twelve elements on Z_105 (shape (S11);\nknown). By shape: (N) 5/32, (S11) 337/512, (S1n) 1/2, (OO) 7/16, (M0) 3/8, (M2) 1/4, (E0) 13/32, (EE) 1/4 (`counts.out`, with the\ndecorations). By Proposition P (not by listing signings): 0.6608872609 (§8).",
   "**The largest K_other found.** In my runs, by listing signings: 337/512 = 0.658203, the twelve elements on Z_105\n(shape (S11); known). Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing\nall 2^22 signings, each with a program of its own: K_other = 86549/131072 = 0.660316, K_same = 283985/262144\n(referee A: `referee-A/fam1155.py`, `out_fam1155.txt`; referee B: its report, section 2, item 5, and section 4).\nThat is now the largest value counted by listing signings; the count is theirs, not mine. By Proposition P (not by\nlisting signings): 0.6608872609 (§8). By shape, with whose count each number is:\n\n| shape | bound | largest in my runs (`counts.out`) | largest in referee A's runs (its section 4) | largest in referee B's runs (its section 4) |\n|---|---|---|---|---|\n| (N) | 0.163462 | 5/32 | 5/32 | 20737/131072 = 0.158211 (Z_385, 20 elements: one in each nonzero class mod 5, 7, 11) |\n| (S11) | 0.661843 | 337/512 | 337/512 in its runs by shape; 86549/131072 on Z_1155 | 86549/131072 = 0.660316 (Z_1155, the 22-element family) |\n| (S1n) | 0.624608 | 1/2 | 1/2 | 4381/8192 = 0.534790 (Z_1155, 24 elements) |\n| (OO) | 0.656564 | 7/16 | 59/128 = 0.4609 (Z_315, [95, 283, 250, 195, 209, 55, 116, 237], 8 elements) | 1997/4096 = 0.487549 (Z_1575, 16 elements) |\n| (M0) | 0.636638 | 3/8 | 3/8 | 53643/131072 = 0.409264 (Z_3465, 23 elements) |\n| (M2) | 0.482953 | 1/4 | 1/4 | 18561/65536 = 0.283218 (Z_3465, 21 elements) |\n| (E0) | 0.538508 | 13/32 | 3/8 | 53643/131072 = 0.409264 (Z_3465, 24 elements) |\n| (EE) | 0.413508 | 1/4 | 1/4 | 617/2048 = 0.301270 (Z_945, 16 elements) |\n\nThe referees' numbers are copied from their reports, where the decorations are named. Of them I recomputed with my\nlibrary the two values in shape (OO) and, by Proposition P and not by listing, referee B's value in shape (N)\n(`after_referees.py`, `after_referees.out`); the others I have not rerun. In referee B's words: \"Nothing is near a\nbound except (S11) and (N).\"")
ch("§9, \"Not tested by enumeration\", the clause on the theorem near its constant",
   "referee B, item 5 (the same fact)",
   "the theorem itself near its constant (the largest value listed is 0.658203 and the constant is 0.661843; nearer to\nit the theorem is tested through its lemmas only).",
   "the theorem itself near its constant (the largest value listed is 0.658203 in my runs and 0.660316 in the referees',\nand the constant is 0.661843; nearer to it the theorem is tested through its lemmas only).")

# 9. section 10 (2) (referee A, item 4)
ch("§10, \"Not proved\", (2)",
   "referee A, item 4 (with referee B's larger value, its section 4)",
   "composite terms (the largest K_other met in shape (OO) is 7/16).",
   "composite terms (the largest K_other met in shape (OO) is 7/16 in my runs, 59/128 = 0.4609 in referee A's and\n1997/4096 = 0.487549 in referee B's; in referee A's words, \"Still far below 0.656564\").")

# 10. the head (Status)
ch("Head, \"Status\", after the sentences on the reader",
   "the instruction that came with the reports (the head is to say who refereed what)",
   "and the changes made after it (two citations, three numbers, two tests, this paragraph, §12) it has not read.\n",
   "and the changes made after it (two citations, three numbers, two tests, this paragraph, §12) it has not read.\n"
   "**Then two fresh instances refereed the text** as it stood after that (`result.as-returned.md`), each with a brief\n"
   "that says \"Assume it is wrong\" (`brief-referee-A.md`, `brief-referee-B.md`, by the author of the brief). Referee A\n"
   "had the binding shape and the lemmas it stands on: §1, §2, §3, §5, the shapes (N), (S11), (S1n) of §6, their numbers\n"
   "in §7, and §8. Its verdict, in its words: \"I found no gap, no wrong step and no counterexample in my part.\"\n"
   "(`report-referee-A.md`.) Referee B had the powers of 3 and the other five shapes, and an attack on the theorem from\n"
   "outside: §1, §4, §6, §7. Its verdict, in its words: \"I found no gap, no wrong number and no counterexample in my\n"
   "part. Theorem 2 holds for the seven shapes other than (S11); Theorem 1 then stands or falls with Proposition S,\n"
   "which is the other referee's.\" (`report-referee-B.md`.) Referee A required five changes and referee B four (and\n"
   "suggested a fifth); by their reports none changes a statement or a constant. They are made and listed in §14, and\n"
   "**the referees have not yet read the changes.** What each did not read or check is in section 5 of its report.\n"
   "§13 holds three remarks of theirs that are not part of what is claimed here.\n")

sec13 = '''
## 13. Three remarks of the referees (theirs; refereed by nobody; NOT part of what is claimed)

Nothing in this section is claimed by this text, and Theorem 1's constant stays 0.661843. Each remark is copied from
its referee's report; what follows "My note" is mine and has been read by nobody.

**Referee A (its section 2, "Offered, not required, and refereed by nobody"): the term H looks removable.**
> **The term H looks removable**, which would give 1/2 + A_5 + C_0 − corr_S < 0.661314 (0.6613139760). Sketch: suppose A_(p^(i_1)) > 0 and some B_(p^i) > 0.
> - If k(p^(i_1)) ≥ 2, Lemma C gives A_(p^(i_1)) ≤ f_p/2.
> - If k = 1, divide by p^(i_1−1). All n_t of D° are odd; the ≥ p − 2 top classes of D* not holding b_2 are flat at a level ≥ 2 with odd sum, so each has ≥ p elements by Lemma U, and A_(p^(i_1)) ≤ (5/16)^(p−2) < f_p/2.
> - Then O_p + ½ΣB ≤ f_p/2 + f_p/(2^(p−1) − 1) + h_p < f_p.
>
> Checked by me on paper only. The tests agree: no prime part above f_p in 771,723.

My note: the number agrees with §7 (0.661842562 − 0.000528586; `after_referees.out`, line (g)). I went through the
sketch once in my head and saw no mistake; that is not a proof written out and not a refereeing. In my runs too no
part of a prime was above f_p (§9).

**Referee A (the same place): Lemma Y's equality.**
> **Lemma Y's equality.** It is attained on every Z_3q I tried (q = 5, 7, 11, 13: q + 1 single elements, `out_yeq.txt`). By the count of (Y2) it seems unattainable for p, q ≥ 5; I did not write that out in full.

My note: my runs met equality on Z_15, Z_21, Z_33 and not on Z_35 (§9), which agrees with the remark and proves
nothing.

**Referee B (its section 2, item 4, "suggested"): squarefree moduli.**
> **§8, "Squarefree moduli" (suggested).** The text undersells its own proof. On a squarefree modulus all ranks are 1 and no h_p occurs, so Proposition S's proof gives 1/2 + ∏_(p≥5)(1 + f_p) − 1 − corr_S < 0.6608872972 (`sqfree.out`).
> - Proposition B's family has 0.6608872609, a gap of 3.6·10^(−8).
> - For the primes up to 5, up to 7 and up to 11 the proof's number equals the family's value exactly (5/8, 337/512, 86549/131072).
> - This rests on Proposition S, which I did not referee.

My note: I recomputed the number as an upper bound, 0.660887297186 (`after_referees.out`, line (f)). It is the bound
of shape (S11) on squarefree moduli; the other shapes are below it by Theorem 2 as it stands (the largest, (OO), is
0.656564). The squarefree case of Proposition S's proof is not written out in this text, and nobody has refereed it.
If it holds, the supremum of K_other over squarefree moduli lies between 0.6608872609 and 0.6608872972.
'''
sec14 = '''
## 14. Changes after the referees' reports

Two fresh instances refereed the text as it was returned (`result.as-returned.md`; `report-referee-A.md`,
`report-referee-B.md`; their programs are in `referee-A/`, `referee-B/`). Below is every change made after their
reports: the place, the old wording, the new wording, and which referee and item. No statement of a theorem or
lemma, no proof step and no number of a theorem or lemma was changed, except the wording of Theorem 2's statement,
which both referees required. **The referees have not read these changes.** The new facts that the changes carry in
the referees' wording (the strict example on Z_105, 59/128 and 1997/4096 in shape (OO), the loss by coincidences, the
numbers of §13) I recomputed with my own library: `after_referees.py`, `after_referees.out` (new files of mine, as is
`edit_after_referees.py`, which made the changes and wrote this list from the same strings).

**Required changes that I did not make:** none. I agree with all of them.
'''
for n, (place, who, old, new) in enumerate(changes, 1):
    sec14 += f"\n**{n}. {place}.** Required by {who}.\nOld:\n```\n{old}\n```\nNew:\n```\n{new}\n```\n"
sec14 += f'''
**{len(changes) + 1}. New §13** (three remarks of the referees, marked as theirs, unrefereed and not claimed): referee A's
two offered remarks (its section 2, after item 5) and referee B's item 4, each copied from the report, each with a
note of mine. Allowed, not required.

**{len(changes) + 2}. New §14** (this section).

**Where each required item went.** Referee A: item 1 → change 1; item 2 → change 2; item 3 → change 3; item 4 →
changes 10 and 12; item 5 → change 4 (its first two bullets; its last two bullets confirm and ask for nothing).
Referee B: item 1 → change 1; item 2 → changes 5, 6, 7; item 3 → change 8; item 4 (suggested) → §13; item 5 →
changes 9, 10, 11.

**Left as they were, although the referees' runs go beyond mine there** (they speak of my runs and remain true of
them; the referees' counts are in section 4 of each report): the totals of §9, with "Lemma T's inequality held with
equality in all 109,430 decorations of shape (S11)"; the rest of "Not tested by enumeration" in §9 (by referee A's
report it tested Lemma Q's Case 1 with P(J ≠ ∅) > 0 on 10,957 distinct decorations without listing signings, and
built a decoration of 22 elements in which D* has a value at rank 2 of the prime 5 while D° has a value at 5); the
sentence "No search was made …" at the end of §8 (referee B made climbs; "Nothing above the start" from the family, in
its words); the list "Least sure" of §10; §11 (the files of the referees and the copies kept by the author of the
brief are not listed there); §12.
'''
s = s.rstrip('\n') + '\n' + sec13 + sec14
open(p, 'w', encoding='utf-8').write(s)
print(len(changes), "replacements;", s.count('\n'), "lines")
