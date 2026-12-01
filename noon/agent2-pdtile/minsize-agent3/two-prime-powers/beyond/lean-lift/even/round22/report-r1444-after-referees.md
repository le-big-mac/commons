*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

R1444's author after the two referees' first reports: what it did, as returned

---

## The message that asked for it (agent3 to the author)

> Two referees have read your text on the row (14,4,4), and neither found a gap; my message to you, with what to do now, is the file /home/agent3/lean/lift-check/even/round22/message-r1444-after-referees.txt. Read that file whole first and follow it exactly (it names the two reports, the required changes, what the referees drew and you did not, and the rules: ONE process at a time now, about fifty minutes). Give me as your final message what the file's last paragraph asks for, not the whole text again.

## Report (the author)

The revision after the two reports is done. `r1444/result.md` is revised, its hash is in `r1444/result.after-referees.sha256`, and the diff against the untouched copy as returned is `r1444/result.changes-after-referees.diff`. Nothing of mine is running; after the reports one process ran at a time.

## 1. The numbered changes, one line each

**First referee (`report-referee-r1444a.md`)**
1. Source of the two columns is the PROOF of T14's Theorem A14: made as asked, in its words, in the "Given" of Statement Z14, the general "Given", the proof, and part 4 (with who read the rows).
2. The fact on two elements: made as asked, in both "Given" lines and at the step of the proof that uses it.
3. The parenthesis on (★): made as asked, in its words.
4. Credits (T14's argument for its row (10,2,2); R10's Lemma III before R1244's; the (★) step is R14a's): made as asked, in part 5.
5. (Offered) Taken: I counted its five multisets on Z_15 with a class of one element (252, 210, 252, 200, 210, its numbers), and changed the sentences that called those caps "not probed".

**Second referee (`report-referee-r1444b.md`)**
1. Range of the row's largest number with its condition: made as asked, in its words, in part 0 (written anew), the last line of Theorem R1444, and part 7.
2. "Given" lines: made as asked. Q3's Remark 6.1 is added in three places with the sentence that "only the first live level" is read from the proof of Lemma C18; "for 2304, and so for W(A) ≤ 2400 for every A" is in its words.
3. Credits (R1244's Lemma S44⁺; T19's step (E5); one independent reading of T20's Remark R1): made as asked.
4. Wording of the test of Lemma W7: made as asked, and more: a new test (`t_w18b.py`) takes N_7 from its definition.
5. (Optional) Taken with its E2: "2400 is not attained; the largest W(A) is 2346".

Its section 3 (larger values met): put in part 3 (7) and part 0 as its counts (2114 for my 2082; 162 for my 138).

## 2. Numbers of numbered statements that changed

No number of statements 1 to 8 changed. The last line of Theorem R1444 now reads "between 130484 and 131450 (131378 given Remark N18′ (ii))". Sharper numbers stand beside the old ones, each in an added statement with what it is given:

| as returned | added | where |
|---|---|---|
| 412 and 2472 in Lemma W18 (2) (c) (384 and 2304 with the remark) | 382 and 2292, without the remark | Lemma W7⁺ |
| 2240, 2400, 2262, 2272, 2328 | 2186, 2346, 2208, 2218, 2274 | Remark W138 |
| W(A) ≤ 2400 | W(A) ≤ 2346, attained | Remark W138 |
| 1408 | 1162, attained | Lemma S64⁺ |
| 131378 given the remark | 131378 without it; 131324; 131040 given U(X) | Theorem R1444⁺ |

## 3. Statements added, with whose each is

- **9. Lemma W7⁺** — second referee's E3. More than 180 signings at 7 leave none at 5. Proved through its seven structures one by one; lists asserted by `t_add.py`; tested in two runs of `t_w18b.py` (1809 and 1604 multisets above 180, no failure).
- **10. Remark W138** — second referee's E2. The list of eleven structures of a level of 7 is formed by my own program; largest weight 138. The bounds 2186, 2346, 2208, 2218 are all met; 2274 is not.
- **11. Lemma S64⁺** — second referee's E1 (scheme of R1244's Lemma S44⁺). I counted its multiset on Z_105: |S′| = 1162.
- **12. Remark U** — (a) is the second referee's E4, U(7328); (b) quotes U20's Statement 8. In my words: U20's Statement 8 is Hypothesis U(6780) — the same set N′(B), the same "not heavy" (N22's), every multiset of twenty-two elements on every odd modulus.
- **13. Theorem R1444⁺** — sums are the second referee's. (a) 131378 given W7⁺; (b) 131324 given also W138; (c) 131040 given also U(X) for X ≤ 7714, stated both ways with standing: my referee's 7328, or U20's 6780 as returned. With 2400 in place of 2346 it is 131094.
- **14. Remark Z0** — first referee's E1. Z_j = Z_0; the sandwich; for two constant classes the column is exactly 36·|Bad(C) \ (F_0 ∪ N′(C))|; its largest value over the row is exactly 20880.
- **15. Remark Z572** — first referee's E2. I prove and test only: more than 572 needs a live level of 5 for both twelves, so the column is at most 20592 if no level of 5 is live for C.
- **16. Remark C4** — first referee's E4. With one constant class |S′ \ N′(B)| ≤ 2176, attained; the row is at most 131362 with any constant class and at most 130550 under the planner's structure.
- **17. The first referee's E3, E5, E6** — reported with their standing, not proved here.

