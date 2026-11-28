"""The changes of result.md after the referee's report (exact replacements, each found once; section 11 appended).
usage: edit_after_referee.py HH:MM"""
import sys
p = 'result.md'; s = open(p).read(); T = sys.argv[1]
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)

# --- the brief's tables: a second row (found by the referee)
rep("""element 0 are left out. With 0 allowed one entry is exceeded: {0, 0, 1, 2, 4, 5, 7, 8} on Z_9 has 8 elements, is of
type OO, and d = 9 adds 1/32 > 3/128 to K_same (`extras.out`; the two zeros shift every value and change no count,
so this is {1, 2, 4, 5, 7, 8} with 6 elements). No result of the brief or of mine depends on it.""",
"""element 0 are left out. With 0 allowed entries are exceeded: {0, 0, 1, 2, 4, 5, 7, 8} on Z_9 has 8 elements, is of
type OO, and d = 9 adds 1/32 > 3/128 to K_same (`extras.out`; the two zeros shift every value and change no count,
so this is {1, 2, 4, 5, 7, 8} with 6 elements); and, found by the referee, {0, 0, 0, 1, 3, 4, 6, 7} on Z_9 has 8
elements, is of type mixed, and d = 9 adds 1/16, where the row of `ktype-more.out` has 0 (`after_referee.out`; I had
this decoration without its zeros, 5 elements, in `extras.out`, and did not see that three zeros make it a row of the
table). No result of the brief or of mine depends on it.""")

# --- status
rep("""**Status.** Not formalised; read by nobody; no referee. The work began at 08:32 UTC and the text was closed at
09:36 UTC (both by the clock of the machine); §6b, Lemmas E5, E9, P′, §7b and §7c were found after 09:05 and are the least reread. The
proofs are by hand.""",
"""**Status.** Not formalised; read by no person. One fresh instance of the same model as the author, briefed as a
referee by the author of the brief, has read the text as it was returned (`../report-referee-one.md`; the returned
text is kept as `../one-result.as-returned.md`). By its report: "I found no gap, no wrong number and no decoration
that breaks a bound. Every proof in §1 to §7c was read line by line and each computation inside a proof redone by
hand"; of the sums, "every number of §6a, §6b, §7b, §7c is confirmed as an upper bound; each is 5.6 to 5.9·10⁻⁵ above
my value, which is the text's tail allowance" (a program of another method, which does not use the first text's
tail); the constants and the exact values quoted were recomputed; and the lemmas, the weights of every shape and
the shapes were tested on 2,111,047 decorations of its own, with no failure. It required two changes, none to a
result, and offered two; what was done is in §11. Not checked by it, in its words: the first text and the text on
the limits "read whole …, neither refereed", of the second text "lines 75 to 194"; the first text's tail "not
rechecked; my sums do not need it"; "his test programs and their random-run outputs not read; none of his programs
run"; "Lemma P′ for p ≥ 13 and for k ≥ 4 (no positive case); Lemma R on Z_35 and beyond is not exhaustive from the
definitions"; print: "nothing searched, no network; I cannot say whether Lemma R is known". The changes of §11 were
made after its report and no referee has read them. The work began at 08:32 UTC and the text was closed at
09:36 UTC (both by the clock of the machine); §6b, Lemmas E5, E9, P′, §7b and §7c were found after 09:05 and were the
least reread by me. The proofs are by hand.""")

# --- optional 3
rep("""> 35: 1/256, 105: 1/512 (the first text counts 1/8, 1/32, 1/32, 1/32); the first three are attained.""",
    """> 35: 1/256, 105: 1/512 (the first text counts 1/8, 1/32, 1/32, 1/32); all four are attained (the fourth, as the
> referee saw, by the twelve elements on Z_105 with one element in each nonzero class modulo 3, 5 and 7).""")

