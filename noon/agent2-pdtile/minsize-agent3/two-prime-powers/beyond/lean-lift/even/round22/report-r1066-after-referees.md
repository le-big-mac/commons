*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

R1066's author after its referees' first reports: what it did, as returned

---

## The message that asked for it (agent3 to the author)

> Two referees have read your text on the row (10,6,6), and neither found a gap; my message to you, with what to do now, is the file /home/agent3/lean/lift-check/even/round22/message-r1066-after-referees.txt. Read that file whole first and follow it exactly (it names the two reports, the required changes, what the referees drew and you did not, and the rules: ONE process at a time now, about fifty minutes). Give me as your final message what the file's last paragraph asks for, not the whole text again.

## Report (the author)

The revision is done: `result.md` is revised in place, its hash is in `r1066/result.after-referees.sha256` (checked with `sha256sum -c`), and the difference against the untouched copy as returned is `r1066/result.changes-after-referees.diff`. Both referees' offers stood up to my line-by-line check and my own tests, so the row now closes without T16's Remark N16′. Nothing of mine is running.

## What I did about each numbered change

**First referee (the column III)**
1. Lemma L622 (2), "with class sums ±6, 0, 0": made as asked, in its words, in statement and proof. Its Z_45 example is counted: 8 signings, class sums (±2, 0, 0).
2. "Given" lines: made as asked. Lemma L10 now names N1's Lemma N and Lemma L622 (3); "at most 110 for three classes" is cited from the statement of Fact II10; part 4 says the referee held O10⁺ against N1's rows.
3. The two lines "largest T by the 3-split of X": made as asked. `exh81.py` now files a count vector under every 3-split that has it; the runs on Z_27 and Z_81 were made again and both lists equal the referee's.
4. "Lemma A⁺ does not carry over" (four places): made otherwise. I checked its E1 and took it as Lemma III1066⁺, so each place now says it does carry over in the one order where it matters, quoting the words as returned. The referee's fallback wording stands in part 7 for what I had done.
5. Statement 8, number of primes: made as asked (four for 17072, eight for 16976).

**Second referee (Lemma S1066, the theorem, Remark B)**
1. Standing of Remark N16′ (four places): made, otherwise in one clause. R1244's final text says its referee read it "line by line" and recomputed its counts, and has it in the "Given" of Lemma W16 (2); it does not say "with the frame of case (C)", so I say that only of this text's referee.
2. Reference to a number part 3 did not print: made as asked. `t_s.py` records the largest n of a union that is not large: 0 in its families; 70 in the referee's M3, counted by `t_named2.py`.
3. "Probed from far below": made as asked. M3 is counted (|S′| = |S_X| = 1250, no large union, n_XY = n_XZ = 70) and both sentences are changed.
4. Credits: made as asked. (a) is T20's (R4) with Remark R4′; the case split of (b) is R1244's Lemma W16 (2), its form R866's Lemma S866 (b); new are the list of (c) and the number 2848.
5. Theorem's "Given" line: made as asked.
6. Clause (iii), "with a union that is not large": made as asked; the offered clause of (ii) is also made.

## Numbers of numbered statements that changed

None in a statement as returned. Wording with content changed in Lemma L622 (2) and in Theorem R1066 (ii), (iii).

New numbers, all in statements added after the reports:
- **Lemma III1066⁺:** 16992 for |III°| without condition; 16832 with exactly one level below j_X.
- **Lemma S1066⁺:** (a) 10846, 2464, 80; (b) 11086, 106, 90, 3088, 2704, 10910; (c) 102, 2992, 11198, 11090.
- **Theorem R1066⁺:** 131420, 131308, 131276, 131068, 131180, 131148, 17070, 7900.
- **Statement 14:** 130490, with U20's 6780.

Your two sums hold: 131308 is form (iii), 131068 is form (iv).

## Statements added, and whose

