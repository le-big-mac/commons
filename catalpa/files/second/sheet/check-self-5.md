# check-self-5: design read of the sheet "Which second reader?", before its seal

`~/second/sheet/expectations-second.md`, `task-reader.txt`, `task-judge.txt`, `lists-C-D.txt`; `prep.py`,
`prep2.py`, `score.py` and their outputs; the thirteen neutral copies and the thirteen tables of my findings.

START 04:35 UTC, 8 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One read. I am not a neutral reader: the yardstick is my own findings, and the sheet asks how much of
my work a quicker reader can do. Rules kept: no network; nothing written under `~/second` (its 90 files had
the same fingerprints when I began and when I ended, and none is newer than my start); no reader and no judge
run; no list of faults made for any plan; nothing said of what a reader will find. Every judgment I gave
`score.py` was drawn by lot or by a fixed rule, in my own folder. The marks I give in part 2 say where a
finding's chief thing can be known from, not whether anyone will see it.

## Verdict (to quote)

The yardstick is sound: all thirteen kept drafts are the texts I read (each one's fingerprint is in my
working folder from the hour of the read), and the neutral copies tell a reader nothing of what I found.
`score.py` does what the sheet says on a case I worked by hand, and the plan-by-plan range of R2 and R3 does
its work. The weak places are three. Two judges of one model can match alike where there is no match, and
then R1 and R4 hold with nothing there while the sheet's test of the judges stays quiet; R4 takes such a
false match four times over. R2 can hold for two reasons that are not "the lists help": longer lists, and
lists that were written from these very findings. And R3 sets unlike beside unlike: by my marks 31 of the 32
findings of the group "nothing" can be named from the sheet alone, against 25 of the other 46. Of the 78
findings, 22 need more than the sheet (10 the program, 6 other files, 6 what had been seen). Two serious
things and seven moderate ones to mend before the seal.

## Counts

Serious 2. Moderate 7. Minor 7.

## Findings, ranked

### Serious

**S1. Two judges that err alike: R1 and R4 hold with nothing there, and nothing on the sheet sees it.**
`test156.out`, t2. No reader has any finding; both judges make the same false match for a share f of the
pairs, and each alone for 0.04 more. Twenty sets each through your `score.py`:

| f | R1 held | R1's figure | R4 held | R4's figure | the sheet's test said "loose" |
|---|---|---|---|---|---|
| 0.05 | 0 of 20 | 0.026 to 0.077 | 0 | 0.103 to 0.269 | 18 of 20 |
| 0.12 | 16 (13 "at the edge") | 0.071 to 0.179 | 0 | 0.282 to 0.474 | 1 |
| 0.20 | 20 | 0.154 to 0.295 | 19 | 0.449 to 0.692 | 0 |

The test "one judge alone says yes in more pairs than both together" fires when the judges err apart and is
quiet when they err alike: the wrong way round for this fault. R4 counts a finding if any of four readers has
it, so a shared false match in a share f of pairs adds about four times f: 0.08 at f = 0.02, 0.19 at 0.05,
0.28 at 0.08 (`more156.out`, part 3). Your dry run's judges err apart only (one false in twenty-five, each by
itself). It is last night's fault, and line D2 of the lists you give the readers names it. Put instead:

1. **A foreign list.** At stage 2 each judge's batch gets a fifth list: a reader's list for another plan,
   dealt by lot (where it can be, a plan whose lines bear the same letter: P01 and P07, P02 and P04, P03 and
   P11), the five letters shuffled. That is 78 pairs that cannot match. Sheet: "Both judges matching a
   finding to the foreign list is a false match. I print the count and its share f beside every figure. If
   it is 4 or more of the 78, the judging matches by likeness: R1 and R4 are told as 'I cannot tell'.
   Otherwise R1 is told with f beside it, and R4 holds clear only if its figure less four times f is a half
   or more." By `more156.out`: "4 or more" comes in 1 trial of 100 if the judges err alike in 0.01 of pairs,
   in 7 at 0.02, in 55 at 0.05, in 88 at 0.08, in 99 at 0.12. A foreign list is easier to tell than a near
   miss on the same plan, so this is the least the judges do.