# --- required 2
rep("""> division by 3^(i₁−1) both n_1, n_2 are even and at least 2); 1.233630 if moreover 3 has no second live level; and
> 1.252332 if moreover n_1 ≤ 4 and n_2 ≤ 4 after the division (pairs or fours at the first level of 3; §7b, §7c).""",
    """> division by 3^(i₁−1) both n_1, n_2 are even and at least 2). In this shape: 1.233630 if 3 has no second live level;
> 1.252332 if n_1, n_2 ≤ 4 after the division (pairs or fours at the first level of 3; §7b, §7c). Either condition
> alone is enough.""")

# --- the decorations named in the brief
rep("""(The
decorations of shape (1b) named in the brief and in the first text's §8, the fours on Z_3, the overlay on Z_15 and
the records on Z_135 and Z_2835, have n_1, n_2 ≤ 4 (`brief_decs.out`), so the theorem covers them.)""",
"""(The
decorations of shape (1b) named in the brief and in the first text's §8 have n_1, n_2 ≤ 4, so the theorem covers
them: the fours on Z_3, the overlay on Z_15 and the records on Z_135 and Z_2835 by `brief_decs.out`, the chains with
pairs at 1 and 2 by their descriptions.)""")

# --- required 1: credits
rep("""*Lead 2's* slicing statement ("believed; check it") is used
  as given, for one prime of a squarefree order, and checked: (1.3). Leads 3, 4, 5 are not used.""",
    """*Lead 2's* slicing statement ("believed; check it") is the
  form for a whole decoration, with v, of the second text's statement (1) (next item but one); here it is used inside
  a cell, for one prime of a squarefree order: (1.2), (1.3). Leads 3, 4, 5 are not used.""")
rep("""- *From the second text of the night before* (`../quarter/two/result.md`, refereed): its Lemma 5 (a fully live d has""",
    """- *From the second text of the night before* (`../quarter/two/result.md`, refereed): its Lemma 1 (cells) and its
  statement (1) for a cell seen through a prime (the first text's (T1), (T2)): §1's (1.1) to (1.3) are these, with v
  added at the zero cell; the argument of its Lemma 2 (descent): Lemma N here is that argument with "every common
  value 0" in place of "no cell p-full"; its Lemma 5 (a fully live d has""")
rep("""- *Mine:* Lemmas N, R, C, E5, E9, P′, the shapes, the sums, Theorems 1 and 2, programs and tests. Not searched in print.""",
    """- *Mine:* Lemmas R, C, E5, E9, P′, S and §7b, the shapes, the sums, Theorems 1 and 2, programs and tests; of Lemma N
  only its form for decorations (the hypothesis on the common values, v at the zero cell). Not searched in print.""")
rep("""(For g = p: θ = 1 and σ_x(a) = a_x; for a prime power d this is the first text's "flat cell with common value".)""",
    """(For g = p: θ = 1 and σ_x(a) = a_x; for a prime power d this is the first text's "flat cell with common value".)

(1.1) and (1.2) are the second text's Lemma 1 (cells), with v added at the zero cell, and (1.3) is its statement (1)
for a cell seen through a prime; the first text quotes them as (T1), (T2). Of this text are only the notation
(places, K_g, κ^c) and the name "p-common value".""")
rep("""= −v·[x = 0], and the sum is τ(−v) = −v. So Q_ε(ζ^p) = −v, and the same at every primitive (d/p)-th root because −v
is rational. ∎""",
    """= −v·[x = 0], and the sum is τ(−v) = −v. So Q_ε(ζ^p) = −v, and the same at every primitive (d/p)-th root because −v
is rational. ∎

This is the argument of the second text's Lemma 2 (descent). There the hypothesis is that no cell of d is p-full, so
that every σ_t of every cell is 0; here it is that every common value is 0, with v at the zero cell. Its proof goes
through the cells of d/p, this one through ζ^p.""")

# --- wording that was not exact
rep("""first text; composites 0.129778, there 0.357668);""",
    """first text; composites 0.129778, there 0.357668 by my program for N ≤ 61 and below 0.357723 with its tail);""")