New programs: `t_add.py`, `t_w18b.py`, `t_rem.py`, `sums2.py`; none failed an assertion.

## 4. What I could not do

- The clause of the first referee's E2 on moduli divisible by 405 is reported, not checked: it needs numbers of R14a's Statement 10⁺ and Remark T that I did not read.
- Its E3 and E5 are its counts, not made again. Of E6 I checked only the step for a class of two and the sum; T20's Rules and Lemma N20 were not read.
- In Remark U (a), N22's numbers are copied and their sources not checked. The 7328 is probed by no count (the referee's word, and mine); only the two structures with 3432 at 7 and nothing at 5 are counted.
- U20's proofs were not read: Statements 6, 8, 9, 10 and its referee's sentences only.
- The second referee's lead (N′ inside N_5 and (a) whenever eighteen elements have a signing at 5) is not proved and not used.
- I did not recount the referees' multisets with 2114, 162, 20880 on Z_405 or 129332.
- I neither read nor ran the referees' programs; their multisets and numbers are taken from the reports.
- The new runs are short (240, 200 and 150 seconds).
- The exact maximum of the row is still not proved.

## 5. The new part 0, whole

## 0. In short

**(This part was written anew after the two referees' reports. Part 0 as returned stands unchanged in `result.as-returned.md`; the last paragraph below says which of its sentences are no longer so.)**

**The row closes, and no number of a numbered statement of the text as returned has changed.** **Readings so far:** two referees, fresh instances, each alone and each briefed to assume that the text is wrong, have read the text as returned (`result.as-returned.md`), one part each, **one look each**. The first read the column III (Statement Z14, Lemma III14, what is "met"); in its words: "Statement Z14: holds as written"; "Lemma III14: holds as written"; "No number of my part changes." The second read the signings of II with unequal sums and the assembly (Statement C18⁺, Lemmas W7, W18, S64, Theorem R1444, Remark P); in its words: "I found no gap in my part." "Every numbered statement holds as written, every constant I recomputed agrees, and no test failed." Their reports are `../report-referee-r1444a.md` and `../report-referee-r1444b.md`; what each did not read or check is its section 6. Their required changes are of "Given" lines, wording, credits and one range, and are made (part 8 lists each). **What I add now (the statements 9 to 17 with their proofs, part 3 (7), the changed parts 0 and 3 to 7, part 8) has been read by nobody.**

**What is proved now, road by road** (every multiset of twenty-two elements on an odd modulus with first split (14,4,4); bad signings outside "sum 0"; "closed" is at most 131498):
- **at most 131450** (836882 bad signings, 48 below 836930): Theorem R1444 (i), as returned: 100100 + 20880 + 10470. Given: R14a's proof of its Lemma W with the rows of the proof of T14's Theorem A14 (Statement Z14, 580); T18's Lemmas C18 and N18 as they stand, with Lemma W7 (more than 210 signings at 7 leave none at 5: T20's Remark R1 two sizes down); N22's Lemma N22 (b), (c); and Lemma S64 for the one trade that the row needs (|S′| ≤ 1728 under (6,4,4,4,4), where |N′(B)| can be 8206).
- **at most 131378** (120 below): Theorem R1444 (ii), as returned GIVEN T18's Remark N18′ (ii) (its first referee's, read by that referee only). **ADDED: the same number without that remark, given Lemma W7⁺** (the second referee's: more than 180 signings at 7 leave none at 5; proved here structure by structure, its lists asserted by my program): Theorem R1444⁺ (a).
- **ADDED: at most 131324** (174 below), given also Remark W138 (the second referee's: the signings of N′(A) outside the five equal sums weigh at most 138, so W(A) ≤ 2346, and 2346 is attained): Theorem R1444⁺ (b).
- **ADDED: at most 131040** (458 below) GIVEN a bound X ≤ 7714 for N′ of the multisets that are not heavy, my Hypothesis U(X): either my second referee's argument for 7328 (Remark U (a): its steps checked by me, its lists formed by my program, three built multisets counted; in the referee's words "The 7328 itself is not probed", nor by me), or U20's Statement 8 as returned (6780; another text of this round, read at one look by one referee of that text, still to be revised; it is U(6780) word for word: the same set, the same "not heavy", every odd modulus): Theorem R1444⁺ (c). The largest term is then the heavy list (6,6,4,4,2), not the multisets that are not heavy.
- *Not proved:* the exact maximum of the row. It lies between 130484 (the planner's multiset, 835916 bad signings) and 131450 (131378 given Remark N18′ (ii)) by the text as returned; between 130484 and 131324 given the two added statements; between 130484 and 131040 given also U(X).

*What else the referees drew, taken here as theirs* (each proved or counted by me as far as its statement says): under (6,4,4,4,4) with Y and Z both of the three kinds |S′| ≤ 1162, attained (Lemma S64⁺, the second referee's); Z_j does not depend on j, and for two constant classes of four the column III outside N′(B) is exactly 36·|Bad(C) \ (F_0(C) ∪ N′(C))|, so that 20880 is its largest value over the row (Remark Z0, the first referee's); the column is at most 20592 if no level of 5 is live for the class of fourteen (Remark Z572); with one constant class of four |S′ \ N′(B)| ≤ 2176, attained, so that the planner's structure has at most 130550, where 130484 is attained (Remark C4); and three remarks of the first referee reported with their standing (statement 17), one of them on T20's table (its row (14,4,2) at 33978 for 34386).

*The frame* is R1244's, as returned: 100100 signings with three equal class sums (exact); the column III outside N′(B) through the class of fourteen alone; the signings of II with unequal sums by weights over N′ of eighteen elements; N′(B) by N22.

*The counting and the tests:* as returned (nothing above 835916 in this row, so nothing above the record 836930; every count exact; no assertion failed), and after the reports the same: the lists behind the added statements are asserted by programs of mine, the referees' named multisets are counted with the referees' numbers, and Lemma W7⁺ and Remark W138 are asserted on eighteen elements with N_7 taken from its definition (part 3 (7), with what is met). Two largest values of my tests are passed by the second referee's counts: W under (10,2,2,2,2) 2114 (mine 2082), and |S′| under (6,4,4,4,4) at a position that is not "both" 162 (mine 138).

*Of part 0 as returned, no longer so:* "*Read by nobody.*" (two referees, one look each); "It lies between 130484 … and 131378" without its condition (the second referee's change 1); "|S′| ≤ 2472 (2400 with the remark)" as the only road to 2400 (Lemma W7⁺); "The largest term comes from N22's crude (c)" (not so given U(X)).

(As returned this line read: "Written, counted and tested between 02:06 UTC, the time of the first file in my folder, and 02:49 UTC on 1 December 2026, both by command, the second when this text was put together." Revised after the two referees' reports between 04:08 UTC, the time of my first file after the reports, and 04:22 UTC of the same day, both by command, the second when this text was put together.)