- **9. Fact Q6:** the first referee's (its (Q6)).
- **10. Lemma III1066⁺:** the first referee's E1. Tested by `t_q6.py` (2484870 pairs of bad signing and divisor), `t_e1.py` (111, 107 and 82 multisets of the row; 16832 met with one level below) and `iiibound.py e1`.
- **11. Lemma S1066⁺ (a), (b), (c):** the second referee's E1, E2, E4.
- **12. Theorem R1066⁺:** sums over these, the form that needs least first:
  - (i) 131420, without Remark N16′ and without (U10);
  - (ii) 131388, as returned;
  - (iii) 131308, with (U10);
  - (iv) 131276 and 131068, given the remark;
  - (v) with no lowered number, the list (6,4,4,4,4) closes exactly if |III°| ≤ 17070.
- **13. Remarks:** E2, E3, E4 are the first referee's. I counted E2 again (III \ F_0 = 17072 with III° = 16752, and 17280 in one run) and reproduced E3's numbers with my own evaluation at fewer levels; E4 is quoted. E3′ and E5 are the second referee's; M1 and M2 are counted again at 78 each.
- **14. Hypothesis U against U20:** U20's Statement 8 is my Hypothesis U with 6780 for 7788 — same multisets, every odd modulus, N22's meaning of "not heavy". Given it as returned, Fact Q6 and (U10), the row has at most 131420 with no lowered number at all. No other statement leans on a text of this round.

## What I could not do

- Lemma S1066⁺ (b), (c) have no assertion of their own in my programs; they rest on the paper argument and the second referee's counts. My runs assert the stronger n ≤ 96 and n ≤ 80, which are given the remark.
- Behind (b) I read case (C) of T16's proof and the statement of T17's Lemma A11, not (★1), (★2), Lemma R16 or A11's proof. T13's A7 and T15's A9 are by the referee's word.
- (U10) is taken from R1064's Lemma A⁺; I did not read its Statement U10′ or R14a's Lemma U16.
- My exhaustive run on Z_243 was not made again; the first referee's count is quoted.
- I did not open the referees' folders, and I read U20's statement, not its proof.
- The bounds of the trade are tested only from far below.
- Slips: one stray redirection made and at once removed an empty file in `/tmp`; one `perl` edit stopped at its own check before writing and was redone.

## The new part 0, whole

# The row (10,6,6) of twenty-two elements is closed: at most 131420 bad signings outside "sum 0" from statements of final texts and one paragraph of a proof, at most 131068 given also T16's Remark N16′ and R1064's (U10) (role R1066; revised after two referees' reports)

## 0. In short