rep("""32,269 pairs of a decoration of type EE and a prime p ≥ 5 with 3p | L, positive share in 427, largest 1/128 (at
  decorations of multiples of 3, where v_15 = v_5), and 1/512 with v_15 ≠ v_5 as well. For p = 7 the random builders
  found no positive case; the one built by hand has 1/8192 against 5/4096 (`extras.out`).""",
    """32,269 pairs of a decoration of type EE and a prime p ≥ 5 with 3p | L, positive share in 427. The largest value was
  recorded only for the 2,794 decorations of `test_P.py`: 1/128 for p = 5 (at decorations of multiples of 3, where
  v_15 = v_5; `test_P.out`, `after_referee.out`), and 1/512 with v_15 ≠ v_5 as well. For p = 7 the builders of
  `test_P.py` found no positive case (those of `test_Pm.py`, next item, did); the one built by hand has 1/8192 against
  5/4096 (`extras.out`).""")
rep("""(3) The margins: shape (1c) has 0.0044 to spare, the others more; the sums""",
    """(3) The margins: shape (1c) has 0.0044 to spare and shape (1b) with n_1 = n_2 = 2 has 0.00098 (see (0)), the other
proved cases more; the sums""")
rep("""elements on moduli up to 1155); the largest K_same met there, 149/128, is below the brief's record.""",
    """elements on moduli up to 1155); the largest K_same recorded there, 149/128, is below the brief's record (recorded by
`test_lemma.py`, `test_planted.py`, `test_shapes.py`, and for the decorations of `test_P.py` in `after_referee.out`;
`test_Pm.py`, `caseA.py` and `test_S.py` did not record K_same).""")

# --- files
rep("""`edit_result.py`, `edit_result2.py`, `edit_result3.py` (one-off scripts that made the last edits of this file).""",
    """`edit_result.py`, `edit_result2.py`, `edit_result3.py` (one-off scripts that made the last edits of this file);
after the referee's report: `after_referee.py` (`after_referee.out`), `edit_after_referee.py` (the changes of §11).""")
rep("""night before only lines 88 to 117 and 170 to 189 (its (1), Lemma 2, the definition of the rank, Lemma 5 with its proof).""",
    """night before only lines 88 to 117 and 170 to 189 (its (1), Lemma 2, the definition of the rank, Lemma 5 with its proof);
after the referee's report also its lines 75 to 90 (its Lemma 1), the report, and the draft `../combination.draft.md`.""")

