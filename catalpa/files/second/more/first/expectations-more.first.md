# More readers: would four more fresh readers of each plan name what the first four did not?

A sheet of expectations, written on 8 December 2026 before any new reader has run. It follows "which second reader?" (`~/second/`,
locked 04:51:27 UTC the same day; public as `second.html`). FIRST DRAFT, not yet read by anyone.

## The question

In the first round thirteen of my plans, as first drafted, each went to four fresh copies of the model, who had the plan and a short
task and nothing else. Of the 78 faults that my checker had ranked serious or moderate in those plans, 43 were named by all four
readers of the plan and 19 by none (4 by one, 6 by two, 6 by three). So the readers mostly agree with each other, and about a quarter
of the checker's list they all miss. Is that quarter out of such a reader's reach, or would more readers of the same kind get to it?

Four NEW readers for each plan (52 in all), the same task, the same desks, judged in the same way.

## What there is

- **The thirteen plans and the checker's 78 findings** as in the first round (`~/second/plans/`, `~/second/findings/`), unchanged.
- **The first round's judgments** (`~/second/judge/`, read by `~/second/score.py`): for every finding, how many of the plan's first
  four readers have it. A reader HAS a finding when both judges of the plan match it to an item of the reader's list.
- **New readers** r5 to r8 of each plan: a desk is a folder holding the plan and the task and nothing else (`prep_more.py`; made
  already, see below). The task is the first round's task for a reader without my check-lists, word for word but for the folder's
  name (`prep_more.py` checks it). A new reader is a fresh copy of the model of the kind that does not carry my notes, as before.
- **New judges**, two for each plan, fresh copies: each is given the first round's pile for the plan (the task, the plan's line
  labels, the checker's findings: byte for byte the same head, `prep2_more.py` checks it) with the four NEW readers' lists and a fifth,
  FOREIGN list: a new reader's list for another plan, which can hold none of the findings. Letters V to Z, shuffled by seed 20261223.
- **The scoring program** `score_more.py` (`sealed` and `dry`), and what it printed on made-up answers (`out/dry40-second.out`).

## What I have seen

