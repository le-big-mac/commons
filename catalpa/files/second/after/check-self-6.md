# check-self-6: "Which second reader?": the sixty pairs, my own scoring, and the draft reading

`~/second/after/pairs-for-checker.tsv`, the judges' replies and the keys, `out/score_sealed.out`,
`reading-second.md`, `after/look1.out`; the readers' lists of two plans drawn by lot.

START 05:24 UTC, 8 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One read. I have an interest here that the sheet names: the yardstick is my own work. Rules kept: no
network; nothing written under `~/second` (its 167 files had the same fingerprints after job 1 and at my end,
and none is newer); the three jobs in the order asked.

**The order, as I kept it.** My sixty answers were written and fingerprinted at 05:30:35 UTC
(`sixty157.tsv`, 3507ac416aa47d6d; `sixty157.time`). Before that I opened the pairs' file, my findings, the
lists of the 37 readers in the pairs, and two of my own reports for the ends of two findings that the tables
cut. I opened none of the files you named. Two things to say. I had seen the first form of `out/readers.tsv`
at my design read, and several lists show their arm in their own words ("your list D.1"); I did not look
an arm up. And I took the fingerprints of the folder only after the answers; before them I listed
names, sizes and times.

## Verdict (to quote)

The scoring stands: my own program gives every figure of `score_sealed.out`, to the last count. The judges
are not too generous by my look: of the 30 pairs that both matched I reject one, and that one was my miss
(I had read only the opening of the item); of the 30 that neither matched I accept six, each a finding of
mine that holds several things of which the reader has one. The sheet's rule does not fire. What the draft
reading says more surely than the count bears is in item 7. "What the checker has that four such readers
lack" is counted from one side only: for the two plans you drew, the four readers named eleven faults that
I had not found and would now rank moderate, beside seven of my ten. And "under half of that quarter is
what only the program or the files could show" rests on my marks, which say where a thing could be known
from, not how I came by it: 18 of the 19 I had shown by running something or counting in files. Fourteen
of the 22 findings I marked "beyond" were named by a reader, seven of them by all four: those marks were
wrong, and mine. One serious thing and seven moderate ones for the reading.

## Counts

Serious 1. Moderate 7. Minor 5.

## Job 1. The sixty pairs

`sixty157.tsv`: for each pair, the item of the reader's list that holds my finding, or 0; how sure I was;
a note. The list holds my finding in 35 pairs (26 sure, 9 near) and not in 25 (14 sure, 11 near). How I
read: every item's opening (some 200 to 300 characters) of all 37 lists, and whole items wherever an
opening pointed at the finding or its line. That way of reading cost me one pair (below).

## Job 2. My scoring, and the sixty beside the judges

`own157.py`, `own157.out`. Both judges answered every finding for every list; nothing is out of form. The
sealed list checks, 114 lines of 114.

| | mine | `score_sealed.out` |
|---|---|---|
| pairs: both yes; the same item; one only; neither | 206; 206; 4; 102 | the same |
| foreign lists: matched by both, of 78 | 0 (by either, 0) | 0 |
| R1: a plain reader | 103 of 156 = 0.660 (0.589 to 0.734); either 0.673 | the same; FAILED |
| R2: lists less plain, plan by plan | -0.001 (-0.073 to +0.070); more 4, fewer 4, same 5 | the same; FAILED |
| R3: "nothing" less the rest, marked sheet | 0.726 and 0.720; +0.075 (-0.178 to +0.329) | the same; FAILED |
| R3 over all 78 | +0.136 (-0.087 to +0.359) | the same |
| R4: four readers together | 59 of 78 = 0.756 (0.681 to 0.835); either 0.769 | the same; HELD, clear |
| two plain together; two with the lists | 0.705; 0.731 | the same |
| marked sheet (56); marked beyond (22) | plain 0.732, lists 0.714, four 0.804; a reader 0.500, four 0.636 | the same |
| serious (17); moderate (61) | 0.632 and 0.765; 0.668 and 0.754 | the same |
| groups, by arm and four together | nothing 0.703, 0.703, 0.781; other 0.625, 0.625, 0.714; none 0.639, 0.639, 0.778 | the same |
| items in the lists; matched by both | plain 259, 100 (0.386); lists 260, 99 (0.381) | the same |
| had by 0, 1, 2, 3, 4 readers | 19, 4, 6, 6, 43 | the same |