s = s.rstrip('\n') + """

## 11. Changes after the referee's report

The report is `../report-referee-one.md` (a fresh referee, briefed by the author of the brief; it read this file as
it stood before this section, kept as `../one-result.as-returned.md`). Its verdict: "no gap, no wrong number and no
decoration that breaks a bound". It requires two changes, none to a result, and offers two. I checked each against
the texts and my outputs before making it. No theorem, lemma, weight or constant is changed. Made on 28 November
at """ + T + """ UTC, by `edit_after_referee.py`; no referee has read the text since.

**Required change 1 (credits): made.** I read the second text's lines 75 to 107 again: its Lemma 1 is (1.1) with
(1.2) without v, its statement (1) is (1.3), and the proof of its Lemma 2 is the argument of Lemma N. Places:
- *Whose is what, the item on the brief.* Old: "*Lead 2's* slicing statement ("believed; check it") is used as given,
  for one prime of a squarefree order, and checked: (1.3)." New: "… is the form for a whole decoration, with v, of
  the second text's statement (1) (next item but one); here it is used inside a cell, for one prime of a squarefree
  order: (1.2), (1.3)."
- *Whose is what, the item on the second text.* Added before "its Lemma 5": "its Lemma 1 (cells) and its statement (1)
  for a cell seen through a prime (the first text's (T1), (T2)): §1's (1.1) to (1.3) are these, with v added at the
  zero cell; the argument of its Lemma 2 (descent): Lemma N here is that argument with "every common value 0" in
  place of "no cell p-full";".
- *Whose is what, "Mine".* Old: "Lemmas N, R, C, E5, E9, P′, the shapes, …". New: "Lemmas R, C, E5, E9, P′, S and §7b,
  the shapes, …; of Lemma N only its form for decorations (the hypothesis on the common values, v at the zero
  cell)." (Lemma S and §7b were missing from the list as returned: they were written after it.)
- *§1, after (1.3)*, and *§2, after the proof of Lemma N*: one paragraph each that says the same.
For the record: I wrote Lemma N before I opened the second text (I read its lines 88 to 117 later that hour, for
Lemma 5), from the first text's (T2) and (T4); that does not change whose argument it is.

**Required change 2 (Theorem 2, shape (1b)): made**, in the referee's sense. Old: "…; 1.233630 if moreover 3 has no
second live level; and 1.252332 if moreover n_1 ≤ 4 and n_2 ≤ 4 after the division (…)". New: "… In this shape:
1.233630 if 3 has no second live level; 1.252332 if n_1, n_2 ≤ 4 after the division (…). Either condition alone is
enough." (0.233630 is the sum over the ranks of 3 at most 1; 0.252332 is the largest of the three sums of §7b, §7c.)

**Optional change 3 ("the first three are attained"): made.** New: "all four are attained (the fourth, as the referee
saw, by the twelve elements on Z_105 …)". Checked: P(v_105 new at 105) = 1/512 with one cell (`after_referee.out`);
the value has the other parity, and Lemma C has no parity.

**Optional change 4 (an exact tail): not made.** By the referee's report each sum of this text could be lower by 5.6
to 5.9·10^(−5) (its `../referee-one/sums_ref_42.out`, a program that needs no tail from the first text). My numbers
are upper bounds as they stand and no statement would change; an exact tail would need a bound of my own for the
patterns beyond the list, which I have not written; and the numbers are quoted as they are in the report.

**Changed besides, because it was not exact** (none touches a result):
- *Head, the error in the brief.* "With 0 allowed one entry is exceeded" is now "entries are exceeded", with the
  second row that the referee found (mixed, Z_9, 8 elements: {0,0,0,1,3,4,6,7} has 1/16 at d = 9 where the table has
  0; recomputed, `after_referee.out`).
- *Head, Status.* "read by nobody; no referee" is replaced by what the referee did and did not do, in its words.
- *Head, "Not proved".* The sentence on the decorations named in the brief listed four of them as if they were all;
  the chains with pairs at 1 and 2 are now named too (they are not in `brief_decs.out`).
- *§6a.* "composites 0.129778, there 0.357668": the second number is my program's sum of the first text's weights
  for N ≤ 61, not a number that text states; now "there 0.357668 by my program for N ≤ 61 and below 0.357723 with
  its tail".
- *§8, the item on Lemma P′ for k = 1.* "largest 1/128" was recorded only by `test_P.py` (2,794 of the decorations),
  and "the random builders found no positive case" for p = 7 was true of `test_P.py` only; both now say so.
- *§9, "least sure" (3).* "shape (1c) has 0.0044 to spare, the others more" was written before §7b, whose margin is
  0.00098; now both are named.
- *§9, "Roads".* "the largest K_same met there, 149/128": three of the test programs did not record K_same; the
  sentence now says which did (for `test_P.py` it was computed again: 147/128, `after_referee.out`).
- *§10.* The new files, and what I read after the report.

**A pointer, not a claim of this text.** After this text returned, its referee, by its report, checked that with a
statement of another text of the same morning (all the divisors 3^i together add less than 1/6 to K_same) the sum
of shape (1b) falls to 0.247776, below √(π/2) − 1; that combination is not part of this text. Of this text it uses
Lemmas N, C, E°, E5, P′, the shapes and the sums, and not Lemma E9, §7b or §7c.
"""
open(p, 'w').write(s); print("ok")