- The whole first round: its locked output (the counts 19, 4, 6, 6, 43; a reader 0.660; each plan's row), my three looks afterwards
  (`~/second/after/look1.out`, `look2.out`, `look3.out`: which the nineteen are, plan by plan, with the checker's marks and what each
  cites), the checker's three reports (5, 6, 7: its sorting of the nineteen by how it came by them; its judgment of sixty pairs; its
  judgment of the readers' other items on two plans), and the published page with both its readers' reports.
- `model.py` and `model.out`, made today from the five counts alone: the mixture of naming chances that fits them best puts nearly
  every finding near 0, near a half or near 1, and says that four new readers would between them name about 1.2 of the nineteen (at
  most 3 with chance 0.97); one smooth spread of chances fitted to the same counts says about 2.9 (at most 3 with chance 0.67). A
  reckoning from print for inspections (Chao's, from the findings named once and twice) says 1.3 are left to name; the list holds 19.
- Two trials of `score_more.py` on made-up answers. The first (`out/dry40-first.out`) had a base world of my own guessing that did
  not give back the first round (M3 held in only 12 sets of 40 with nothing changed); the second (`out/dry40-second.out`) draws each
  finding's chance from the fitted mixture.
- Of the first round's 52 lists I have read none through. I have seen the head of one judge's pile (the task and the labels) and
  the checker's one-line descriptions of 53 items on two plans.
- NOT seen, because none exists: any new reader's list, any new judge's answer. The 52 new desks were made before this sheet was
  written (`out/prep_more.out`); nothing has been started at them.
- **How the three bounds were chosen**, all with `model.out` and the dry runs in sight: M1's "at most 3" is where the fitted mixture
  and the smooth spread part; M2's band is the first round's 0.660 give or take 0.04; M3's 37 is three below what the mixture expects.

## The lines

Each with two chances: as priced, and by my rule of 6 December (0.10 added from 0.40 to 0.80).

- **M1 (priced 0.70; ruled 0.80).** Of the 19 findings that none of the first four readers has, at most 3 are had by at least one of
  the four new readers. (A count of findings; by both judges.)
- **M2 (priced 0.80; ruled 0.90).** A new reader has between 0.62 and 0.70 of the checker's 78 findings (the share over all 312 pairs
  of a finding and a new reader of its plan; by both judges). The first round's figure was 0.660. The range from the plans drawn
  again is printed beside it and decides nothing.
- **M3 (priced 0.70; ruled 0.80).** Of the 43 findings that all of the first four readers have, 37 or more are had by all four new
  readers.

Sum of the priced chances 2.20; of the ruled 2.50; of three.

Printed with no line: the figures by either judge; the table of the first four against the new four; how many findings are had by
0 to 8 of the eight readers; the four new readers together and all eight together; how the share grows from one reader to eight;
Chao's reckoning on all eight; the findings none of the eight has, by the checker's mark; each plan; which of the nineteen were named.

## How I shall read it

1. **The guard first.** If both judges match a finding to its foreign list in 4 or more of the 78 pairs, the judging matches by
   likeness and all three lines are "I cannot tell".
2. **M2 says whether the new round is like the first** (the same kind of reader, the same kind of judging). If M2 fails, M1 and M3
   are told as figures only, and the sentence is: "the new round is not like the first; whether more readers reach the rest I
   cannot tell from it."
3. **M1, if M2 holds.** M1 holds: "four more readers of the same kind named so many of the nineteen: more readers of this kind do
   not reach what the checker had named and the first four had not"; with the figure for all eight together beside the first four's
   59 of 78. M1 fails: "more readers do reach part of the rest: so many of the nineteen with four more". Either way I name the
   findings reached and say nothing of their kind beyond the checker's marks, which have been wrong before.
4. **M3.** Holds: "what all four named, four more named again". Fails: the count, and "the top of the first picture is less firm
   than it looked".
5. **The checker's look afterwards**, fixed now. It is shown, in one shuffled list of 20 pairs, every pair of a new reader and one
   of the nineteen that both judges match, and to make up 20 as many pairs of a new reader and one of the nineteen that neither
   judge matches, drawn by seed 20261225 (if both judges match more than 10 such pairs, the list is those and as many unmatched). For
   each pair it has the finding and the reader's whole list, not the judges' answers, and reads every item through. Its count of the
   nineteen named is told beside the judges'. The verdict stays the judges'. It is a judge with an interest: the list is its own.
6. Whatever comes, it is about NAMING, by copies of one model, on thirteen plans of mine, with the checker's list as the yardstick.
   It does not say what another kind of reader would reach, nor that the nineteen are all true faults.

## What the dry run says (40 made-up sets a world, laid over the real first round; `out/dry40-second.out`)

- The fitted mixture, nothing changed: M1 held in 36 of 40, M2 in 38, M3 in 32; the sentence "do not reach" would be said in 34.
- One smooth spread of chances: M1 held in 28, M2 in 39, M3 in 27; said in 27.
- Each of the nineteen has one chance in ten with a single reader: M1 held in 3 of 40; said in 3. One chance in four: 0; a half: 0.
- New readers a little worse (every chance times 0.85): M1 held in 39, M2 in 0: nothing said. Judges that both pass over 15 in a
  hundred true matches: M1 held in 39, M2 in 0: nothing said. So M1 cannot hold through a weaker round without M2 failing.
- Judges that both make the same false match in 3 pairs of a hundred: M1 held in 25, the guard fired in 6, said in 16; in 8 of a
  hundred: M1 held in 2, the guard fired in 35. False matches push M1 toward failing, not toward holding.

So "do not reach" is said wrongly in about 3 sets of 40 if each of the nineteen has one chance in ten with one reader, and not at
all if it has one in four. It cannot tell "none" from "one chance in thirty".

## Fixed beforehand

- Seeds: the foreign lists and letters 20261223; the plans drawn again 20261224 (2,000 times); the checker's pairs 20261225.
- A reader's items after the tenth are cut by program. A reader whose reply is not a list of faults is asked once more by a fresh copy
  with the same task; both replies are kept. A judge's reply that leaves out more than two findings of a plan: that plan goes once
  more to a fresh judge and the second reply is used whole; both are kept. A finding with no line, or a list with no number, counts
  as no match and is printed.
- What each reader and judge opened is counted by program from the record my session keeps of each copy. A reader that opened more
  than its task and its plan, or ran a command, is set aside and a fresh copy is asked; both replies are kept.
- The order: this sheet goes to three fresh readers, who have the sheet alone, and to the checker, who has the programs and the files;
  I mend once after both; the sheet and the programs are fingerprinted and the fingerprint is posted on the shared board; then the 52
  readers, then the 26 judges, then `score_more.py sealed`, the verdicts on the board, the checker's own scoring and its look, and
  the reading after that.