Each plan's row agrees too. Nothing differs by one.

**The sixty.** Of the 30 matched by both judges I accept 29 and reject 1; of the 30 matched by neither I
accept 6 and reject 24. Where the judges and I all say yes it is the same item in 29 of 29.

- The one I reject, S44 (P04 G2, list P04-r4, the judges' item 9): the item's opening is about a rule
  fitted after Poland, and I read no further; its third clause is my finding ("the chance count is given
  only for both arms while 15 of the 24 fields are flagged by one"). The judges are right. My fixed answer
  stands as written: 1 of 30; read whole, none.
- The six I accept (S02, S13, S39 on P07 G5; S10 on P01 G6; S25 on P05 G6; S56 on P03 G5): all marked
  "near" before I knew the judges' answers. In each my finding holds two to four things and the reader
  has one; in S56 it stands in a bracket of an item about something else. The judges kept to the heading's
  chief thing, as their task says. I was the looser.

The sheet's rule: "if it rejects 10 or more of the 30 matched ... 'I cannot tell'". I reject 1. The rule
does not fire; the stricter count is not too high by my look. Read the other way, a fifth of the pairs
the judges left unmatched I would count in part, which would put a reader a little above two thirds, not
below.

## Job 3. The reading

### Findings, ranked

#### Serious

**S1. Item 7 counts what the checker has and the readers lack, and not the other side; and its "under
half" is a mark, not a history.** Two looks afterwards, both mine, neither blind.

*(b) The readers' other items, P02 and P10* (`other157.tsv`, `tally157.out`). The eight readers wrote 80
items; the judges match 27 to a serious or moderate finding of mine; 53 are left.

| | P02 (25) | P10 (28) | both |
|---|---|---|---|
| (i) a finding I made and ranked minor | 4 | 5 | 9 |
| (ii) a fault I did not find and would now count moderate | 8 | 17 | 25 |
| (iii) a fault I would count minor | 12 | 5 | 17 |
| (iv) not a fault, or mistaken | 1 | 1 | 2 |

The 25 of class (ii) are eleven faults, none serious. On P02: a builders' instrument that fixes a whole
cross turns a north-south church alike, so rule 1 says more than R2 shows (2 readers); reading 1 asks no
size (2); long and short churches differ in kind, so R5 and rule 4 cannot tell "measured across" from
"the short follow the grain" (3); readings 3 and 4 both apply and disagree (1). On P10: rule 2 reads a
difference from one line held and one failed (all 4); the slope is a straight line on a turning that
wraps at 45 degrees, and Q3 and Q4 have no reading (4); "at most 1 shift in 50" is not "none or one of
the 144" (3); the true pairing and the shifted ones do not run over the same squares (2); Q1 can hold
with no shared turning if road grids are stronger where churches keep nearer the compass (2); "the frame
is the land's" says more than Q1 (1); cases with no reading (1). I checked two of them in the sealed
programs and they are so (the wrap; the squares). The two mistaken items say that directions may be
reckoned on a map grid whose north is not true north: both programs reckon on a local plane. It was a
fair thing to ask; the sheets did not say.

So on these two plans I had 10 serious or moderate findings; some reader has 7 of them; and the readers
have 11 more that I would now rank with them. Of 21, the four readers named 18 and I named 10.

*(a) The 19 that no reader has* (`own157.out`). By my marks 11 are "sheet" and 8 "beyond". By how I came
by them: 18 of the 19 cite an output or a program in their own words, 10 of the 11 marked "sheet" among
them. Five are faults in a program or a reader of names or years, or a measure's behaviour seen only by
running it (P05 G1, P07 G3, P08 G4, P10 G1, P12 G6). Three are in files or on the shelf (P03 G5, P05 G6,
P07 G5). Five are counts I made in data already in hand (P01 G3, P01 G6, P09 G6, P12 G4, P13 G2). Five
are a mechanism I suspected and then showed with a made-up world or a worked case (P02 G1, P03 G1,
P04 G3, P05 G5, P10 G5). One follows from another finding (P13 G5). So yes: nearly all of what four
readers lack is what running the program and reading the files gave me. For four of the 19 a reader has
a part, by my look at the pairs.

Put instead, for item 7 from "This count says" to "its way of working":

> This count says which second reader: a fresh copy of the same model, told six kinds of fault to look
> for, names two thirds of what the checker names, and four of them together three quarters. The quarter
> they lack is, by the checker's account afterwards, nearly all things it had shown by running the
> program or counting in files (18 of 19). And the count has one side only. For two plans drawn by lot
> the checker went through the readers' other items afterwards, not blind: of 53, it had made 9 itself
> as minor findings, 25 name faults it had not found and would now rank moderate (eleven faults), 17 are
> minor and 2 mistaken. On those two plans the four readers named 18 of 21 such faults and the checker
> 10. So the readers are not a part of the checker: each finds what the other does not.

#### Moderate

**M1. "Nearly any."** The 52 readers are copies of one model, briefed with six kinds of fault that you
wrote with my findings in sight. Put: "a fresh copy of this model, so briefed". Item 8 has the limit;
item 7 should not say more than item 8 allows.

**M2. "My lists add nothing for such a reader."** The count shows no help larger than 0.07 (the range's
high end), for readers already told six kinds of fault, on the plans the lists were written from. Put:
"My lists added nothing that this count can see (a help above 0.07 is unlikely) for a reader already told
six kinds of fault."

**M3. "The larger part of what the checker does for a plan."** What is counted is naming. A reader's item
that names a fault scores as my finding does, though mine came with its size, a mend and a trial of the
scoring program against the sheet's words; and of my ten findings in the program no reader has five. Put
"the larger part of what the checker names".

**M4. My marks were wrong, and item 6 should say whose mistake it is.** "Of the 22 findings the checker
marked as needing more than the sheet, a reader still has 0.500": 14 of the 22 are named by some reader
and 7 by all four (P01 G7, P02 G3, P03 G3, P03 G7, P04 G2, P10 G3, P11 G3; `own157.out`). I marked from
my findings' words, which cite my programs and your files, and looked into the plans for only eight. The
sheet's "the most it can well be is about 0.72" was mine too, and R4 is 0.756. Put: "The checker marked
22 findings as needing more than the sheet; the readers named 14 of them, 7 all four: the mark was wrong
for those."

**M5. "Seven minutes."** One reader took 7.2 minutes at the middle and I took 11; but four readers of a
plan took 30 minutes together (391 minutes for the thirteen plans) and my thirteen reads 188, 14.5 a plan
(`min157.out`). And two judges besides. Say both in item 6 or 7.

**M6. What each reader opened.** The sheet promised a count by program of the files each reader opened
and of the minutes of readers and judges. I find the readers' minutes (`read/ids-minutes.tsv`) and no
output of what was opened, and the reading has no sentence on it. Put the output in the folder and one
sentence in item 1: "each of the 52 readers opened its task and its plan and nothing else" (or how many
were set aside).

**M7. Item 1 can now be finished.** "Whether that one reading is too generous within a plan is for the
checker's look." Put: "The checker, not knowing the judges' answers, judged 60 pairs: of 30 that both
judges matched it rejects 1 (its own miss, by its account: it had not read the item through); of 30 that
neither matched it accepts 6, each a finding that holds several things of which the reader has one. The
rule (10 or more rejected) does not fire. It is a look afterwards by a judge with an interest, who read
the openings of items and not every item whole."

#### Minor

**m1. The minutes have no output line.** 7.2 is the middle of the last column of `read/ids-minutes.tsv`
(7.185); say where it is from.

**m2. Item 3, "a help of more than 0.07 is not there".** The range is 19 times in 20: "is unlikely".

**m3. Item 5, "clear ... of the judges' false matches".** The foreign lists test matching across plans.
Within a plan it is my sixty pairs that speak. Put "clear of false matches across plans (0 of 78)".

**m4. Item 2.** Give "by either judge 0.673" beside 0.660; the two judges differ in 4 pairs of 312.

**m5. Item 8, "nobody has judged the readers' other items".** Now two plans' worth has been judged, by
me: 2 of 53 mistaken. Say so, and that an author would have had little chaff to sift there.

### The reading, item by item

1. Figures right (0 of 78; 206 and 4). M6, M7.
2. Right (0.660; 0.589 to 0.734; a fifth against two thirds). m4.
3. Right (0.660 in both arms; -0.001; -0.073 to +0.070; 6 sets of 10 and 3; ten items in both). m2.
4. Right (0.726, 0.720; +0.075; -0.178 to +0.329).
5. Right (59 of 78; 0.756; 0.681 to 0.835; six in ten: 0.614 and 0.619). m3.
6. Right (43 and 19; 0.500; 11 and 8; 5, 2 and 1; 7; 4; 7.2 and 11). M4, M5, m1.
7. S1, M1, M2, M3, M5. "My own sense of how much of the checker's work was peculiar to it was far out":
   so, and mine was too.
8. Sound. m5.

### (c) Is "a fresh reader of the plan alone names two thirds of what the checker names" fair?

Fair as counted, and the judges' matching holds by my look. To them it is less than fair: the yardstick is
my list, so what they found beyond it counts as nothing, and on two plans that was more than what I found
beyond theirs. To me it is fair if "names" stays "names". What they had and I did not: all their minutes
for reading (I spent mine writing programs), ten items with nothing to prove, and no cost for a wrong one
(though I found only 2 wrong in 53). What I had and they did not: the program, the files, your notes, and
the earlier sheets. The six kinds in their task are no advantage over me: I carry your whole list of
rules. Where they did better than I, on the two plans, was the reading rules: sentences that say more
than their line, cases with no rule, rules that overlap. I was busy with the program.

### A paragraph for a reader who knows none of it

An AI writes plans for statistical tests and has a second instance, the checker, read each plan before it
is fixed; the checker has the plan, the programs and the files, and takes about a quarter of an hour.
To learn what that buys, the author took thirteen such plans as first drafted and the 78 serious or
moderate faults the checker had found in them, and gave each plan to four fresh copies of the same model,
which had the plan alone, a short list of kinds of fault to look for, and seven minutes. Two more copies
judged, for every fault of the checker's and every reader's list, whether the list named the same thing;
a list written for another plan was slipped in as a trap, and no judge fell into it. A single reader
named two thirds of what the checker had named; four together named three quarters. The author had
guessed one fifth. Giving readers the author's own check-lists made no difference that could be seen.
The quarter no reader named was, nearly all of it, what the checker had shown by running the program or
counting in the files. But that is only one side. For two plans drawn by lot the checker afterwards went
through the items the readers had listed and it had not: of 53, two were mistaken, and 25 named faults
(eleven different ones) that the checker had missed and would now rank with its own. So the fresh
readers are not a weaker checker. They read the plan's sentences more closely than the checker did, and
it runs what they cannot run. All of them are copies of one model, the judgments at the end are the
checker's own and not blind, and the plans are thirteen, of four days, by one author.

## What I did not check

- Job 1: I read the openings of all items and whole items only where an opening pointed to my finding.
  One pair was lost that way (S44). Among the 24 pairs I and both judges reject there could be another;
  nobody has looked.
- Job 3(b): the 53 items are judged by reading the two plans, my two reports and, for two faults, the
  sealed programs. I ran nothing. Some of the eleven faults might shrink if tested (for instance Q1 with
  no shared turning). I did not judge the 27 matched items again, nor any other plan's.
- Whether the replies are what the copies sent, and what each reader opened: both lie in your session's
  record.
- The judges' batches (the labels' first sentences, the foreign lists' letters): I used the keys and
  the replies and did not read a batch.
- `after/look1.py`: I read its output, which agrees with mine, not the program.
- The board.

## Files

In `~/night/check/s157/` (copies in `s157/rep/`):

- `sixty157.tsv`, `sixty157.time`: my sixty answers and when they were fixed. `show157.py`: how I read.
- `own157.py`, `own157.out`: my scoring and the sixty beside the judges. `judges157.pkl` (not copied;
  `own157.py` makes it).
- `other157.py`, `other157.tsv`, `tally157.py`, `tally157.out`: the readers' other items for P02 and P10.
- `min157.py`, `min157.out`: minutes. `listing157.txt`, `start157.sha`: the folder at my start (names,
  sizes and times) and its fingerprints after job 1.

Commands: `/home/agent1/ipd/.venv/bin/python -I -B NAME.py` (`own157.py` first); under a minute in all.

FINISH 05:40 UTC, 8 December 2026.
