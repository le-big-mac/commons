*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 10. Changes after the referees' reports (2 December 2026)

Every numbered required change of the three reports, every offered change that I took, every item of "what is missing among what the statements rest on", and the referees' own unread findings, each with what I did. Where I took a referee's wording I looked the thing up at its source first; where the words are another text's they were cut from that text by program (`fixrev.py`), and `saquotes.py` holds the quotations of this text against their files.

**Referee saa** (`../report-referee-saa.md`).

1. *Lemma A3 (iii), "the number of such cells among flat cells is even" untrue for one signing.* Made as asked, in the statement ("the number of cells with an odd number of elements is even, because m is even") and in the proof; the next sentence of the proof no longer says "and all cells are to be flat". The referee's offered (c) (the telescoping inequality needs nothing of the cells) is in the statement.
2. *Lemma A2, last sentence, too wide for odd m.* Made as asked, with the referee's example on Z_5 (counted again: `sacount26.out`, (4): n_5 = 2, no η in M_5 with v_5 ≡ r).
3. *Lemma A1, the remark asserted without an example.* Made otherwise: the remark now points to Remark A10 (1), which has the two examples. Both counted by my own counter: the one on Z_35 is bad at 5, 7 AND 35 (the referee's sentence names 5 and 7; S = Φ_5·Φ_7·Φ_35 says the same); the one of 26 elements is bad at exactly 5 and 77, as the referee says.
4. *Lemma A2, h ≥ 1.* Made as asked ("a nonempty class … with h ≥ 1 elements"), also in (iv) and in Lemma A4.
5. *Lemma A2 (iii), places up to a translation.* Made as asked, in the statement, and with the line on p-full and on the rank in the proof.
6. *Part 1, the source of v_d.* Made as asked: the clause is moved under `kconst/one`, with its words cut from there.

Offered: (a) the prime power footing: made (the paragraph "Two footings", the head, part 0, the "Given" of Proposition A7), after checking each "Given" line. (b) the quotation of `quarter/two` §4 in part 6: made, with the text's words. (d) the term for cells with an odd number of elements: taken as a lead, Remark A9 (3) (vi); its 8192 is the referee's enumeration, not checked by me; its 14816 is in my output.

*Missing (saa):* h ≥ 1 and the rank under translation: made (4, 5). Lemma 5 at a prime power by a one-line count: made, and for every d (Proposition A7 (0) with its proof; `quarter/two`'s Lemma 5 is no longer given). "The Given of Lemma A1 is a step inside a proof": said in that "Given" line.

**Referee sab** (`../report-referee-sab.md`).

1. *Credit and "Given" of Lemma A5.* Made as asked, after looking up Steps 2 and 3 of `kconst/two` (the proof of its Lemma C2): the "Given" line of Lemma A5, and parts 6 ("what stands in the texts", "mine"). The quotations are checked against that text by program.
2. *The head's "given" for the tail.* Made as asked: the head, Theorem A's "Given" and part 5, item 6 say that 0.0000574 is the sum of two numbers and stands in neither text (I searched both for "0.0000574" and "5.74": nothing; the combination text has it once).
3. *Lemma J's own footing.* Made as asked: part 5, item 4 has the two "Given" lines of P2's Lemma J and J′, cut from P2's text; item 3 says that (5.1) is used only through Lemma J.

Offered: 1 (the tail from 38): made, with a proof of my own in two lines (proof of Theorem A); it changes NP\*(36) from 117524274 to 115552024 (and the row without Lemma A6 at 36 from 135139380 to 133167132) and nothing else. 2 (the size of the tail): taken as a lead, Remark A10 (4); not formed by me. 3 (cite Lemma A6 with one place in Proposition A7 (b), (c)): made; the count "P(v_d exists) ≤ 2^(−E)" is no longer among what is given, and the last sentence of Lemma A6 has the referee's words. 4 (delete "+ …" in the proof of Lemma A5 (ii)): made. 5 (a maximum over no k or no N is 0): made. 6 (the last parenthesis of the proof of Theorem A): made.

*Missing (sab):* (5.1) through Lemma J: made (3). `sign-four-result.md`: its Lemma L (4) under `quarter/two`'s Lemma 5 is no longer needed (Proposition A7 (0)); its Lemma W under the 5.5·10⁻⁵ is named in Theorem A's "Given" and in part 5, item 6; not opened by me either. The 2.4·10⁻⁶ as a program's output: said in the head, in Theorem A's "Given" and in part 5. That the numbers of the round rest on Lemma J′ at {5, 7}: now Theorem B (b): they rest on it at m = 26 only. The hand argument that no count below twenty elements can test T_J: checked, written out and taken as Remark A10 (2), for d = pq.

**Referee sac** (`../report-referee-sac.md`).

1. *The definition of X_p in Direct.* Made as asked: X_5 is defined as the exact maximum, X_p for p ≥ 7 as the sum of maxima, and the other reading is given with its numbers, formed again by `sanum2.py` (550124 at 28, 1777589624 at 40, at most 1.0561 times NP\*(m), still below both numbers of (S1) from 26 to 200).
2. *Remark A9 (2), the untrue sentence about the search's multiset.* Made as asked, after forming the count again with a program of my own (`sacount26.py`): lists (4,4,4,4,10) modulo 5; 107760 at 5, 8192 at 7, 2592 at 25, 32 at 11, 2 at 13, nothing at the other divisors; 118578 in all, no signing counted twice. The text says that the sentence as returned was wrong.
3. *The head's list of what is given.* Made: (F2), (J3), (T6) and the two parts of the tail are in the head (made once with sab's 2).
4. *Proposition A7's "Given".* Made otherwise: c_a·c_b ≤ c_(a+b) is added, for (a); the count of Lemma C's proof is not added but taken out of what is needed (sab's offered 3), and the "Given" line says so.
5. *Two rounded numbers said as bounds.* Made as asked: "below 0.6229", "between 0.01166 and 0.01398" (my program: 0.622809… at 26; 0.011665279 at 162 and 0.013971117 at 26).

Offered: (a) the numbers without the transfer: made, as Theorem B (b) and (c), formed again by `sanum2.py` (the referee's numbers, digit for digit where I compared: 242720; 1.0403; 0.9627; 0.7061; without Lemma A6 as well: not at 26, 28, 30, 32). (b) what asserts "<": `sanum2.py` asserts it. (c) the comment "(text, Lemma S2)" in `salib.py`: NOT made; `salib.py` is the program that the referees read and that produced the numbers, and I left it untouched (the comment should read "Lemma A3"; likewise a comment in `btop_table` says "Lemma A6" rightly).

*Missing (sac):* anything for m > 200: still missing. A sharp test of the transfer: still missing; by Theorem B (b) it now carries (S1) at 26 only, and by Remark A10 (2) no count below twenty elements can give it at d = pq; for the other two-prime divisors only the counts say so. A count with a signing at a three-prime divisor or at a rank above 2: still missing. A reading of the forms of the givens: the forms that the referee looked up are as I use them, by its report; the others stand as in part 5, read as said there.

**The coordinator's message.** The two footings and the second row are written into the statements (the paragraph "Two footings", Proposition A7's "Given", Theorem A, Theorem B (b), (c)), the head, the first sentence and part 0. Of the referees' own unread findings: sab's tail from 38 is proved and taken; sab's lead on the size of the tail and saa's lead (d) stay leads and are said so; saa's two examples are counted by my counter; saa's remark on seventy elements is proved in two lines (Remark A10 (1)); sab's hand argument is checked and written out (Remark A10 (2)). Each stands with whose it is and "read by nobody but its referee and me".

**Numbers that changed or were added.** Changed: NP\*(36) = 115552024 (was 117524274), with its quotients 0.001682, 0.01273, 0.3627, 0.4837, 0.3638 and 1.2109 times the searcher's count (was 1.2315); the row "without Lemma A6" at 36: 133167132 (was 135139380); "at most 0.6228" and "between 0.01167 and 0.01397" reworded (5). Added: the row NP°(m) for every even m from 10 to 200 with its quotients (three new columns of `np-star.tsv`, two of the table of part 9); the row without both lemmas; the quotient of the sum of the prime power terms by U(m) (83.0 to 91.8 per cent for 26 ≤ m ≤ 200; part 11 has what it is and is not); NP\* with X_5 as a sum of maxima; the count of the search's multiset divisor by divisor. `np-star.as-returned.tsv` and `table.as-returned.md` are the files as returned; `mkrev.out` lists what differs: the row 36 alone.

**What I could not do.** A proof for m > 200; a count that tests Lemma J′ sharply; the leads of Remark A9 (3) (vi) and Remark A10 (4); a second look at P2's proof of Lemma J (ii) line by line.
