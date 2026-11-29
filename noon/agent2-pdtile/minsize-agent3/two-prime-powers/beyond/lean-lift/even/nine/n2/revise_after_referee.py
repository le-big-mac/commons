"""Makes the changes asked for after the referee's report (../report-referee-n2.md) in result.md.
Every replacement asserts that its old text occurs exactly once.  usage: revise_after_referee.py HH:MM"""
import io, sys
revtime = sys.argv[1]
s = io.open('result.as-returned.md', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
def repline(prefix, new):
    global s
    lines = s.split('\n'); idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, (len(idx), prefix)
    lines[idx[0]] = new; s = '\n'.join(lines)

# ---------- head ----------
rep("(brief read at 06:29 UTC, this text put together at 07:22 UTC)",
    "(brief read at 06:29 UTC; the text as returned, kept untouched as `result.as-returned.md`, was put together at 07:22 UTC; this revision, after a referee's report, at " + revtime + " UTC)")
rep("""**Part 2 (the proofs) has had one reading, by another fresh instance that I started myself: by its report no error that breaks a statement, six gaps and twelve slips of wording, repaired since except one slip ("Files and process" at the end). The repairs and all the rest of this text have been read by nobody but its author.**""",
    """**Readings so far: two. (1) Part 2 (the proofs), as it stood before the text was returned, had one reading by another fresh instance that I started myself: by its report no error that breaks a statement, six gaps and twelve slips of wording, repaired before the text was returned except one slip. (2) The whole text as returned has had one look so far by a referee who worked alone and was briefed, as the author of the brief tells me, to assume that the text is wrong (`../report-referee-n2.md`). Its verdict, in its words: "I found no error and no counterexample. Every proof was read line by line and every statement holds. Both lists and all tables were reproduced with programs of my own, and no number differs. About 47 million counts of nine-element multisets from the definition gave none above 96 and no non-critical one above 94. The required changes concern the standing of G1, the list of statements, and the credits." What it did not read or check is quoted in "Files and process" at the end. Its five required changes are made in this version (listed there, with `result.changes-after-referee.diff`); the changes made after its report have been read by nobody yet.**""")
rep("given three statements of the third text (G1, G2, G3 below: its Propositions 3 and 5 and four numbers of its Theorem 6)",
    "given three statements of the third text (G0, G2, G3 below: its Proposition 3 as stated, for at most eight elements; its Proposition 5; and eight numbers, two of its §3 and six of its Theorem 6)")
rep("and for 775 of them the third text's bounds add up to at most 94/512 (List I, a program in exact rationals)",
    "and for 775 of them three bounds (Lemma G1 of this text, which rests on G0, and the third text's G2 with G3) add up to at most 94/512 (List I, a program in exact rationals)")
rep("the critical one has the bad signings of a multiset on Z_105, of which there are 381024 (29 kinds): a program went through all of them from the definition, each has exactly 96 (List II)",
    "the critical one has the bad signings of a multiset on Z_105 that is given by three sets among nine labelled elements; there are 381024 such labelled triples of sets (29 kinds up to renaming the elements): a program went through all of them from the definition, each has exactly 96 (List II)")
rep("the statement is proved, given G1 to G3. The 775 structures are closed by BOUNDS taken from the third text, not by counting configurations",
    "the statement is proved, given G0, G2, G3. The 775 structures are closed by BOUNDS (Lemma G1, proved here from the third text's Proposition 3 for at most eight elements, and the third text's Proposition 5), not by counting configurations")

# ---------- part 1: Given ----------
rep("**Given** (three statements of the third text, `quarter/three/result.md`; its proofs, on paper, refereed there; I read them once and did not reprove them):",
    "**Given** (three statements of the third text, `quarter/three/result.md`, each as that text states it; that text is on paper and, by its own head, has been read by a referee; I read the proofs once and did not reprove them):")
repline("- **G1** (its Proposition 3, §2, in the form its proof gives).",
    """- **G0** (its Proposition 3, §2, as stated, for at most eight elements). For every multiset of r ≤ 8 elements on every odd modulus, the share of the signings bad at some power of 3 (1 included) is at most c(r) + E3(r), where c(r) = C(r, r/2)/2^r for even r and c(r) = 0 for odd r, and E3(1), …, E3(8) = 0, 0, 1/4, 0, 3/16, 1/32, 5/32, 1/32 are the numbers of that text's recursion. (Its words: "Hence the share of signings bad at some power of 3 (1 included) is at most c(m) + E3(m), for every multiset on every Z_n".) The exception of Remark 3.2 enters only through E3(6), E3(8).""")
rep("for any numbers BB(r) ≤ 1/2 such that every multiset of r elements on every odd modulus has bad share at most BB(r).",
    "for any numbers BB(r) ≤ 1/2, r = 1, …, 8, such that every multiset of r elements on every odd modulus has bad share at most BB(r).")
repline("- **G3** (its Theorem 6, §4).",
    """- **G3** (BB(1), BB(2): its §1, "Two trivial facts", and §3 before Proposition 5; BB(3), …, BB(8): its Theorem 6, §4). BB(1), …, BB(8) = 0, 1/2, 1/4, 3/8, 1/4, 3/8, 7/32, 11/32 are such numbers. Only BB(3), …, BB(6) enter the values of λ; Proposition 5 supposes BB(r) ≤ 1/2 for all r < 9, and its ω(R) = 1/2 uses BB(2), BB(3), BB(4).

*What changed here after the referee's report.* In the text as returned the first Given was "G1": the bound |X|/512 ≤ T3(s_3) by first split, called "its Proposition 3 … in the form its proof gives", and the Givens were said to be "refereed there". By the referee's report that bound is not a statement of the third text, and the verdict of that text's referee was on P(X(B)) ≤ E3(m). The bound is now **Lemma G1** of this text (2.4), with the referee's statement and proof, and G0 is what it is given. The name G1 is kept for the same statement, so that it means one thing in every file of this folder and in the referee's report. G3 named only BB(3), …, BB(6) before.""")

# ---------- part 1: the list of statements ----------
rep("""**Statements** (proofs in part 2; "Given" names what each rests on besides the lemmas before it).""",
    """**Statements** (proofs in part 2, in this order; "Given" names what each rests on besides the lemmas before it). Two names differ from the text as returned: the lemma on three and four elements, there "Lemma 7" (a number it shared with Theorem 7), is now **Lemma 9**; the bound by first split, there the Given "G1", is now **Lemma G1**. Lemma 3 (a), (b), Lemma G1 and Lemma 9 are new in this list.""")
rep("1. **Lemma 1** (slice criterion for integer weights).", "- **Lemma 1** (slice criterion for integer weights).")
rep("2. **Theorem 2** (what \"bad at d\" depends on).", "- **Theorem 2** (what \"bad at d\" depends on).")
rep("3. **Lemma 3 (c)** (which primes and levels, nine elements, odd modulus).",
    "- **Lemma 3 (a), (b).** (a) Step-down: if level v_p(d) ≥ 1 of p is not live, every signing bad at d is bad at d/p. (b) A prime p has at most ⌊(m − 1)/(p − 1)⌋ live levels, m the number of elements. Given: nothing (they are (F2) and (F3) of the third text, reproved here).\n- **Lemma 3 (c)** (which primes and levels, nine elements, odd modulus).")
rep("4. **Corollary 4** (nine elements, odd modulus).", "- **Corollary 4** (nine elements, odd modulus).")
rep("Given: nothing. (Not used for statement 8.)", "Given: nothing. (Not used for Theorem 8.)")
repline("5. **Lemma 5**",
    """- **Lemma 5** (after a level with a one-element class nothing deeper is bad; if moreover no level before it is live, nothing shallower is new). Given: nothing.
- **Lemma G1** (the bound for 3 by first split; in the text as returned the Given "G1"). For nine elements on an odd modulus, with X the set of the signings bad at some 3^i, i ≥ 1, and s_3 the class sizes at the first split of the 3-tree: |X|/512 ≤ T3(s_3), where T3 is the two-class or three-class term of the third text's definition of E3 for these sizes (written out in 2.4), and X = ∅ if the 3-tree never splits. Statement and proof are the referee's. Given: G0.""")
rep("6. **Theorem 6.** For nine elements on an odd modulus: bad share ≤ T3(s_3) + λ(st_5) + λ(st_7). Given: G1, G2, G3.",
    """- **Theorem 6.** For nine elements on an odd modulus: bad share ≤ T3(s_3) + λ(st_5) + λ(st_7). Given: G0 (through Lemma G1), G2, G3.
- **Lemma 9** (three and four elements; in the text as returned "Lemma 7"). A weight with values ±1 on four elements and 0 elsewhere that vanishes at a divisor 3^i·5^l of n has sum 0; such a weight on three elements has the same value at the three. Given: nothing.""")
rep("7. **Theorem 7** (the heavy pair:", "- **Theorem 7** (the heavy pair:")
rep("8. **Theorem 8.** Every multiset of nine elements", "- **Theorem 8.** Every multiset of nine elements")
rep("Every other multiset has at most 94. Given: G1, G2, G3 (for the 775 structures of List I; the 5 structures with the heavy pair need nothing Given).",
    "Every other multiset has at most 94. Given: G0, G2, G3 (for the 775 structures of List I; the 5 structures with the heavy pair need nothing Given).")

# ---------- part 1: the finite list ----------
rep("it is a list of BOUNDS taken from G1, G2, G3, not of counts from the definition.",
    "it is a list of BOUNDS (Lemma G1, and G2 with the numbers G3), not of counts from the definition.")
rep("among nine labelled elements: 36·126·84 = 381024 configurations, 29 kinds up to renaming the elements.",
    "among nine labelled elements: 36·126·84 = 381024 configurations (labelled triples of sets, not multisets), 29 kinds up to renaming the elements.")
rep("they are closed by the bounds G1, G2, G3, and tested (part 3) but not enumerated.",
    "they are closed by the bounds of Lemma G1 and of G2 with G3, and tested (part 3) but not enumerated.")

# ---------- part 2 ----------
rep("**Lemma 5.** *Let k be a level of p such that some block of π_(p,k) has exactly one element and no level i < k of p is live. Then for d | n: Bad_d = ∅ if v_p(d) > k, and Bad_d ⊂ Bad_(d″) if 0 < v_p(d) < k, where d = p^(v_p(d))·d″.*",
    "**Lemma 5.** *Let k be a level of p such that some block of π_(p,k) has exactly one element. Then for d | n: Bad_d = ∅ if v_p(d) > k. If moreover no level i < k of p is live, then Bad_d ⊂ Bad_(d″) if 0 < v_p(d) < k, where d = p^(v_p(d))·d″.*")
rep("For B°: each of 3, 5, 7 satisfies the hypothesis of Lemma 5 at its level i_0, j, k",
    "For B°: each of 3, 5, 7 satisfies both hypotheses of Lemma 5 at its level i_0, j, k")
rep("### 2.4 Theorem 6 (the bound by structures) and Lemma 7 (three and four elements)",
    "### 2.4 Lemma G1 (the bound for 3 by first split), Theorem 6 (the bound by structures) and Lemma 9 (three and four elements)")
rep("- st_7 likewise for the live level k of 7 (seven subclasses).",
    "- st_7 likewise for the live level k of 7 (seven subclasses; there is one full group: two would need fourteen elements).")
NEWBLOCK = """**The numbers c, g, E3, T3.** c(r) is the share of the signings of r elements with sum of signs 0: C(r, r/2)/2^r for even r, 0 for odd r. For three sizes r = (r_0, r_1, r_2), g(r) = Σ over v ≠ 0 of ∏_t P_(r_t)(v), where P_r(v) is the share of the signings of r elements with sum v; for two sizes, g(r) = 0. E3(1), …, E3(8) are the numbers of G0. T3(r), for the sizes r of a first split of nine elements, is the term of the third text's definition of E3 for r: for two sizes, c(r_0)·E3(r_1) + c(r_1)·E3(r_0) + E3(r_0)·E3(r_1) (its exception for two sizes from {3, 5} does not arise with sum 9); for three sizes, g(r) + ∏_t (c(r_t) + E3(r_t)) − ∏_t c(r_t); and T3((9)) = 0. These are the twelve values of List I.

**Lemma G1** (the bound for 3 by first split; in the text as returned this was the Given "G1"; statement and proof are the referee's, word for word from required change 1 of `../report-referee-n2.md`; Given: G0). *B has nine elements, n is odd, X = ∪_(i≥1) Bad_(3^i). If every level of 3 is trivial, X = ∅. Otherwise, with r the class sizes at the first non-trivial level i_0: |X|/512 ≤ g(r) + ∏_t (c(r_t) + E3(r_t)), with g = 0 for two classes. This is T3(r), since one class is odd and so ∏ c(r_t) = 0.*

*Proof.* By Lemma 1 (p = 3, x = 1), Bad_(3^i) is "in every class modulo 3^(i−1) the three subclass sums are equal".

- For i < i_0 this is "sum of all signs = 0": empty.
- For i = i_0 with two classes both sums must be 0, impossible; with three classes the share is g(r).
- For i > i_0 it is the intersection over the classes t of "bad at 3^(i−i_0)" for the class divided by 3^(i_0), which has r_t ≤ 8 elements. So the union over i > i_0 lies in an intersection of events on disjoint signs, each of share at most c(r_t) + E3(r_t) by the second sentence of Proposition 3 as stated. ∎

*Given then* (the referee's words): Proposition 3 of the third text as stated, for at most eight elements. The exception of Remark 3.2 enters only through E3(6), E3(8).

*My check of this proof, step by step. Every step holds as written; these notes only spell out what I checked.*

- "If every level of 3 is trivial", and "for i < i_0": all of B is one class modulo 3^(i−1) and one class modulo 3^i, so the one group has the subclass sums σ_B, 0, 0, which are equal only if σ_B = 0; nine signs have an odd sum.
- "For i = i_0": all of B is one class modulo 3^(i_0−1). Two classes: the third subclass is empty, so both sums are 0 by (1a); but r_0 + r_1 = 9, one class has an odd number of elements, and its sum is not 0. Three classes: the three sums have a common value v; the signings with v = 0 have share ∏_t c(r_t) = 0, one r_t being odd; the others have share g(r).
- "For i > i_0": a class modulo 3^(i−1) lies inside one class modulo 3^(i_0). "The class divided by 3^(i_0)" is, for the class B_t of residue u_t modulo 3^(i_0), the list of the (b − u_t)/3^(i_0), b in B_t, on Z_(3^(a−i_0)), a = v_3(n). Its groups at level i − i_0 are the groups at level i of B that lie in B_t, with the same subclasses; so by Lemma 1 "bad at 3^i" for B is "bad at 3^(i−i_0) for each of these lists". r_t ≤ 8 because there are at least two classes. The union over i > i_0 of the intersections lies in the intersection over t of "bad at some power of 3 for the list of B_t"; these are events on the signs of different B_t, so their shares multiply; and the bound c(r_t) + E3(r_t) for each is G0.
- The sum: X is the union of Bad_(3^(i_0)) and of the Bad_(3^i) with i > i_0, so |X|/512 ≤ g(r) + ∏_t (c(r_t) + E3(r_t)).
- "This is T3(r)": for three sizes T3(r) differs from the bound by ∏_t c(r_t) = 0; for two sizes ∏_t (c(r_t) + E3(r_t)) is the two-class term plus c(r_0)·c(r_1) = 0. Also by program, for the 11 first splits into two or three classes (`lemma_g1_check.py`, `lemma-g1-check.out`).
- "Enters only through E3(6), E3(8)": among sizes up to eight, two classes with both sizes from {3, 5} are (3, 3) and (5, 3) only (the same program).

"""
rep("**Theorem 6.** |Bad(B)|/512 ≤ T3(s_3) + λ(st_5) + λ(st_7), *where T3 and λ are the numbers of G1 and G2 (part 1), λ(none) = 0.*",
    NEWBLOCK + "**Theorem 6.** |Bad(B)|/512 ≤ T3(s_3) + λ(st_5) + λ(st_7), *where T3 is the number of Lemma G1 and λ the number of G2 (part 1), λ(none) = 0.*")
rep("*Proof.* (★), G1 for X, G2 for L_5 and L_7", "*Proof.* (★), Lemma G1 for X, G2 for L_5 and L_7")
rep("and only BB(3), …, BB(6) occur (r_t + 1 ≤ 6). ∎",
    "and only BB(3), …, BB(6) enter its value (r_t + 1 ≤ 6); what Proposition 5 supposes, BB(r) ≤ 1/2 for all r < 9, is in G3. ∎")
rep("**Lemma 7 (three and four elements).**", "**Lemma 9 (three and four elements; in the text as returned: Lemma 7).**")
rep("By Lemma 7 (i), Σ η = 0", "By Lemma 9 (i), Σ η = 0")
rep("so by Lemma 7 (ii) ε = −w on T", "so by Lemma 9 (ii) ε = −w on T")

# ---------- part 3 ----------
rep("Every count below is by a program of this folder, from the definition: all 512 signings, EVERY divisor d of the modulus,",
    "Every count below, except in List I (a table of bounds in exact rationals, which counts no signings), is by a program of this folder, from the definition: all 512 signings, EVERY divisor d of the modulus,")
rep("| Theorem 6 (G1 and G2 per structure) |", "| Theorem 6 (Lemma G1 and G2 per structure) |")
rep("| Lemma 7 | `test_small7.py`", "| Lemma 9 | `test_small7.py`")
rep("their outputs were not kept and are not counted above.",
    """their outputs were not kept and are not counted above.

Added after the referee's report, for Lemma G1 only: `lemma_g1_check.py` (`lemma-g1-check.out`; exact rationals, no signings counted): for each of the 11 first splits of nine elements into two or three classes the bound of Lemma G1 equals the term T3 that `lib.py` computes and List I uses; and among sizes up to eight the exception of Remark 3.2 of the third text can apply to the splits (3, 3) of six and (5, 3) of eight only. No other program was run again for this revision.""")

# ---------- part 4 ----------
rep("    - *Used as Given, not reproved:* G1 (Proposition 3 in the form of its proof), G2 (Proposition 5 and the definition of λ), G3 (BB(3), …, BB(6) of its Theorem 6). They carry Theorem 6 here and, through it, Theorem 8 for the 775 structures without the heavy pair. Tested here on their own (part 3, (T3)).",
    "    - *Used as Given, not reproved:* G0 (Proposition 3 as stated, for at most eight elements), G2 (Proposition 5 and the definition of λ), G3 (BB(1), …, BB(8): the first two of its §1 and §3, the other six of its Theorem 6). They carry Lemma G1 and Theorem 6 here and, through these, Theorem 8 for the 775 structures without the heavy pair. Lemma G1 and G2 are tested here by structure (part 3, (T3)); G0 itself, a statement on at most eight elements, is not tested here.")
rep("(its §3 and §4) as Lemma 7.",
    """(its §3 and §4) as Lemma 9. Used without being named in the text as returned, and credited in part 5 now: "The root of the shapes" (the last step of Theorem 7 (e)), and the "Tool" with case (a) of its proof of β(8) (the method of Theorem 7 (b)).""")
rep("I read its §1 (Lemma 1 on cells, Lemma 2 on descent, lines 75 to 114) and the first lines of its §4. Nothing of it is used.",
    "I read its §1 (Lemma 1 on cells, Lemma 2 on descent, lines 75 to 114) and the first lines of its §4, and after the referee's report its lines 262 to 272 (in its §4, on powers of one prime). Nothing of it is used; what of Lemma 5 is in its line 268 is said in part 5.")
rep("""- **First text** (`quarter/one/result.md`): not read; I looked at the lines a search for "nine", "35/256", "11/256", "3/256", "slice criterion", "Lemma M", "cells" returned. Not used.""",
    """- **First text** (`quarter/one/result.md`): not read as a whole; I looked at the lines a search for "nine", "35/256", "11/256", "3/256", "slice criterion", "Lemma M", "cells" returned, and after the referee's report I read its lines 284 to 300 (its proof of β(6) = 11/32). Not used when the proofs were written; what of Theorem 7 (e) is already in those lines is said in part 5.""")

# ---------- part 5 ----------
repline("- **The third text's:** sorting bad signings by the largest prime",
    """- **The third text's:** sorting bad signings by the largest prime (its Lemma P); Proposition 3 as stated (G0), Proposition 5 (G2) and the numbers G3; Lemma G (ii); Remark 6.1; the facts on three and four elements; watching the SUM OF ALL SIGNS of a bad signing (its Remarks 3.2, 3.3: "the signs add up to +3 or −3"), and that the three events of the seven-element example are "pairwise disjoint events". My sums ±3, ±5, ±7 are that device used across the three primes. And three things that the text as returned did not credit (the referee's required change 3; what I read for them is said at the end of this part):
    - *The method of Theorem 7 (b)* is that of the third text's proof of β(8) (its lines 357 to 366, the "Tool" and case (a)): a weight η that is ε on the heavy subclass and −v at one single element; "in every group at level j of A the three subclasses have equal η-sums"; "sizes of one parity"; and "B mod 3^j is A mod 3^j with three more elements in the class of b_0". New in Theorem 7 (b), in the referee's words, "is the case list for six elements and the conclusions (5,2,2), (6,3)".
    - *The last step of Theorem 7 (e)* is "The root of the shapes" of the third text (its line 339): x^(b_1) + x^(b_2) + x^(b_0) = 0 makes x^(b_1 − b_0) and x^(b_2 − b_0) the two primitive cube roots of 1 and puts the three elements into the three subclasses of one group, at the level given by the order of x. The third text uses it in the same way for the one pair of a full group of 7 in its proof of β(8) ("L_7": "by 'the root' B mod 3^j is one group (6, 1, 1)"). The same step is in the first text's proof of β(6) (its lines 290 to 297: "two complex numbers of modulus 1 with sum 1 are e^(±iπ/3)", then "x^(c−b), x^(c′−b) are the two primitive cube roots of unity" and "one class modulo 3^(i−1) that splits at level i into classes of sizes (4, 1, 1)"), which I had not read when I wrote (e). What (e) adds is the second pair, which gives the sizes (5, 2, 2).
    - *Lemma 5.* Its first half is in the second text (its line 268, for powers of one prime: "If a class at depth i is a single element, no signing is bad at p^(i′) for any i′ > i") and in the third text's shape (S-a) ("Above level j: the single element is alone in its group") and Remark 6.1; its second half is (F2) repeated. What is left for this text is that it is said for composite d and used prime by prime.
- **The referee's:** the statement and the proof of Lemma G1 from Proposition 3 as stated (required change 1 of its report), taken word for word. That the bound holds by first split is what the proof of Proposition 3 in the third text gives and what its test `t3` asserts (its §8); I had used it as a Given.""")
repline("- **Mine, as far as a search goes**",
    """- **Mine, as far as a search goes** (I searched the three texts for "depends only", "partition", "isomorph", "relabel", "same tree", "tree shape"; found: the "tree of sizes" sentence of the second text, for powers of one prime; a search by words is not a reading. The referee, in its words: "I did not find Theorem 2, Corollary 4, the per-structure table or Theorem 8 in the three texts", after it "looked by search and read the passages named; a search is not a reading"): Theorem 2 for composite d and for weights; Corollary 4; Theorem 6 as an inequality by structure, with its table (List I); of Theorem 7: the statement with its counts for the five structures of 7, the case list for six elements in (b) with the conclusions (5, 2, 2) and (6, 3), the second pair in (e), and the reduction to Z_105 in (c), the methods of (b) and (e) being credited above; Theorem 8 with its "if and only if"; the lists and the programs of this folder. Not mine, against what the text as returned said: Lemma 5, and the methods of Theorem 7 (b) and (e). I did not see the other instance's work and cannot say what of this it has too.

*What I read for these credits, after the referee's report:* the third text's lines 335 to 345 ("The root of the shapes" with the lines around it) and 352 to 368 (its proof of β(8) from its first line through "L_7", the "Tool", case (a) and the first two lines of case (b)), for the second time (I had read that text whole before writing); the first text's lines 284 to 300 (its proof of β(6) = 11/32), for the first time; the second text's lines 262 to 272 (in its §4), for the first time. Also of the third text, for the second time: its lines 324 to 333 (the three shapes) and 418 to 426 (Remark 6.1); and for G3 its lines 117 to 120, 249 to 252, 296 and 305.""")

# ---------- part 6 ----------
repline("1. **G1 and G2 as I use them**",
    """1. **Lemma G1, and G0 and G2 as I use them** (Theorem 6, hence Theorem 8 outside the heavy pair). In the text as returned the bound by first split was a Given ("G1"), called Proposition 3 of the third text "in the form its proof gives"; it is now Lemma G1, proved in 2.4 from Proposition 3 as stated, for at most eight elements (G0). That proof is the referee's; I checked it step by step (the notes under it); nobody has yet read the proof as it stands here, or my check. Proposition 5 (G2) is used for the first live level of 5 and the live level of 7 with the table values BB(3..6). I read the proofs of Propositions 3 and 5 in the third text once. If G0 or G2 fails for some structure of nine elements, Theorem 8 fails there. My test (T3) asserted Lemma G1 and G2 by structure on every multiset of `test_main.py` and found no failure; the sum of the three bounds was met exactly for the structure (7,1,1); (3,3,1,1,1), R = 0; (3,1,1,1,1,1,1), R = 0 (94 met, bound 94).""")
rep("so there is no room to lose in G1, G2 for", "so there is no room to lose in Lemma G1, G2 for")
rep("can also be had without G1, G2 (Theorem 7 (a); Lemma 7 (i) for each of the two classes of three",
    "can also be had without Lemma G1, G2 (Theorem 7 (a); Lemma 9 (i) for each of the two classes of three")

# ---------- part 7 and the end ----------
rep("and I had no proved way to shorten it except the bounds G1, G2 of the third text.",
    "and I had no proved way to shorten it except the bounds of Lemma G1 and G2, which rest on Propositions 3 and 5 of the third text.")
rep("`files.sha256` (checksums of the programs and outputs).",
    "`files.sha256` (checksums of the programs and outputs as they were when the text was returned). Since the referee's report: `result.as-returned.md` with `result.as-returned.sha256` (the text as returned; made by the author of the brief, untouched by me); `revise_after_referee.py` (the program that made this revision from the text as returned); `result.changes-after-referee.diff` (every change of this revision); `lemma_g1_check.py`, `lemma-g1-check.out`; `ctx.py` (a search helper); `check_quotes.py` (checks that the words this revision quotes from the report and from the three texts stand there). `parts/` holds the pieces of the text as returned, not of this revision.")
rep("the first sentence of the proof of Lemma 7; Bad_1 = ∅ at (★).",
    "the first sentence of the proof of the lemma on three and four elements (then Lemma 7, now Lemma 9); Bad_1 = ∅ at (★).")
rep("It did not see the head or parts 3 to 7.",
    "It did not see the head or parts 3 to 7. (In its words quoted here \"G1\" is the bound by first split, which was then a Given and is now Lemma G1.)")
rep("The repairs were made after the reading and have been read by nobody.",
    "The repairs were made after the reading; since then the referee has read the text with them and says: \"The six gaps of the first reader are repaired correctly in the text as it stands.\"")
rep("Nothing of mine is left running (checked by the process list after the last run).",
    """Nothing of mine is left running (checked by the process list after the last run).

**The referee's look, and this revision.** The text as returned was read by a referee who worked alone (`../report-referee-n2.md`; its programs in `../referee-n2/`; I listed that folder and opened none of its files). Its verdict is quoted at the head. In its table of verdicts every statement "Holds as written", except Theorem 6 ("Holds, with a change in what it is Given (changes 1 and 2)"), Theorem 8 ("Holds, with the same change in its Given") and the lemma on three and four elements ("Holds as written; it is missing from the list of statements (change 4)"); of the lists: "Reproduced; it is the list of the theorem, with the terms of G1, G2, G3" (List I) and "Reproduced, all 381024 and all 489888 configurations" (Lists II A, II B). What it did not read or check, in its words: "I read §0 to §4 and Remark 6.1, and did not referee Propositions 3, 5 and Theorem 6 again. §5 I only glanced at. I did not read §7 and §9 to §11, nor §8 beyond its first lines." (the third text); "Only the passages named in change 3, lines 60–125 and 316–330 of the second, and search hits." (the first and second texts); "I read `lib.py`, `bounds9.py` and the first 60 lines of `critical.py`, and only the assertions of `test_main.py`. No other program was read and none was rerun. `parts/` and the diff were not read." (my programs); "The clock times in the text. Ten to twelve elements beyond the map's numbers. Deep trees are covered by generation only, apart from the depth-two families." (not checked).

Its five required changes, as made here (all by `revise_after_referee.py`; `result.changes-after-referee.diff`):

1. *G1.* The bound by first split is no longer a Given: it is Lemma G1 in 2.4, with the referee's statement and proof word for word, the numbers c, g, E3, T3 written out before it, and my step-by-step check after it (every step holds as written). What is Given is G0, "Proposition 3 of the third text as stated, for at most eight elements". Changed with it: the head and "In short", the paragraph after "In short", the Given list of part 1 with a note on the change, the list of statements (Lemma G1; the Given of Theorem 6 and of Theorem 8), List I and "What was NOT gone through" in part 1, the heading of 2.4, the statement and proof of Theorem 6, one row of part 3, part 4, part 5, items 1 and 7 of part 6, item 1 of part 7.
2. *G3* is BB(1), …, BB(8), looked up in the third text (BB(1), BB(2) in its §3 and §4; BB(3), …, BB(8) in the list of its Theorem 6), with the sentence that only BB(3), …, BB(6) enter the values of λ; G2 says "r = 1, …, 8"; the proof of Theorem 6 says where the supposition of Proposition 5 comes from.
3. *Credits.* Part 5 now credits the method of Theorem 7 (b), the last step of Theorem 7 (e) and Lemma 5 to the texts that have them, and Lemma G1's proof to the referee; "Mine" is shortened accordingly; what I read for it is said there. Part 4 says what I have read of the first and second texts since.
4. *The list of statements* has Lemma 3 (a), (b), Lemma G1 and the lemma on three and four elements, the last two with their new names. Of the two statements with the number 7 I renamed the lemma: "Lemma 7" is now "Lemma 9" (the name \"Theorem 7\" occurs 28 times in the text as returned, \"Lemma 7\" 8 times). Places changed: the list of statements; the heading of 2.4; the lemma's own heading; the proofs of Theorem 7 (c) and (e); the row of `test_small7.py` in part 3; part 4; item 7 of part 6; the account of the first reader's repairs above.
5. *The five wordings:* "In short" names G0 instead of "its Propositions 3 and 5"; 381024 is the number of labelled triples of sets ("In short" and List II A); 2.4 says "fourteen" for 7; part 3 excepts List I from "from the definition"; Lemma 5 has its first conclusion without "no live level before k" (statement in 2.3, its line in the list of statements, and "both hypotheses" in Theorem 7 (c)).

Nothing of the report was refused. Beyond the five changes: the list of statements is now a list by name, not by number, because two of its entries have names without numbers, and "statement 8" in the line of Corollary 4 became "Theorem 8"; and in the paragraph on the first reader above, the sentence that its repairs "have been read by nobody" is replaced, because the referee has read them since. Nothing else was changed. No number that the text as returned gave has changed. The header of `test_small7.py` still says \"Lemma 7\" for what is now Lemma 9; the program is not changed. These changes have been read by nobody yet.""")

io.open('result.md', 'w', encoding='utf-8').write(s)
print('written; G1:', s.count('G1'), '; Lemma 7:', s.count('Lemma 7'), '; Lemma 9:', s.count('Lemma 9'), '; G0:', s.count('G0'), '; "refereed there":', s.count('refereed there'), '; "Propositions 3 and 5":', s.count('Propositions 3 and 5'))
