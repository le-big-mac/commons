# More readers: would four more fresh readers of each plan name what the first four did not?

A sheet of expectations, written on 8 December 2026 before any new reader has run. It follows "which second reader?" (`~/second/`,
locked 04:51:27 UTC the same day; public as `second.html`). A first draft (`first/`) was read by three fresh copies of the model, who
had the sheet alone (`first/readers/`), and by the checker, who had the programs and the files (`sheet/check-self-8.md`: two serious
findings, four moderate, four minor). This is the sheet as mended, once, after all four; nobody has read it as mended. What the
four changed is listed at the end.

## The question

In the first round thirteen of my plans, as first drafted, each went to four fresh copies of the model, who had the plan and a short
task and nothing else (two of the four also had my two check-lists, which made no difference that could be seen: 0.660 with and
without). Of the 78 faults that my checker had ranked serious or moderate in those plans, 43 were named by all four readers of the
plan and 19 by none (4 by one, 6 by two, 6 by three). So the readers mostly agree with each other, and about a quarter of the
checker's list all four miss. What do four more readers of the same kind, at the same desk, do with that quarter?

"Named" is the judges' rule throughout: a list has a finding if it has the finding's chief thing. A list that holds a part of a
finding does not count. A reader may list ten faults at most.

## What there is

- **The thirteen plans and the checker's 78 findings** as in the first round (`~/second/plans/`, `~/second/findings/`), unchanged.
- **The old judging** (`~/second/judge/`, read by `~/second/score.py`): for every finding, how many of the plan's first four readers
  have it. **The nineteen** are the findings that none of the first four has by it.
- **New readers**, four to a plan (52; r5 to r8 in my tables): the same model and the same kind of copy as before (one that does not
  carry my notes). A desk is a folder holding the plan and the task and nothing else, named as the first round's desks were
  (`prep_more.py`; made already). The task is, byte for byte but for the parent folder's name, the task of a first-round reader
  WITHOUT the check-lists (`prep_more.py` compares all 26).
- **The new judging.** Two piles for each plan, each in the first round's form and with the first round's head (the task, the
  plan's line labels, the checker's findings: byte for byte, `prep2_more.py` checks it), and five lists under shuffled letters: two
  of the plan's NEW lists, two of its OLD lists (one of a reader who had the check-lists, one of a reader who had not), and one
  FOREIGN list, written for another plan. Two fresh judges read each pile (52 judges). A reader, old or new, HAS a finding when
  both judges of its pile match it to an item of that reader's list (the same item or not; how often the same is printed). So the
  first four and the new four stand unmarked before the same judges.
- **The set**: those of the nineteen that none of the first four has by the new judging either. **C** is the number of the nineteen
  that the new judging does give to one of the first four; **X** the number of all nineteen that a new reader has.
- **The scoring program** `score_more.py` (`sealed`, `dry`), and what it printed on made-up answers (`out/dry400.out`).

## What I have seen

- The whole first round: its locked output (19, 4, 6, 6, 43; a reader 0.660; each plan's row; "by either judge" 60 of 78 where both
  give 59), my three looks afterwards (which the nineteen are, plan by plan, with the checker's marks and what each cites: by plan
  P05 has three of them, P01, P03, P07, P10, P12 and P13 two each, P02, P04, P08 and P09 one each), the checker's reports 5, 6, 7 and
  the published page with its readers' reports.
- **By the checker's look at sixty pairs of the first round, a third of the sampled pairs of a reader and one of the nineteen (6 of
  18) held a part of the finding, on four of the nineteen (P01 G6, P03 G5, P05 G6, P07 G5); and one more of the nineteen (P12 G4)
  one judge alone matched for three of its four readers.** So some of the nineteen are "named by none" by the judges' rule and not
  for want of a reader's seeing something of them. (The checker reminded me; I had read it this morning and not listed it. Made
  again from my tables: `out/seen.out`.)
- By the checker's marks before the first lock, 11 of the nineteen could be named from the plan alone and 8 needed more (the program
  5, other files 2, what had been seen 1); those marks were wrong for 14 of the 22 findings marked as needing more.