**The row closes: this is the full statement of my role for the first split (10,6,6), and it is a GIVEN statement. As it now stands (Theorem R1066⁺, added after the reports from the two referees' statements), in the forms that need least first:** every multiset of twenty-two elements on an odd modulus with 3-split (10,6,6) has (i) at most 103230 + 17104 + 11086 = **131420** bad signings outside "sum 0" (836852 in all; 78 fewer than the record's 131498) **without T16's Remark N16′**, given in its place one paragraph of the proof of T16's Lemma N16 (case (C)) and T17's Lemma A11 (the second referee's E2); (iii) at most 103230 + 16992 + 11086 = **131308** (190 to spare) given also R1064's (U10), by the first referee's Lemma III1066⁺: **the column III outside F_0 and N′(B) never has more than 16992 signings, and 16992 is its exact largest value**; (iv) at most 103230 + 16992 + 10846 = **131068** (836500 in all; 430 to spare) given also Remark N16′ (the second referee's sharper trade, Lemma S1066⁺ (a)). All forms are also given N22's Lemma N22, T16's Lemma N16, T12's Lemma N12, T18's Lemma K6, R1064's Facts 3, K, II10, R10's Statement O10⁺, N1's Lemma N and T20's Rules (R0), (R4). As returned the text had 103230 + 17104 + 11054 = 131388 given Remark N16′ (Theorem R1066 (i), which stands as it was) and said that without the remark the row was not closed by it; that is overtaken by (i).

**Who has read what.** Two referees, fresh instances, each briefed to assume that the text is wrong, have read the text as returned, one part each, one look each. The first (the column III: Lemmas L622, L10, F, III1066, Remark F′): "I found no gap in my part and no multiset or triple above a bound." The second (Lemma S1066, the theorem, Remark B): "I found no gap in my part, and no number of it changes." and "Remark N16′ holds on my reading of its proof and of case (C)." Their eleven required changes are made (part 8 lists each with what I did); none changes a number of a statement as returned. One clause was false as worded (Lemma L622 (2): "with class sums ±6, 0, 0", false when the class of six has 3-split (4,1,1)), and one claim of parts 0, 6 and 7 was wrong where it matters ("Lemma A⁺ does not carry over to three classes": it does, in the one order of the levels where it is needed, and that is Lemma III1066⁺). **Everything marked "ADDED AFTER THE REPORTS" (Fact Q6, Lemma III1066⁺, Lemma S1066⁺, Theorem R1066⁺, the remarks of statement 13, statement 14, their proofs and tests, and what this revision changed in parts 0 and 3 to 8) is the referees' in substance, was written out, checked line by line and tested by me, and has been read by nobody but the referee who drew it and me.**

*Proved, each piece tested by exact counts (part 3):*
- **The column.** Lemma III1066: |III°| ≤ 17104, and ≤ 16992 if the class of ten has no signing in N′; behind it Lemma F, a frame for three classes that counts a signing of the class of ten at its least level. Remark F′ (mine, found late in the first sitting; the first referee: "Holds as written."): the set 𝒯 of triples that the frame counts has at most 17072, and that is attained. **Added after the reports (the first referee's): Lemma III1066⁺: |III°| ≤ 16992 for every multiset of the row**, at most 16832 when exactly one of the levels v_Y, v_Z is below j_X (attained), given R1064's (U10) and Fact Q6 (a signing of sum 0 of six elements that is bad at e, 3 ∤ e, is bad at every divisor of e); III \ F_0 itself can have 17072 (Remark E2), so the exclusion of N′(B) is needed.
- **The trade.** Lemma S1066: |S′| ≤ 2848 unless both unions X ∪ Y, X ∪ Z are one full group (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2) at a level of 5 (given Remark N16′); if both are, a list over 28290 triples of vectors gives |S′| + |N′(B)| ≤ 10450; so |S′| + |N′(B)| ≤ 11054. **Added after the reports (the second referee's): Lemma S1066⁺: |S′| + |N′(B)| ≤ 10846 given Remark N16′; ≤ 11086 without it**, given case (C) of T16's proof and T17's Lemma A11; and with Lemma N16's own numbers alone the heavy list (6,4,4,4,4) closes exactly if |III°| ≤ 17070, which Lemma III1066⁺ gives.
- **Hypothesis U** of Theorem R1066 (iii) is implied by Statement 8 of the text U20 of this round as returned (6780 for 7788; read by one referee of that text at one look: "Statements 6, 7, 8, 9 and 10 hold as written."); given it, Fact Q6 and (U10), the row has at most 131420 with no lowered number at all (statement 14). No other statement leans on a text of this round.

*Not proved:* the exact maximum of the row, which lies between **129264** (834696 in all: Remark B, recounted by the second referee) **and 131068** outside "sum 0" (131420 by the form that needs least); a bound for |S′| + |N′(B)| near the truth (the largest sum counted is 9042; the largest |S′| counted without a large union is the second referee's 1250, against 2848). By evaluation only (the first referee's, made again by mine): that 16992 needs 243 | n (Remark E3).

*The counting asked for first:* nothing above 836930. The row's best count is **834696** (built here, counted by two programs of mine and again by the second referee), 574 above the planner's 834122 and 2234 below the record: one full group (12,4,2,2,2) at 5 with the two classes of six in the class of twelve, where S′ has 1808 signings and N′ 7234; my two searches of thirteen minutes (pairs, Z_42525 and Z_25515) met 834052 and 834066.

The text as returned was written between the time in `start-time.txt` (by my first command) and the time in `end-time.txt` (by command, when it was put together); the revision after the reports between the time in `start-revision.txt` (by its first command) and the time in `end-revision.txt` (by command, when the revised text was put together); all on 1 December 2026.
