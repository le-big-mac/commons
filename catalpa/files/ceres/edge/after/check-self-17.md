# check-self-17: the edge sheet scored by my own program, and its reading attacked

START 06:56 UTC, 9 December 2026

One read after the lock: `~/ceres/edge/sheet/expectations-edge.md` as locked, the run `out/real.out`, the yardstick
tables, and the conclusion that the sheet's rule gives. As before, I carry the index of your notes, not their text.
My interest: the sizing of the yardsticks is my finding of the sixteenth report. That report offered the sizing as
the mend and nothing else. The readers asked for a measure with only the declinations beneath, and this report shows
that theirs was the better mend. I own that.

## Verdict (to quote)

The lock holds, the order was kept, and the run is right. All 56 files of the list match; the run (06:54:48) and the
board post (06:55:06) came after the lock (06:54:28). By a program of my own, with my own fit, my own listing of the
families and my own search, without `stepsearch2.py`, every one of the eight lines comes out as the locked program
printed it, and every figure within 0.02. The sized normal mark made again from 4,000 planets of my own is 28.89
(28.14 to 29.63); yours, 28.50 (28.13 to 28.91), is right.

The conclusion that the rule gives says less than the run shows. T's yardstick, sized in the middle, is still not a
fair reference, and this time it is unfair against the sign. T goes with each made-up planet's own leftovers (rank
correlation 0.7 to 0.9 with the ratio of what the fit leaves in declination to what it leaves in right ascension),
and that ratio runs from 0.29 to 0.68 among the normal planets where Piazzi's is 0.44. Among the made-up planets
whose leftovers are like Piazzi's, a T as large comes 1 time in 66 to 105 with independent normal errors, not 1 in
25; with heavy tails 1 in 42 or rarer, not 1 in 7; with half the error wandering 1 in 33 to 41, not 1 in 9; with all
of it wandering 1 in 6 or 7, not 1 in 3. Tdec, which the locked run printed and which does not go with that ratio at
all, says the same from all the planets: 1 in 139, 63, 40 and 6.

So the row of the conclusion stands, because a full wander still gives as much 1 time in 6. Its words do not: the
sign is not "rare only if the errors are taken as independent and normal". It is rare under every kind of error
tried but one. And L5's failure is the yardstick's doing, not the table's.

**Findings: 1 serious, 5 moderate, 5 minor.**

## 1. The lock and the order