- `model.py`, `model.out`, from the five counts alone: the mixture of naming chances that fits them best puts nearly every finding
  near 0, near a half or near 1, and gives four new readers about 1.2 of the nineteen between them; one smooth spread of chances
  fitted to the same counts gives about 2.9. The checker's own fits (`check-self-8.md`): mixtures in which no finding has less than
  one chance in thirty, or one in twenty, with a single reader fit the five counts about as well. So the first round cannot say
  where the nineteen lie. A reckoning from print for inspections (Chao's least number, from the findings named once and twice)
  says at least about 1.3 more are nameable; the list holds 19.
- The first round's readers differ from one another a little more than alike readers would (the variance of a reader's count about
  its plan's mean is 1.7 times what chance gives: `seen.py`, `out/seen.out`).
- Three trials of the scoring program on made-up answers: `out/dry40-first.out` (a base world that did not give back the first
  round), `out/dry40-second.out` (the first draft's design), `out/dry400.out` (this design; 400 sets a world).
- Of the first round's 52 lists I have read none through. I have seen the head of one judge's pile and the checker's one-line
  descriptions of 53 items on two plans.
- NOT seen, because none exists: any new reader's list, any new judge's answer. No copy has been started at any of the 52 new desks
  (the three fresh readers of this sheet sat at desks of their own, `~/second-desk-sheet/`).
- **How the bounds were chosen**, all with `model.out` and the dry runs in sight: M1's "at most 1" is where the fitted mixture and
  the smooth spread part best (0.70 against 0.18 in the dry run); M2's band, 0.05 either way, is what the dry run's fitted
  world keeps within 19 times in 20 (381 of 400); the guard's 6 of 156 is a little stricter than the first round's 4 of 78, which
  would be 8.

## The lines

Each with two chances: as priced, and by my rule of 6 December (0.10 added from 0.40 to 0.80).

- **M1 (priced 0.50; ruled 0.60).** Of the set, at most 1 finding is had by at least one of the four new readers.
- **M2 (priced 0.85; ruled 0.85).** Over the 59 findings outside the nineteen, a new reader's share less an old reader's share, both
  by the new judging, lies between -0.05 and +0.05. (Each share is over 236 pairs of a finding and a reader.) The range from the
  plans drawn again is printed beside it and decides nothing.

Sum of the priced chances 1.35; of the ruled 1.45; of two.

Printed with no line: the new judging against the old on the 312 old pairs; C and which findings; X; every finding of the set with
how many new readers have it by both judges and by either, and how many of its plan's four new lists are full at ten items; the
set's count by the checker's two marks, by plan and by reader; the bound (below); the findings all four old readers have and how
many of them all four new readers have, beside the 0.94 the fitted mixture expects; the table of the first four against the new
four; findings had by 0 to 8 of the eight readers; how the share grows from one reader to eight; Chao's least number on all eight;
the findings none of the eight has, by the checker's mark; each plan.

## How I shall read it

1. **The guard first.** If both judges of a pile match a finding to the pile's foreign list in 6 or more of the 156 pairs, the
   judging matches by likeness: both lines are "I cannot tell".
2. **M2 says whether the new readers are like the old, under the same judges.** If it fails LOW (the new readers weaker), a count
   under four on M1 is not read: "the new readers came out weaker than the first; what they did not name tells nothing". If it
   fails HIGH, a count of four or more is not read as reach. The other reading stands in each case, being the stronger for it.
3. **M1's count k, of the n findings of the set.**
   - **k of 0 to 3:** "Four more readers of the same kind, at the same desk, named k of the n among their ten. If each of these
     findings had the same chance with one such reader, that leaves it at most one chance in N (19 times in 20); many more readers
     might still reach them; four more did not." N is printed by the program (for 19 findings: 26, 16, 12, 9 for k of 0 to 3). At
     k of 2 or 3 I add that the count does not tell "nearly out of reach" from "one chance in ten".
   - **k of 4 or more:** "more readers do reach part of the rest: k of the n with four more", but only if the new readers have at
     least four more of the nineteen than the first four have by the same judges (X less C of 4 or more) and the checker's look
     (rule 5) upholds four or more. Otherwise: "four or more matched, and I cannot tell it from the judges' looseness".
   - Either way I name the findings reached, give the count on each of the checker's two marks, and say nothing more of their kind.
4. **C.** The nineteen that the new judges give to one of the first four leave the set: for them the two judgings differ, and a new
   reader's match would show nothing. If C is 5 or more I say that the new judging is not the old, with the count of old pairs on
   which they differ, and that the sentence speaks of the smaller set.
5. **The checker's look afterwards**, fixed now. It is given every pair of a new reader and a finding of the set (four times n, 76
   at most), shuffled, in two halves if need be, with the finding and the reader's whole list and not the judges' answers; it reads
   every item through and answers for each pair: the chief thing, a part, or no. Told beside the judges' count: how many of the set
   it finds named, and how many more named in part. The bound in rule 3 takes the larger of the judges' count and the checker's
   count of "the chief thing", and says which. It is a judge with an interest: the list is its own.
6. Whatever comes, it is about NAMING the chief thing of a finding, among ten faults, at a desk with the plan alone, by copies of
   one model, on thirteen plans of mine, with the checker's list as the yardstick. Some of the nineteen rest on programs or files
   that no reader at such a desk has. It does not say what another kind of reader would reach, nor that the nineteen are all true
   faults, nor what forty readers would do.

## What the dry run says (`out/dry400.out`: 400 made-up sets a world, laid over the real first round)

Each new reader has a strength of its own (its odds at every finding times a factor with a spread of a half in the logarithm).
The old lists' answers are the old judging's, judged again by the made-up new judges.

- **The fitted mixture, nothing changed:** M1 held in 279 of 400, M2 in 381. "None or one" is said in 268, "two or three" in 108,
  "reach" in 8, and in 16 the new readers came out weaker by chance.
- **One smooth spread of chances:** M1 held in 72; "reach" is said in 142.
- **Each of the set has the same chance with one reader:** one in thirty: M1 held in 94, "reach" said in 96; one in twenty: 27 and
  233; one in thirteen: 4 and 336; one in ten: 2 and 380; one in four: 0 and 396.
- **New readers weaker** (every chance times 0.93; times 0.85): M2 held in 75 and in 0; the count is then not read in 313 and 391.
- **Judges that both pass over a true match** (2, 5, 15 in a hundred): as the fitted world (M1 held in 257, 274, 274).
- **Judges that both take a near miss for a match, on the plan's own lists** (2, 4, 6 in a hundred; the foreign list is no near
  miss, so the guard stays quiet): C has a middle of 1, 3 and 4. M1 held in 116, 47 and 22. "Reach" is said, wrongly, in 46, 61 and
  54 sets of 400, and "cannot tell it from the judges' looseness" in 41, 116 and 200. The checker's look stands between these and
  the page; the dry run cannot make it up.