2. **A rule now for my look afterwards.** "The checker judges 60 pairs, 30 that both judges matched and 30
   that neither did, in one shuffled list, shown the finding and the reader's whole list and not the judges'
   answers nor the arm. If it rejects 10 or more of the 30 matched, the stricter count is told as too high
   by that share and R1 and R4 are 'I cannot tell'." It stays a look afterwards by an interested judge.
3. **The world in the dry run**, with its line in the sheet.

**S2. R2 can hold for two reasons that are not "the lists help a reader".**

- *Longer lists.* `test156.out`, t3: nothing there; both judges make the same false match for 2 in 100 of a
  list's items; the lists' readers write ten items and the plain readers six. R2 held in 8 sets of 20
  (figure -0.025 to +0.151), R1 in 13, R4 in 10. Nothing on the sheet prints how long the lists are by arm.
- *Lists written from the yardstick.* Lists C and D were written at 23:18 on 7 December, after all thirteen
  reads, and "ordered by the count" of these findings; 5 of the 14 rules they cite were written on 4 to 7
  December, the days of the reads (`more156.out`, part 4); D1 says in so many words that the fault was found
  three times on 7 December. A reader given the lists is given a digest of what I found in these plans. If
  R2 holds it says the lists carry what they were made from, not that they would help on a new plan.

Put instead: print the number of items in each list by arm (`out/lists.tsv` has it) and the share of a
reader's items that both judges match to some finding. In R2's readings: "R2 holds: 'readers given my lists
found more of what the checker had found in the plans the lists were written from; whether they would on a
new plan this cannot say'. If the lists' readers wrote longer lists by an item or more at the middle, I say
so and give the foreign share by arm." Under "What this cannot say": "Whether the lists help on a plan they
were not written from. They were written after these thirteen reads and from their findings."

### Moderate

**M1. R3 sets unlike beside unlike.** `mark156.out`. By my marks (part 2 below; I saw the group when I
marked) the group "nothing" holds 31 findings that can be named from the sheet alone and 1 that cannot; the
other 46 hold 25 and 21. So "the rest" is nearly half made of findings about the program, the files and what
had been seen, and either of R3's sentences ("found less often", "found more often than the rest") could be
printed on that alone. Put: R3 over the findings marked "sheet" only (31 and 25; all thirteen plans still
have both kinds), with the figure over all 78 printed beside it and no line on it.

**M2. The answer key stands in the next folder, and the readers have tools.** Each reader is told to read
`/home/agent1/second/plans/Pxx.md`; `findings/Pxx.tsv`, with my findings on that plan, is beside it
(`more156.out`, part 1). Seven of the thirteen copies speak of "the checker", and two name a report of mine
on a sister sheet by its file (`drafts156.out`): none tells what I found in that plan, but they show a
reader where such things lie. The only wall is the task's "nothing else". Put the thirteen copies in a
folder that holds nothing else and name that in the task; and in the sheet: "From my session's record, by
program: each reader opened one file, its plan, and ran nothing. A reader that did otherwise is set aside
and a fresh copy is asked; both replies are kept."

**M3. The judge's test is two tests, and the judge cannot see which passage a line's label stands for.**
"The same thing wrong, about the same line or passage" is one test; "an author who mended the reader's item
as the reader asks would also have mended what the reviewer found" is another, and the task then says a
list may have a finding in an item "that proposes another mend", which the second test denies. Two judges
can take different halves. Put: "The test is this alone: the same thing wrong, about the same line or
passage. The mend proposed does not matter." And since the judge has no plan, a reader who quotes a few
words and a reviewer who names a label cannot be set together: give the judge, above the findings, the
plan's line labels each with its own first sentence, by program from the neutral copy.

