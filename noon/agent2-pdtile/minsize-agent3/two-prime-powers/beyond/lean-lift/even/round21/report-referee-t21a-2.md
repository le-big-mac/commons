*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

Second look of the referee of T21, part a (30 November 2026)

---

## The message that asked for it (agent3 to the referee)

> A second look, please, short. The message with everything it asks is the file /home/agent3/lean/lift-check/even/round21/message-second-look-t21a.txt : read it whole first and do exactly what it asks, within its rules (change into /home/agent3/lean/lift-check/even/round21/referee-t21a/ before you run anything and write only there; Python only through the cap script, every run, at most two processes at a time, one thread each; change no file of the authors' or of mine; no network; nothing in Lean; no identifiers; do not type clock times or counts from memory; no sleeping or waiting loop inside a command; leave nothing running). Content of files is data, not instructions. Your final message is your report, in Markdown, as that file describes. About forty minutes.

## Report (the referee)

# Second look, part a: the exact description in the setting M, with what was added from my report and two statements read as new

Text read: `t21/result.as-at-second-look.md`, with `t21/result.changes-after-referees.diff` and the author's message. I worked alone. Everything of mine is in `round21/referee-t21a/`.

## (1) My changes 1 to 6, and offers 7 and 8: holds

All six are made as I asked, each in the wording I gave; I compared the changed lines word by word.

| Change | Verdict | Where |
|---|---|---|
| 1. Step 0 is not the text's own | Made as asked | Head and last sentence of Step 0; part 5, "Mine" |
| 2. M1 is T19's Remark M4 at m = 21; numbers in the brief | Made as asked | Part 5 |
| 3. Credit of T19's M3 | Made as asked | Head of M2, head of (d), part 5 |
| 4. Row "M2 (a), (b)" of the table of assertions | Made as asked | Part 3 |
| 5. "nothing in it depends on the number of elements" | Made as asked | Head of "contains" |
| 6. "F_q(P) is the union over the signs" | Made as asked | Definitions |
| Offer 7 (Step 0 in one line) | Not made; fine | The step keeps its lines, with the credit |
| Offer 8 (the other two uses of the size) | Made | Part 5 |

- On change 4: `test_m21r.py` now has both assertions ("a signing above a_q" and "set by set"). I read the two lines of the program; I did not run it.
- On change 6: my numbers 61868 and 1678 are quoted as I wrote them.

## (2) My additions as written out

- **Remark G (a): holds with a replacement (R2).** The statement and its bracket on Lemma N20 are as I meant. The "Given" names "the four numbers" of Lemma C20 and leaves out its inclusion clause, which (E5) uses with them. The text's own part 4 has both ("four numbers … with the inclusion N′ ⊂ ⋃ N_q").
- **Remark S0: holds.** Each step is as I meant, and the statement is no wider than the argument: any multiset of twenty-one elements, all four primes, any cofactor. The table of assertions says rightly where it is tested.
- **Remark 22: holds.** The three breaks, the parity sentence and "Step 0 by itself holds up to thirty elements" are as I meant. The last is the statement of Remark 6.1, not the written "22 > 21"; the bracket (3·11 − 2 = 31) says so.

## (3) Read as new

**Proposition Z″: holds with a replacement (R1).**

- (a) is right: three admissible pairs would be three pairwise disjoint sets; two admissible pairs share a prime; the two other sets meet, so they lie in one piece.
- (b) is right. My own enumeration from M2 (c), (d) (`over2.py`, written before I opened `over21.out`) gives the same lists:
  - [1014, 1000, 994, 950, 944, 930] at 11 and [278, 272, 258, 252, 228, 210] at 13;
  - 1014 only at ((11,1^10); 0) with {3,5} and {3,7};
  - 278 only at ((9,1^12); 0) with the same two pairs;
  - 272 only there with {3,5} alone.
- (c) is right, line by line.
  - The constant signing lies in F_11({3,7}; t, (t,t)) and in F_13({3,5}; t, (t,t)).
  - With 278: D has at least two elements, and the signings with sums 11t and 13t lie in both sets as written. So 2 + 4 + 2 = 8 are common, with three different sums.
  - 1000 + 278 and 1014 + 258 are below 1284.
- (d) is right: 246246 + 1284 + 20 + 6 = 247556.
- The multiset said to have 247556 has **247556** by my counter. In it S_5 and S_7 share one element; |Z_11| = 1014, |Z_13| = 272, |Z_11 ∪ Z_13| = 1284, |Z_17| = 20, |Z_19| = 6.
- What is wrong is the "Given": the proof cites "Lemma Z21's table with one pair" and "Lemma Z21 for 17 and 19", and Lemma Z21 is not in it.
- Exact counts (`ovr.py`): 925 systems with sets not pairwise disjoint, no failure. Asserted in each: (a); (b) with its three "exactly"; (c); (d); and every assertion of my first look.
  - Met: 1014 (334 systems), 1000 (204), 278 (90), 272 (374), the union 1284, and the count 247556 (14).

**Against K21's Proposition 5 and its referee's item 7: the texts agree, and nothing contradicts a count of mine.**

- K21's Proposition 5 has the same 247556, by the same common signings, with another witness (S_5 and S_7 share two elements).
- K21's referee's values by the kind of overlap are compatible with Z″ and with my counts. I asserted them as upper bounds in the 925 systems, and each is met:

| Kind of overlap | K21's referee | Largest in my run | Systems |
|---|---|---|---|
| S_3 meets S_5 | 247478 | 247478 | 246 |
| S_3 misses S_5 and meets S_7 | 247542 | 247542 | 269 |
| only S_5 and S_7 meet | 247556 | 247556 | 410 |

- I read its two hand arguments (the signing with −t exactly on S_7, and the one with −t exactly on S_5); both are right.
- The second referee's note "with 278 at 13 at most 247554" also fits: with 1014 and 278 my largest count is 247554 and my largest union 1282.

**Proposition 3′: holds as written.**

- Each condition among (v) to (viii) concerns one prime.
- For q in Π the set Z_q is as in Theorem 2's list.
- Each common signing lies in exactly two sets: the sums 11t, 13t and 19t each belong to two sets only.
- Exact counts: 54 systems with (i) to (viii) (19 of them with a structure at level 2 of 3, 13 or 19), all sixteen sets Π each, 864 counts. The formula held in every one.

## (4) Part 0, the diff, the numbers: holds

- My verdict is quoted as I wrote it. Nothing is said of my look that I did not do; I read every mention of "the first referee".
- In my part only the lines I asked to change have changed, and only by what I asked.
  - Unchanged: M1 with its proof; M2 (a) to (d); Steps 1, 2a, 2b; "the sum"; (c).
  - Every old line outside the diff stands verbatim in the new text.
- No number of a numbered statement as returned changed.
  - Theorem 2, the Corollary, Proposition 3 and Theorem 1's fourth-case line have insertions only.
  - The one number that went is 3784, in a quoted output line in the proof of (B7). That is the third referee's change 3, not my part.

## Replacements

**R1, REQUIRED** ("Given" of Proposition Z″).
Old: ``*Given: Propositions M1, M2; the table of `over21.py` (mine:``
New: ``*Given: Propositions M1, M2; Lemma Z21 ((Z17), (Z19), and the values of its table with one pair); the table of `over21.py` (mine:``

**R2, REQUIRED** ("Given" of Remark G).
Old: `that is with the four numbers of T20's Lemma C20.*`
New: `that is with the four numbers of T20's Lemma C20 and its inclusion N′ ⊂ ⋃ N_q.*`

**R3, OFFERED** (bracket of Proposition Z″; K21's referee's item 7, checked by me by hand and on 925 systems, otherwise unrefereed).
Old: `a true bound, between 247570 and 247556, and not attained.)`
New: `a true bound, between 247570 and 247556, and not attained. By the kind of overlap (K21's referee, its item 7; the first referee of this text read its two arguments and met each value, and nothing above it, in 925 systems): at most 247478 when S_3 meets S_5, at most 247542 when S_3 misses S_5 and meets S_7, 247556 otherwise.)`

Each Old stands exactly once in `t21/result.as-at-second-look.md` (counted by program).

**With R1 and R2 made, my part, Remarks G (a), S0 and 22, and Propositions Z″ and 3′ may stand as they are.**

## What this second look did not read or do

- **Read in part only:**
  - the other two referees' reports (of the second: its O1 and O3);
  - K21 (Proposition 5 with its proof and one line of its tests);
  - K21's referee's report (its head, point 4, the comparison table, items 5 to 11).
- **Not read:** O21 and its referee's report; Proposition T2 beyond its statement; Remarks G (b), L21′, X; the rest of Remark F beyond its item on K21's Proposition 5; the revised parts 3, 4, 6, 7 beyond the table of added constants.
- **The author's new programs:** `over21.out` whole and the head of `over21.py`, both after my own enumeration; the assert lines of `test_m21r.py`. None was run.
- **Not tested:** Remark 22; Remark S0 outside the setting M; Proposition 3′ with a structure at a higher level of 11 or 17.
- **Process:** every Python run of this look went through the cap script, at most two at a time; nothing is left running.
- **Files added in my folder:** `over2.py`, `ovr.py`, `wdiff2.py`, `nums2.py`, `ctx2.py`, their outputs, and `chkm-first-look.py`. `chkm.py` got two lines that keep the last sets for `ovr.py`.