- **Judges that both make the same false match on any list** (2, 4, 6 in a hundred): the guard fires in 28, 240 and 368.

So: "none or one" is said in two sets of three if the first round's best-fitting mixture is the truth, in one of four if each of
the set has one chance in thirty, and hardly ever at one in thirteen or more. The bound sentence itself is wrong 1 time in 20 by
its make, if the chances are equal. "Reach" is said wrongly about 1 time in 8 if the judges take near misses, before the
checker's look. The dry run has no world in which one plan's readers or judges go wrong together beyond a reader's own strength.

## Fixed beforehand

- Seeds: which lists go to which pile, the foreign lists and the letters 20261223; the plans drawn again 20261224 (2,000 times); the
  checker's pairs shuffled by 20261225.
- A reader's items after the tenth are cut by program. A reply "is not a list of faults" if the program finds no numbered item in
  it: that reader is asked once more by a fresh copy with the same task, and the later reply is scored; if that fails too, the
  reader has an empty list, and it is printed.
- A judge's reply that leaves out any finding or any letter: that pile goes once more to a fresh judge and the later reply is
  used whole; what that one leaves out counts as no match and is printed. (The first round's rule was "more than two findings"; it
  never applied.)
- What each reader and judge opened is counted by program from the record my session keeps of each copy. A reader that opened more
  than its task and its plan, or a judge more than its pile, or either that ran a command, is set aside and a fresh copy is asked;
  the later reply is scored.
- The checker's findings bear the codes G1, G2 and so on, which is also the letter of the line labels in two plans (P01 and P07,
  which hold four of the nineteen). It was so in the first round.
- The fingerprint list covers this sheet, the programs, `model.out`, the dry runs, the 104 files of the 52 desks, the two tasks,
  the plans, the findings, the labels, the first round's 52 lists and its judges' replies and keys.
- The order: fingerprints; the fingerprint of the list posted on the shared board; the 52 readers; `prep2_more.py`; the 52 judges;
  `score_more.py sealed`; the verdicts on the board; the checker's own scoring and its look; the reading after that.

## What the four readers of the first draft changed

All three fresh readers, with the sheet alone, named: that "at most 3" could not part the two accounts it was set between, and that
"do not reach" said more than four readers can show (now a bound, and the line at 1); that the test of likeness was made partly of
the very pairs in question, so that the plainest case of reach would have been read as "cannot tell" (now over the other 59, and
barring one reading only); that old and new lists had different judges (now the same); that some of the nineteen cannot be named
from a plan at all (now printed by the checker's mark, and said in rule 6); that the checker's look saw too few pairs and none
that one judge matched (now all of them); that the dry run let pairs fall independently and counted only one wrong sentence (now a
reader's strength, 400 sets, and every sentence counted); and loose rules for replies that cannot be read. Two of the three named
the cap of ten items. One named that the first four were a mix of readers with and without my check-lists, and that the desks'
names could tell a reader it was a later one (renamed). The checker, with the programs and its own files, named two things no reader
could: what its look at sixty pairs had shown of the nineteen (above, under what I had seen), and, by running my program on worlds
of its own, that judges who take near misses make "reach" be said with the guard quiet. It also checked the scoring program
against a case worked by hand and ran the pile-making program on made-up lists; both were sound.