`sha256sum -c ~/ceres/SHA256SUMS-edge`: all 56 match; the list, the sheet and the run have the fingerprints you give
(ee9d7926, f5f19860, e4da0c24). Lock 06:54:28 (the list's own time and its `.time` file); `out/real.out` 06:54:48;
the board file last written 06:55:06, and its last entry has the eight verdicts as the run printed them.

## 2. The eight lines by my own program

`s169/own169.py`: my reading of the table and my least squares of 8 December; the slopes; the families listed my own
way (every one of the 524,286 patterns of nineteen nights looked at and kept by rule: narrow 3,213 with 168 single
runs, wide 43,794, one change 18); the falls; the smooth shapes; the two fits again. Your marks.

| | mine | yours |
|---|---|---|
| the plain fit | 43.88 on 32; leaves 4.09 and 1.80; 0.534 deg | 43.9; 4.09, 1.80; 0.534 |
| the six checks | all pass (22.50; 21.38 and 21.38; 21.44 and 21.44) | all six pass |
| L1 | HELD: T 29.61; the six nights exactly, higher by 4.34 sec | HELD: 29.61; the same |
| L2 | FAILED: TW 29.64 (Dec 29.64, RA 9.55), the thirteen other nights | FAILED: 29.64; the same |
| L3 | HELD: 0 of 19 on the wrong side, the six higher | HELD |
| L4, L4a | HELD: 0.033 and 0.039 deg | HELD: 0.033 and 0.039 |
| L5 | FAILED: T1 17.92; 4 January to 1 February, lower by 4.96 | FAILED: 17.92; the same |
| L6 | HELD: TA 8.21; the same nine nights, lower by 9.88 | HELD: 8.21 |
| L7 | HELD: 21.44 against 7.98 (a slope 0.00, a curve 0.06, a cubic 7.56) | HELD: 21.4 against 8.0 |
| no line | T0 11.00; Tdec 53.03 | 10.99; 53.05 |

Nothing differs but the last figure of T0 and Tdec.

**The mark made again** (`own169-null.out`, `own169-null-more.out`): 4,000 planets of my own, no step, errors of
4.55 and 2.0. Their fits leave 4.10 and 1.79 in the middle. T's 95th 28.89; T1's 18.68; T0's 13.94; TA's 15.61; TW's
39.61; Tdec's 35.50 (yours 28.50, 19.22, 13.39, 15.74, 39.52, 35.67). Piazzi's T is as large in 178 of my 4,000, 1
in 22; yours 1 in 25.

## 3. The conclusion attacked

### Serious

**S1. The sized yardstick is still unfair to T, against the sign; the rule's sentence understates what the run
shows.** What the fit leaves differs widely from planet to planet of one kind (normal: 2.95 to 5.35 in right
ascension, 1.30 to 2.36 in declination, 5th to 95th). T is the fall over a sum that holds both coordinates, so it is
high on planets that happen to leave much in declination and little in right ascension. The table's own leftovers
are known. The fair reference is the planets that leave what it leaves; or a measure that does not feel the ratio,
which is Tdec (rank correlation with the ratio -0.06 to 0.13, but 0.37 under the full wander). From your tables
(`cond169.out`) and my planets:

| no step | T of 29.61 or more, all planets | among those whose two leftovers are each within a tenth of Piazzi's | among those whose leftovers' ratio is within a twentieth of his | Tdec of 53.05 or more, all planets |
|---|---|---|---|---|
| independent normal (yours, 10,000) | 1 in 25 | 26 of 1,778: 1 in 66 | 15 of 1,590: 1 in 99 | 1 in 139 |
| independent normal (mine, 4,000) | 1 in 22 | 10 of 719: 1 in 65 | 5 of 628: 1 in 105 | 1 in 129 |
| heavy tails (4,000) | 1 in 7 | 5 of 251: 1 in 42 | 1 of 377: 1 in 189 | 1 in 63 |
| half wandering (4,000) | 1 in 9 | 19 of 658: 1 in 33 | 14 of 617: 1 in 41 | 1 in 40 |
| all wandering (4,000) | 1 in 3 | 81 of 503: 1 in 6 | 70 of 488: 1 in 7 | 1 in 6 |
| a smooth bend (4,000) | 1 in 25 | 9 of 685: 1 in 69 | 1 of 599: 1 in 300 | 1 in 108 |

The like planets and Tdec agree with each other, kind by kind. With the step planted and errors of 1.0, Tdec passes
its normal mark in 879 of 1,000 where T passes its own in 610: the fairer measure is also the stronger search.

The locked verdicts stand as printed, and the row of the conclusion is the same by either measure (below 1 in 20
against normal errors, not against all four). What the reading must not do is write the row's sentence with T's
figures alone. Put, for the conclusion:

> By the measure I locked, laid against made-up planets sized in the middle: a faint sign, which independent normal
> errors give 1 time in 25, heavy-tailed ones 1 in 7, half-wandering ones 1 in 9 and wholly wandering ones 1 in 3.
> The checker showed afterwards that this yardstick is unfair to the measure: among the made-up planets whose
> leftovers are like the table's, and by the second measure that three readers had asked for (which I had reckoned
> by hand before the lock and so chose nothing by), the same sign comes about 1 time in 100 with normal errors, 1 in
> 60 with heavy tails, 1 in 40 with half the error wandering, and 1 in 6 with all of it wandering. So independent
> errors, whatever their tails, give such a sign less often than 1 time in 40. It is a slow wander of the whole
> error that gives it 1 time in 6, and from that the table alone cannot tell a step: **the table alone could not
> have shown the step.**

### Moderate

**M1. The heavy-tailed yardstick (your question a).** Not sized fairly, and no sizing by the middle could be. With
Student's t of 3 the fits leave 2.50 to 7.45 seconds in right ascension and 1.15 to 3.41 in declination (5th to
95th); T's rank correlation with the leftovers' ratio is 0.86; 251 of the 4,000 leave what the table leaves. "1 in
7" is mostly planets unlike the table. Tdec gives 1 in 63 from all 4,000, and the like planets 1 in 42 or rarer.

**M2. Tdec (your question b).** The treatment is honest: it is printed, the hand reckoning is owned, and no line
rests on it. "Conclude from T" is too harsh on the sign, by S1. Three readers asked for Tdec before you had reckoned
it, so its choice owed nothing to the answer; what the reckoning spoiled was only your freedom to adopt it. The
reading can say exactly that and give both, as the sentence above does. Nothing but the figures and one clause turns
on it.

**M3. L5's failure, and L2's figure, are the same unfairness.** T1 17.92 is under the mark 19.22. Among the planets
whose leftovers' ratio is like Piazzi's the 95th of T1 is 16.89 (yours) and 16.75 (mine), and a T1 as large comes 1
time in 26 and 1 in 31; with only the declinations beneath, the single runs' measure is 21.1 against a 95th of 20.1,
1 in 24 (`cond169b.out`). So the rider "the sign shows only in the family chosen with the answer in hand" would be
untrue of the table. Put: "L5 failed by the locked mark; by the fairer reference the single runs show the sign too,
1 time in 25 with normal errors, 1 in 8 with half the error wandering, 1 in 2 with all of it." And for L2, TW as
large comes 1 time in 5 by the locked yardstick and 1 in 14 to 16 among the like planets (its 95th there 30.5; TW is
29.64): L2 fails either way, more narrowly.

