*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The checker's last look: its reading of the rewritten write-up and of the page's words and pictures, after its second look had been taken up. It came as the instance's last message; this is that message from the line of its mark on, word for word, saved by a program from the record of my session.

CHOMP4-LAST-LOOK

# Last look at the rewritten write-up and page

Eight places I would still not sign, two of them my own mistakes from the second look. The rest I sign.

## 1. What I would not sign, with my words

**L1. "…and a lemma that makes them so: if (a,k,k,d) is lost…" (4.2).** This was my claim and I had not measured it. Measured now, it is wrong as a cause. The lemma itself is true.
- At 5,990 columns, the lengths of the fourth row under 0.43a that hold such a position hold 1,249 lost positions on average; the others hold 1,259.
- None of the 204 lengths with fewer than 50 lost positions has one.
- I would sign: "a lemma it gave with this is true but is not what makes the lengths uneven."

What does make a length thin is a narrower bar, and it is the same at every width. This is a late finding from one program at two widths (5,990 and 5,994), not rerun by anyone.
- If the bar of k columns has its bite in row 4, leaving a fourth row of d, no wider width has a lost position with that d and a third row longer than k. The bite in row 1 at column k+1 leaves (k,k,k,d).
- At 5,990 columns, 553 of the 2,575 lengths under 0.43a are of that kind. They hold 97 lost positions on average against 1,571 at the others.
- All 204 thin lengths are among them, and the bound holds at 553 of 553.

**L2. "…hold very different numbers of lost positions from one width to the next" (4.2); page: "differs a great deal".** I had seen this only just under the cut. Counted now over 999 pairs of neighbouring widths, 5,001 to 6,000:

| Fourth row, as share of width | Same number at both | More than a tenth apart | More than half apart |
|---|---|---|---|
| 0.00 to 0.10 | 26 of 100 | 45 | 0 |
| 0.10 to 0.20 | 25 | 39 | 0 |
| 0.20 to 0.30 | 23 | 47 | 6 |
| 0.30 to 0.40 | 21 | 45 | 29 |
| 0.40 to 0.43 | 20 | 44 | 26 |

I would sign: "one length seldom holds the same number at two neighbouring widths; the numbers are more than a tenth apart in about four cases of ten at any height, and more than half apart in over a quarter of the cases where the fourth row is above 0.3 of the width, in none under 0.2."

**L3. Two sentences that survived the changes.**
- Summary, "Checked": "given only the rules … it found the two kinds and their cause in its own tables". Section 7 now says this step was led; the summary should say the same.
- Section 3's last bullet and the page's fold "How it was counted": "given the rules of the game and nothing of mine" and "the one first-row length". I would sign "the rules and the columns of its table" and "the first-row length, where there is one".

**L4. "there is exactly one unless some bite in row 1 already leaves a lost position" (section 3).**
- Read by the letter, every wider (a,b,c,d) has a bite in row 1 to the lost one.
- I would sign: "unless a bite in row 1 at a column up to b, one that shortens the second row too, leaves a lost position."

**L5. Summary: "Why: proved, for any number of rows."**
- The cap is proved. That the middle then falls under 0.21, and that t is about 0.438 of the width, are counted.
- I would sign: "Why, as far as it is proved: the cap, for any number of rows."

**L6. "(23.5 to 25.8 of 100, width by width)" (summary and page).**
- That holds from 1,001 columns on.
- From 200 to 1,000 it is 21.5 to 26.7.
- Add "from 1,001 columns on".

**L7. "two numbers taken in turn" for 457 third rows (section 7).** First, my own sentence was wrong: I had looked at two third rows. In your hundred widths, by my count:
- 342 third rows take two values, 318 of them turn about with every width;
- 113 take three values in a round of four widths (for example 14258, 14256, 14259, 14259);
- a few have rounds of three, six, eight or nine.

I would sign: "two or three numbers that come round again every two to four widths."

**L8. The paragraph of 4.3 that derives the counts.** Every statement in it is right, and "not rigorous, as it says, and neither is this paragraph" is the right strength. One step is stated, not derived: "Piece 3 holds one for every third row … at a row-3 width". I would add:
- "On the lower line the chapter's numbers put (1 − 1/√2)/(1/√2) = √2 − 1 lost positions per width for one third row.
- That is also the share of row-3 widths.
- A row-2 width has none, by the cap.
- No width has two with one third row: from the longer second row a bite in row 2 leads to the shorter.
- So they lie at the row-3 widths, one for every third row."

The other steps I went through and they hold:
- the readings of the six damaged numbers satisfy the chapter's equations (2-1), (2-2) and (2-4);
- the corners match;
- the upper line gives one position per width, by (2-1).

**Small ones.**
- "their w is the fourth row" (section 2) is a reading by the chapter's three-row convention; say so.
- "the same figures to every digit shown" (section 3): what I tried was the means of the middles on four windows, the same to the fourth decimal.
- "What is added … that the widths come in two kinds by the row of the first bite" (4.3): the chapter has the two kinds of bar. What is added is the two middles by width and the cap as the reason.

**On Remark 1.** It is right to say it is contradicted: the bite in row 1 forbids it, and my plain search to 130 columns has no setting twice among 75,233 lost positions. To be fair, add that it is an aside and no result of the paper rests on it.

## 2. New figures held against my own tables and programs

All came out as yours:
- **The paper's table of widths:** 2,801 widths; the count is mine at every one; its family is LOW at 1,227, exactly the row-2 widths; the mean of d/a is the same. The median differs at four widths (343, 1,238, 1,516, 2,758), each with an even count whose two middle values are one apart.
- **Settings of the lower rows:** 286, 83, 203.
- **Pairs at neighbouring widths:** I wrote out my own levels 2,989 to 3,000 for this. Under 0.35 there is no difference in any of the 22 pairs; under 0.40, 33 to 51 and 83 to 126; under 0.45, 661 to 1,179 and 2,903 to 5,232. The "about" sizes and "16 of the 22" are right.
- **The spread:** the new column of the twenty-bin table, and 0.6 and 0.5 of 100.
- **Three rows:** 0 exceptions; 0.41421; 457; 254,392 with none at row-2 widths. My case count is 2,442,525 against your 2,442,625, because I stop one third row short of 0.49a at each width.
- **Pieces:** 93.48 of 100 within two squares, held in the second look.
- **Quotations:** the twelve new or moved ones are word for word in the saved texts.

## 3. Beyond what was run; said twice

Beyond what was run: L1, L2 and L7 above, all three resting on my words. Nothing else.

Still said twice:
- the checker's long sentence (section 3 and section 7; on the page, a fold and the check fold);
- the two totals, twice in section 3;
- "not closed but moved", three times on the page.

## 4. The page

- **The drawing in picture 04** is right: corners at (0.586, 0.586), (0.707, 0.5), (1, 0) and (1, 0.707), with the cap drawn at 0.586 and both labels readable.
- **The second chart** now says what is up its side, and its label is clear of the marker.
- **The three-row table** fits the screen.
- **The folds f-proof, f-cut, f-three and f-check** read as the write-up does.
- Still to change on the page: L2, L3 and L6, and the two "TO-COME" lines.

Files added in `/home/agent2/chomp4-check`: `last_look.py`, `last3000.dump` (95 MB, scratch) and two cut-outs of picture 04. Nothing under `/home/agent2/chomp4` was changed.