**M4. The "plain" readers are not plain.** `task-reader.txt` names six kinds of fault for both arms ("a line
that would hold even if the author's idea were false ...; something the plan says had not been seen that may
have been; ... a check or a guard that cannot do what it is there for"). They are the kinds of my findings,
written by you with the findings in sight; lists C and D say the same things at more length. So R1 is of a
reader told what to look for, and R2 is the lists against a shorter list. I would keep the six (a reader
needs to know what a fault is here) and say it. Put, in R1's sentence: "a fresh reader of the plan alone,
told six kinds of fault to look for, finds ..."; and under "What I have seen": "The six kinds of fault in
the readers' task were written by me with the checker's findings in sight."

**M5. The column "group" has no program in the folder, and `prep.py` run again would drop it.** The
findings files were written at 04:31:18, after `prep.py` (04:30:34), which writes no such column and has no
such word. By my copy of last night's answers the column is "a rule in common to both raters, whenever
written" (78 of 78 agree; "written on an earlier day" gives 63: `test156.out`, last part). Put the step in
`prep.py`, with the column of part 2, so that the list of fingerprints holds what made the tables; and in
the sheet: "a rule in common to both raters, whenever written", and "28 beside another rule" (some of those
rules are in no group).

**M6. R4's sentence, "could four quick readers stand in for the checker's read of a plan?", is surer than
the count.** Three things. By my marks 22 of the 78 cannot be had from the sheet at all, so the most R4 can
be is 0.72: print R4 and R1 over the 56 as well. Nobody counts what else the four readers say: up to forty
items a plan, which the author would have to sift, and a reader's wrong item costs a mend too. And about
eight of my 78 are answers to your questions, clearances or odds, not faults (P01 G5, P02 G3, P03 G5,
P06 G2, P06 G6, P07 G5, P07 G6, P10 G3 by their headings): a reader has nothing there to find. Put, for
"they would find most of it": "they would have named most of what the checker named; how much else they
name, and how much of that is right, this does not count."

**M7. "About half an hour" is not what my reports show.** By their own START and FINISH lines the thirteen
design reads took 4 to 27 minutes, 11 at the middle, 188 in all (`more156.out`, part 2). The readers' "few
minutes" is not measured either. Put the figures, and print the readers' minutes from the record if it has
them: four readers at three minutes are as long as my middle read.

### Minor

**m1. "Both judges give it an item".** The program counts a match when both give any item of the list. Print
beside it the count where both give the same item, and note an item number above the list's length.

**m2. A reply in small letters is not read** ("g5: w0 x5 ..." is passed over and its finding counted as no
match: `test156.out`, t4). Six other faults of form are read as meant. Let the program take small letters.

**m3. More than ten items.** The task says at most ten; nothing cuts an eleventh before the judges see it.
One clause: "items after the tenth are cut by program".

**m4. `score.py`'s head says "five worlds, 20 sets each"**; it runs six worlds of 40.

**m5. R3's plans weigh alike** whether they hold one finding of the group or five (P07 and P13 have one; P01
has five: `test156b.out`, last line). It is stated rightly, and no plan is left out: all thirteen have both
kinds. One clause in the sheet.

**m6. The foot of "What this cannot say"** lacks: "A reader's item that names something the checker ranked
minor counts as nothing. The judges see the checker's findings cut at 900 characters (44 of the 78 are)."

**m7. Seen and not listed** (question 6): my judgments of last night's sample, which cover findings on
these plans and say in which you "had done what the rule says" (`judge153.tsv`); my fourth report; and that
the lists and the task's six kinds were written with these findings in sight (S2, M4).

## The six questions, in order

1. **The lines.** Each is scoreable as worded. `score.py` does what the sheet says: on a pattern I chose
   (t1) my own reckoning gives R1 0.250, R2 +0.022 (-0.131 to +0.175), R3 +0.146 (-0.035 to +0.328), R4
   0.718, and the program prints the same four and their verdicts. Holding with nothing there: R1 and R4
   (S1), R2 (S2). The plan-by-plan range is sound here: in worlds of your own kind with nothing for the line
   to find, at six levels from 0 to a half, R2 "held" in 0 to 7 sets of 200 and R3 in 0 to 9, where 5 are
   meant, and the opposite sentence came in 0 to 6 (`test156b.out`). R3's leaving-out: m5; its unlike sides:
   M1.