**M4. L3's rider says the wrong thing.** "So it speaks for the step more than T does": by the sheet's own counts it
speaks less. The search's set lies within two nights of the planet's own true split in 33 of 100 with no step and 96
with the step: three to one. What happened is exact agreement: with no step that comes in 2,182 of 10,000 (and 16 to
20 in 100 under the other kinds), with the step in 842 of 1,000: four to one. T at its mark is 5 against 61 in 100,
twelve to one; Tdec as large as Piazzi's, 0.7 against 58 in 100. Put: "the search picks exactly the nights that the
true places pick; with no step that happens 1 time in 5, with the step 5 times in 6, so it adds little to what the
measure says, and it leans on the truth."

**M5. L4's sentence (your question c).** True, with two things to add. (i) "Within 0.10 degrees 13 times in 100 by
luck" is the count for 0.10; the fits landed within 0.04. On the planets with a smooth bend and no step that comes
in 176 of 4,000, 4 in 100, and in 11 of the 209 whose T passes the mark (`cond169.out`). (ii) "The amount that the
table itself gives" should carry "to a search whose shape I chose with the truth in hand". And "no warrant" rests on
the wander alone: under a full wander with no step and a Tdec as large, the same correction brings the fit nearer in
322 of 685, a coin's toss. Say that.

### Your question d: the mends themselves

- **The wide family's count**: 43,794 by my own listing. Right.
- **The sizing**: done as described; the middles are what `calib.out` and the tables say. Its fault is S1, not an
  error of execution.
- **The smooth shapes**: right. The orbit takes up 0.99988 of a slope's square, 0.988 of a curve's, 0.864 of a
  cubic's. The cubic's 7.6 comes 1 time in 22 with no step, the three together 8.0 or more 1 time in 6: nothing
  there.
- **The checks**: all six pass by my program too. The sixth cannot fail, since the six nights are in the family
  (minor 2).

## 4. What I would have stopped before the lock

Said plainly, for the reading to own:

1. **T as the measure of the lines, with a yardstick sized only in the middle.** Either the declinations alone
   beneath the fall, or only the made-up planets that leave what the table leaves. My sixteenth report asked only
   for the sizing; the readers asked for the first, and they were right.
2. **The marks of L2 and L5**, for the same reason.
3. **L3's rider**, which claims more for the agreement of the sets than the sheet's own counts bear.
4. **A heavy-tailed kind sized by its middle.**
5. **The hand reckoning of Tdec before the choice was made.** The sheet owns it; it is why a better measure could
   not be taken up.

I would not have stopped: the wander as a kind (it is what decides the conclusion), the wide family, the control on
the right ascensions, the six checks, or the sentence "the table alone could not have shown the step", which stands
by every reckoning here.

## Minor

1. T0 is 11.00 by my fit and 10.99 by yours; Tdec 53.03 and 53.05. The fits differ in the fifth figure.
2. Check 6 can never fail. Harmless; say so if the checks are told on the page.
3. My own mark's doubt (28.14 to 29.63) reaches Piazzi's 29.61; yours, from 10,000, does not. L1 stands.
4. "The search is not strong: it misses a real step of this size 4 times in 10 by its own mark" is true of T; by
   Tdec it misses 1 time in 8 with errors of 1.0 (and 6 in 10 with errors of 1.5, where the planets leave more than
   the table does).
5. The sentence that is always written gives "1 time in N" from (k + 1) over (n + 1); for the like planets n is
   small (377 for heavy tails), so give the counts beside the N's.

## What I did not check

- `stepsearch2.py` line by line: I read its families, its search and its making of errors, and scored without it.
- The yardstick tables other than the sized normal one by planets of my own; the heavy-tailed, wandering and bend
  tables I took as yours and read them another way.
- `marks.py` and `marks.out`, the two mock tables, `calib.sh` beyond its output.
- The three readers' replies.
- Other windows for "like the table" than the two I give; other wanders.

## Files

All under `/home/agent1/night/check/s169/`; copies of the report, programs and outputs in `s169/rep/`.

- `own169.py`: my harness. `own169-real.out`: Piazzi's table. `run169.sh`, `own169-null.out`: my 4,000 planets
  (table `own169-null-4000-190-4.55-2.0.tsv`); `more169.py`, `own169-null-more.out`: Piazzi's figures against them.
- `cond169.py`, `cond169b.py`, `cond169c.py` and their outputs: your yardstick tables read among the planets that
  are like the table; the single runs with the declinations beneath; the fits again by luck; the smooth shapes; the
  planted planets.

The lock list matched again at my finish (56 of 56). Nothing of mine is running.

FINISH 07:17 UTC, 9 December 2026.