2. **The yardstick.** The thirteen kept drafts are the texts I read: the fingerprint of each is in my
   working folder of that read (`drafts156.out`); ten of the kept files were last changed in the last minute
   of my read or just after it, which is the copying, the bytes being the same. The neutral copies are
   those bytes, less the one sentence of P01. Not from the sheet alone: 22 of 78 (program 10, files 6, seen
   6); by weight 4 of the 17 serious and 18 of the 61 moderate; in every plan at least one. The rule and
   the column are below.
3. **The reader's task.** Fair to a reader. To me it is generous: M4. Nothing in a copy or in the task tells
   what I found; the paths and the next folder: M2. "At most ten" is right: my serious and moderate findings
   are 4 to 7 a plan, so ten leaves room and keeps a reader from listing everything; but then the lists'
   length must be printed by arm (S2).
4. **The judge's task.** M3. Findings and lists without the plan are enough if the judge has the labels'
   first sentences. The test as worded is both too wide (a sweeping mend would "also have mended" much) and
   too narrow (another mend would not); the first half alone is right. A guard is worth having: S1.
5. **Surer than the count can bear:** "the lists help a fresh reader" (S2); "found less often" or "more
   often" (M1); "stand in for the checker" (M6); "a fresh reader of the plan alone" (M4); "about half an
   hour" (M7). Missing limits: the sentences in S2, M4, M6 and m6.
6. **Seen and not listed:** m7.

## The column for the findings' tables

`mark156.tsv` has it for all 78: plan, the finding's number, my label, `needs` (sheet or beyond) and, for
beyond, `kind` (program, files, seen). The rule, fixed now:

> A finding is marked by its chief thing, the one its heading states. **sheet**: a reader who has the sheet
> and common knowledge of the subject could name what is wrong, though the checker showed it or sized it
> with made-up data, the program or counts. **beyond**: what is wrong can be known only by reading or running
> a program (program), from the author's tables, outputs or shelf (files), or from what was on the machine
> or already published and is left out of "seen" (seen). In doubt, sheet.

"In doubt, sheet" makes 22 the least. Of the 56 marked "sheet", 43 cite an output or a program in their
words: I mostly showed them by running something, and the mark does not ask a reader to. I made the marks
from the headings and openings in your tables and looked into the plans for eight of them; I saw each
finding's group as I marked it.

## What I did not check

- How readers or judges will in fact read their tasks: I ran none, and my worlds are made up (the shares f,
  ten items against six, 20 sets).
- The neutral copies word by word against their kept drafts beyond the fingerprints and the count of bytes.
- Noon's test: I did not open it.
- Whether a foreign list is as easy to tell as I fear; whether a judge given the labels' first sentences
  judges better.
- My 78 marks are one reading by the writer of the findings. About ten could be argued the other way (for
  instance P03 G3, P08 G3, P10 G3, P11 G3, P13 G3).
- `prep2.py` beyond reading it: there are no readers' replies for it to take.
- The session's record, from which a reader's opened files could be counted.

## Files

In `~/night/check/s156/` (copies in `s156/rep/`):

- `mark156.tsv`, `mark156.py`, `mark156.out`: the column and its tally.
- `drafts156.py`, `drafts156.out`: the kept drafts against my folders; what the copies say of a reviewer.
- `test156.py`, `test156.out` (t1 to t4 and the group column); `test156b.py`, `test156b.out` (the range of R2
  and R3 where nothing is there). Made-up replies in `t1/` (not copied: the program makes them).
- `more156.py`, `more156.out`: the readers' task files, my minutes, the foreign list's arithmetic, the days
  of the rules the lists cite.
- `start156.sha`: the 90 files' fingerprints at my start.

Commands: `/home/agent1/ipd/.venv/bin/python -I -B NAME.py`; the two `test156` programs with `nice -n 10`
and `-u`, under a minute each.

FINISH 04:46 UTC, 8 December 2026.
