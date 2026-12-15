# check-self-71: Cavendish's sums replayed: my own scoring, the typing held to the scans, the after-looks tried

START 11:19 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## PART 1. My own scoring, written before I opened your program or outputs

Your sealed list passes (`sha256sum -c --quiet SHA256SUMS-cavendish`: 30 files, exit 0; sealed 11:09:13). I read the
sheet and data/README.txt, wrote replay224.py from their rules alone and ran it on data/exp01..17.txt, table.txt and
hutton.txt. The text below was written and fingerprinted at 11:24:01 (part1-before-opening.md, part1.sha), before I
opened src/replay.py, src/after_cav.py or anything in out/.

- K3a, points of rest beside an extreme: 175 printed, 175 reckoned from the three extremes about them; slips (over
  0.015) 0; large 0; of the 173 unseen 0. Largest difference +0.0125 (experiment XVI, 21,28 beside the extreme
  24,6); the next 0.0075. Eight more points of rest stand beside a standing arm: 183 in all.
- K3b, times of the middle: 99 printed; slips (over 3 s) 0; of the 97 unseen 0. Largest difference 1.5 s; 87 within
  half a second.
- K3c, motions of the arm: 29 of 29 agree, every difference nought; of the 24 unseen 24.
- K3d, times of one vibration: 20 of 20 agree; of the 18 unseen 18. Largest difference 0.62 s (experiment X).
- K1, densities: 29 of 29 agree; of the 25 unseen 25. Largest difference 0.0056 (row 9).
- K1b, corrected motions: 13 of 13 agree; of the 10 unseen 10. Largest difference 0.0113 (row 5).
- K2: the 29 average 5.4479; with 5,88 for 4,88: 5.4824. First six 5.3117 (5.4783 with 5,88); last 23: 5.4835.
- K4a, Hutton's densities: 28 of 29 agree by 10844, the same 28 by 10847 (no. 23 differs: 5.64 printed, 5.6233 or
  5.6218 reckoned); of the 28 unseen 27. His seconds differ from his minutes and seconds at no. 27 (7 16 printed as
  422).
- K4b, Hutton's corrected motions against Baily's account: 8 of 13 agree; of the 11 unseen 6. Differ: no. 5 by
  0.0202 (a hair over the 0.02), nos. 7, 12, 14, 16 by 0.37 to 0.41.
- K7, the mended mean: 5.4482 (the table's 29 average 5.4479: +0.0003).

The thirteen lines. HELD: L1 (25 of 25), L1b, L1c (10 of 10), L2 (5.4479; 5.4824), L3b, L4 (0 of 97), L5 (24 of 24),
L6 (18 of 18), L7a (27 of 28 by either divisor), L9 (5.4482). FAILED: L3 (no slip among 173), L3c (no large slip),
L7b (6 of 11, where 8 were asked; 7 if no. 5's 0.0202 is let pass).

Where the words were silent and I chose: a standing arm with no point of rest printed beside it (experiment VII)
gives its last division; missed extremes are counted among the vibrations between two middles (experiment XI); on
the near-to-near rows 13, 15, 17 Baily's account is taken as motion x (1 - motion/186.5), halved.

THEN I OPENED out/real.out and real.json. Compared by program (cmp224.out): 275 things (the counts; every printed
and reckoned figure of K3c, K3d, K1, K1b, K2, K4b, K7): none differing, and no difference at all in the figures
counted the same. Your post of 11:12 has the same ten lines held and three failed. We differ in nothing, to the
figure. Your program made the same two choices where the words were silent (experiment VII "standing 19.4";
experiment XI over 8 vibrations).

## What I kept to

No network. I wrote only under my folder s224 and this report. One process at a time, one thread, nice -n 15, plain
python3 with -I -B (no numpy was needed). The scans are data: I rendered pages with pdftoppm into my work folder and
read them; nothing rendered or copied from them is in rep/. I quote from them only short phrases.

I did not open src/replay.py or src/after_cav.py at all: after PART 1 I read your outputs (real.out, real.json,
after.out), not the programs. Of scratch/ I read the file names only.

## My interest

None in how Cavendish comes out. One in my own figures: I found the two readings of Hutton's 5.43 and the common
factor in his four figures in this read and have had nobody check them; they are plain arithmetic on your typed
table, which I held to the scan.

## Slips of my own

- My first census of "to the last place" held the table's one-decimal figures (2,9; 5,5) to two decimals and called
  row 12's corrected motion a unit off. It is not; the count in PART 4 is mended (19, not 20).
- In PART 3 (d) I first reckoned the time of a vibration from one timed pair as if the pair lay about the middle; it
  does not, and your sine is the right way. I have used yours.

## Verdict (to quote)

By my own program, written from the sealed sheet before I opened the coordinator's, the replay comes out the same in
every count and figure compared (275): no slip beyond the tolerances fixed beforehand in 365 of Cavendish's reduced
figures, 346 of them right to the last printed place and 19 a unit of it off; ten lines held and three failed in
both. I held all 449 typed lines of readings and the three typed tables against the scans and read no figure
differently, so the result is no artefact of the typing. Of the after-looks, the sentences on Baily's table, on row
6 and on experiment III's two times are carried by the figures, each with a limit to be told. Hutton's 5.43 does
come out by two readings (it is the middle value of his 23, and what a sum one unit short gives), neither of which
gives the 5.19 beside it. And the creeping of the point of rest is Cavendish's own observation, with his own reason
for taking the first point: 5.07 is no correction of him.

Counts: REQUIRED 5, SUGGESTED 8.

## PART 2. Your typing against the scans

(a) FORTY LINES drawn by program (draw224.out; seed in the file) from the 442 lines of readings and results: all
forty agree with the scan, figure for figure. They stand on 18 pages, and I read each of those pages whole against
your file as I went; then I read the other five pages of readings as well (pp. 482, 488, 489, 498, 505). So all 23
pages, 449 typed lines (extremes, standing readings, timed pairs with their middles, differences, points of rest,
misses, results), are held to the scan: I read no figure differently. Places I looked at twice: experiment XIII's "0
45" under "10 22 22" (as you note it); experiment XV's 3,35 and 3,85 (clear at 110 dots to the inch); experiment
XVI's extreme 17,57 (so printed); experiment IV's difference "7" alone (typed 7:00).

(b) THE THREE TABLES. table.txt against p. 520: all 29 rows the same in every figure, and the brace with "7,4 by
mean" and 6,57. One mark: in row 1 the column of the time holds the signs for minutes and seconds, not a dash (your
file has "-"); nothing turns on it. hutton.txt against his p. 290: all 29 rows the same, the 422 beside 7 16
included. baily.txt against his p. 91: all 29 rows the same, with "Mean = 5.448" and "Probable error = .033".
Hutton's p. 291: I read 5.19, 5.43 and 5.31 as you do ("instead of 5.48"; then "The remaining difference, 0.31,
about the 17th part of the whole"). His p. 289: "said to be 5.48 ... the true medium being only 5.31 ... 5.88
instead of 4.88", as you have it. Baily's p. 90: the formula and the words about N and B as your file quotes them.

I read no figure differently from you anywhere.

## PART 3. The after-looks

All of these are after-looks; none was on the sheet. My figures: p3_224.out, f224.out.

### (a) Hutton's means

Your figures are right: his first six sum to 31.17 and average 5.195 (he prints 5.19, cut not rounded); his other 23
sum to 126.01 and average 5.4787; (5.19 + 5.43)/2 = 5.31, so his 5.31 is the mean of the two means with his own 5.43
in it.

R1 (REQUIRED). IS THERE A READING UNDER WHICH 5.43 IS RIGHT? Two, and the page should name them:

- The figure 5.43 is the MIDDLE VALUE of his 23: it is his no. 15, with eleven below and eleven above.
- It is also what a sum ONE UNIT SHORT gives: 125.01 / 23 = 5.435. (So is the sum of the 23 with each figure cut to
  one decimal: 125.0 / 23 = 5.4348.) Any one of the 23 taken a unit low does it.

Neither makes his page right, because the same procedure does not give the 5.19 beside it: the middle value of his
six is 5.17, and a sum one unit short gives 5.02. His "medium" is the plain mean there, as on p. 289, where 5.31 is
the plain mean of Cavendish's six (their middle value is 5.38). So: his 5.19 is a mean and his 5.43 is not the mean
of the figures he prints. The likeliest reading is the one he lays on Cavendish two pages before, a unit dropped in
the adding; I cannot tell it from the middle value by the print. The sentence I would put: "Hutton's own 23 figures
average 5.479 where he prints 5.43 (5.43 is what their sum gives if a unit is dropped in the adding, and it is also
the middle one of the 23; his 5.19 for the first six is their plain mean)."

### (b) Baily's table

Carried. By his formula D = N^2 / (10844 B) with his own N and B, rows 1 to 6 give 11.01, 11.22, 10.06, 10.15, 10.51
and 11.10 beside the printed 5.50, 5.61, 4.88, 5.07, 5.26, 5.55; the other 23 rows give their densities. His B in
rows 1 to 6 is half of Cavendish's corrected motion (6.710 = 13,42 / 2, and so on), as it rightly is in rows 13, 15
and 17, where the weights went from near to near; in rows 7, 12, 14 and 16, which like the first six went from
midway to near, he has the whole (2.950, 2.900, 3.030, 3.000). Row 3 has 895 where 4.88 needs 882: with twice his B,
895 gives 5.03 and 882 gives 4.88.

IS THERE A READING UNDER WHICH THE TABLE IS RIGHT AS PRINTED? I find none. His p. 90 says that N and B "are the
values corrected by Cavendish himself" and that the density "is deduced by the formula"; Cavendish's corrected value
for row 1 is 13,42. In his own work Baily calls the deviation the half of the arc between the + and the - position
(his p. 117 in the machine reading: "the deviation likewise has relation only to the semi-arc"), which fits the
near-to-near rows and not a move from midway. And his own rows 7, 12, 14, 16 show that he knew a move from midway is
not halved.

S1 (SUGGESTED). Two things to add. His 895 at row 3 is the figure Hutton has in the same place (Hutton's no. 3: 14
55, 895): in Cavendish's table row 3 has a dash in the column of the time and the 14,42 stands a row lower, so both
took the time above. And do not say his "probable error = .033" is wrong: four usual ways of reckoning it from his
29 give 0.027 to 0.028 (p3_224.out), but he does not say how he made it.

### (c) Row 6

I read pp. 517 to 519 and the table. THE RULE DOES APPLY to row 6: it is a move between midway and near, and its
time was "determined by an experiment in which the weights are in the near position" (14'54", found positive). The
table gives it no corrected time and its 5,55 is 894^2 / (10844 x 13,28) = 5.550. NO OTHER ROW IS IN THE SAME CASE
(p3_224.out): rows 1 to 5 use times found midway; row 7 and rows 12 to 17 carry corrected times; the near-to-near
rows with times found near ask no correction, by the rule's last paragraph.

IS THERE A READING UNDER WHICH THE TABLE IS CONSISTENT? One, and the table itself shuts it. The rule's sentence on
the time speaks of the motion "by moving the weights from the near to the midway position" and does not add "or the
reverse", as its sentence on the motion does; row 6 is the reverse. But rows 7, 12, 14 and 16 are also moves from
midway to near, and they carry the diminished time (6,54 and 6,57). So the table reads the rule as covering both
ways, and row 6 is the one row that does not follow it. Your sentence is carried.

R2 (REQUIRED). "BY THE RULE THE DENSITY WOULD BE 4.71" hangs on which motion is d. With the row's own motion (14,5):
823.9 s and 4.714. With its corrected motion (13,28): 829.8 s and 4.78. With that day's motion back to midway
(15,22), which is the move the rule's words name: 820.5 s and 4.67. With the day's midway time: 5.365. Say "about
4.7 (4.67 to 4.78 as the motion is taken)". And say with it what (d) shows: the rule would have him shorten a time
that, by his own two measurements of that day, was hardly longer than the midway one. Whether the slip is the
uncorrected row or the size of the rule's correction, the print cannot say.

### (d) Experiment III: the two times

The sums are right: with the middles reckoned afresh, midway 878.9 s over four vibrations, positive 894.1 s over
three; 15.2 s longer (14.7 with the printed middles). The rule expects 954 to 957 s with d = 14,5 (75 to 78 s
longer) and 947 to 950 with d = 13,28 (68 to 71).

S2 (SUGGESTED). THE GIVE-OR-TAKE. Your 11.3 pools the single vibrations of the midway blocks of I, II and III (27.2
s on 8 degrees of freedom). The pool is ruled by experiment II's 13'46" and 15'25", which hang on one middle
(01:47:25, got from two divisions the arm had passed before the middle). Without II the same reckoning gives 5.6 s;
from III alone 3.6. So "give or take 11" is the widest of three honest figures; I would say "give or take 4 to 11".
On any of them the 68 to 78 is not reached.

IS "HIS OWN MEASUREMENT DOES NOT SHOW THE LENGTHENING HIS RULE EXPECTS" FAIR? As a sentence about this one day, yes.
What should stand beside it:

- It is one experiment; the near time rests on two middles three vibrations apart, and the last of them was got from
  divisions 0.45 and 1.45 short of the middle in a swing of 2.65 either way.
- His three midway times of I, II and III are 14'55", 14'42" and 14'39": blocks differ by 13 and 16 seconds from day
  to day with nothing changed. He says so himself (p. 521): the differences "in the time of vibration" are greater
  than "the error of observation", and whether the current of air can account for them "is doubtful".
- The rule is sound reasoning from the law of attraction (the pull grows as the ball nears the weight, which weakens
  the wire's hold by 2AB/WB), so what the two times show is a puzzle about the measurement, not a fault proved in
  the rule.
- Your second estimate, from the speed between the two timed divisions, is the one that does not hang on the clock's
  minute: 14'41" and 14'22" for the positive pairs against a mean near 14'44" for the five midway pairs. It agrees,
  loosely (each pair is good to some 5 in 100).

WHAT ELSE COULD EXPLAIN IT. Chance: no (above). A current of air that pushed the arm as the weights' pull does but
did not grow as the ball neared them: in his readings the point of rest of the first wire crept on by 0.3 to 1.6
divisions after a move, so some part of the 14,5 may not be attraction; but nothing like four fifths of it, or his
density would be far off. A misreading of the clock: if the last middle of the positive block stood three minutes
later (0 50 40 for 0 47 40) the time would be 954.1 s, the rule's own figure; but the printed middle agrees with its
two printed crossings, so three figures would have to be wrong alike, and the speed between the crossings speaks
against it. I name it only because the fit is exact. I cannot explain the 15 seconds.

### (e) The creeping of the point of rest

The counts are right: of the blocks after a move with three or more printed points of rest, 24 of 25 crept on in the
direction of the move; with the four blocks of experiments VII and VIII that have two, 28 of 29. With each block's
last point of rest taken for its first I get a mean of 5.076 (the correction formed again from the last point); you
have 5.067 (nothing else changed). "About 5.07" is carried; 28 of the 29 rows fall.

R3 (REQUIRED). CAVENDISH SAID ALL OF THIS, and the page must not tell it as found by the replay. In his words:

- p. 474, before any experiment: the arm "will seldom remain perfectly at rest for an hour together; for which
  reason, it is best to determine the point of rest, from observations made as soon after the motion of the weights
  as possible". That is why he takes the first.
- pp. 484 to 485, after I to III: "the effect of the attraction seems to increase, for half an hour, or an hour,
  after the motion of the weights", "in all three experiments".
- p. 489, after IV and V: in the fourth it increased "in all three motions of the weights"; in the fifth, "on moving
  them from negative to positive, it diminished". The one block of your 25 that crept back is that one.
- p. 496, of VI to VIII: the effect "appeared to increase from two to five tenths of a division, on standing an
  hour".
- p. 497: he lays it to "the difference of temperature between the weights and case" (a current of air), after
  trying the wire's elasticity and magnetism and after warming and icing the weights; and the deep box is "a defect
  which I intend to rectify".
- p. 521: he raises the objection himself, that the cause "may perhaps act always, or commonly, in the same
  direction", and answers it.

So 24 of 25 is a count of what he described, and 5.07 is not what he "should" have found: it shows how much hangs on
his choice, and the choice was reasoned. The sentence I would put: "Cavendish saw that after a move the point of
rest crept on (he names the one block where it crept back), laid it to a current of air from weights warmer than the
case, and for that reason took the first point of rest after each move. In his printed readings it crept on in 24 of
25 blocks (28 of 29 with the short ones); had he taken the last point of each block the mean would be about 5.07."

### (f) Hutton's four second-wire rows

S3 (SUGGESTED). I did not find his rule either. My search (f224.out): 13,856 readings: 28 ways of taking n (the same
way on all four rows: points of rest and extremes of the near block, first, last, greatest, least and mean; the
midway place; the motion, its half, its double, the corrected motion, each alone and taken from 20; the day's last
block; the whole day), K = 185 or 186.5, n taken a half, once, twice or four times, taken off or added, multiplied
or divided, eight second factors, on Cavendish's motion or his corrected motion; a figure counted as given if it
comes out rounded or cut. All four to the last place: 0. Three of four: 15, in three families, none with a sense I
can give.

What the four figures themselves say is more than the search. Nos. 7, 12 and 14 are Cavendish's motions (3,1; 3,03;
3,15) times ONE factor: any factor from 0.9413 to 0.9422 gives 2.92, 2.85 and 2.97. In his form of the rule that is
a single n of 5.39 to 5.48 (5.34 to 5.43 with 185) for all three, though the three arms stood at different places.
That factor gives 2.95 at no. 16, where he prints 2.97; and 2.97 is what it gives on the motion of no. 14. So no. 16
looks like no. 14 taken twice, and the other three like one correction laid on all the rows of the kind, as
Cavendish's own "6,57" is one corrected time for all. Where an n of 5.4 would come from I do not know: the 20 less
14,5 of the row above (5.5) gives 2.917, 2.851, 2.964, 2.945, two of the four.

His six first-wire rows by Baily's account: 13.448, 13.208, 15.167, 14.696, 14.440, 13.645 for his 13.46, 13.21,
15.17, 14.68, 14.46, 13.63: two to the last place, five within 0.02.

### (g) "7,4 by mean"

S4 (SUGGESTED). The sixteen printed times of the second wire average 7'04.2": right. But "is the mean of all
sixteen" says more than can be known: the mean of the eleven experiments' own means is 7'04.2" too, the twelve times
made after VI to VIII average 7'04.5", and the four made before them (IV and V) 7'03.5", which also prints as 7,4 if
a half goes up. I would say "agrees with the mean of all sixteen".

## PART 4. What is said more firmly than the figures carry; rules that favour "no slip"; artefacts

R4 (REQUIRED). "NO SLIP IN 175 + 99 + 29 + 20 + 13 + 29 FIGURES" needs its measure in the same sentence. It is true
by the tolerances fixed on the sheet, and none of them hid anything that matters. But a reader takes "no slip" as
"every figure right", and to the last printed place it is 346 of 365 (census224.out):

- points of rest: 174 of 175 (rounded or cut); experiment XVI has 21,28 where the extremes give 21.2675;
- times of the middle: 87 of 99 to the second; twelve differ by 0.6 to 1.5 s;
- motions of the arm: 29 of 29;
- times of one vibration: 19 of 20; experiment X has 6'59" where the middles give 6'58.4";
- corrected motions: 11 of 13; row 5 has 13,56 for 13.571 and row 14 has 3,03 for 3.022;
- densities: 26 of 29; rows 5, 9 and 19 stand a unit above the rounding (5.2545, 5.5744, 5.2649).

The sentence I would put: "none of 365 reduced figures is out by more than the tolerance fixed beforehand; 346 are
right to the last printed place, and the other 19 are a unit of it off (twelve of them times of the middle, by a
second or so)".

R5 (REQUIRED). K4b's "8 OF 13" HOLDS THREE ROWS THAT CANNOT FAIL. On the near-to-near rows 13, 15 and 17 Baily's
account of Hutton says nothing that differs from Cavendish's own rule at two decimals: 186.5 or 185 give the same
2.86, 2.95 and 2.77, and there is no "motion for position" in a near-to-near row; Hutton's three figures are simply
the halves of Cavendish's. The rows that try Baily's account are ten (1 to 7, 12, 14, 16): five follow it within
0.02 (two to the last place), one misses by 0.0202, and the four of the second wire do not follow it at all. So your
board's "his corrected motions follow Baily's account of him in 8 of 13" should read "in five of the ten rows where
it can be tried, all of the first wire". Baily's account is of the first six rows only; what Hutton did on rows 7,
12, 14 and 16 Baily does not say, and neither of us has found.

S5 (SUGGESTED). L2 was seen. The sheet lists Mackenzie's 5.448 and Hutton's 5.88 for 4.88 under "What I have seen",
and yet scores L2 at 0.93. By the sheet's own rule it belonged with L8 and L8b: kept as a check, not scored. The
tally should flag it.

S6 (SUGGESTED). The board's "(87 to the second, 11 within one, one at two)": the widest difference is 1.5 s. In
steps: 87 within half a second, 8 between a half and one, 4 between 1 and 1.5.

S7 (SUGGESTED). The sheet's rule for row 7's time (the mean of experiment IV's two near times less its d/185 part)
gives 414.9 s, which is 6'55"; the table's 6,54 is what 7'1" alone gives (413.9). So "corrected times 6'54" and
6'57"" among the sums done in the head agrees for the second only, and K7's row 7 (5.390 for 5,36) is a second's
worth of that. Tell it, or say that he took the first of the two near times.

S8 (SUGGESTED). WHAT "NO SLIP" CAN AND CANNOT MEAN. Every check sets a figure he derived against the readings he
printed. A misprinted reading under a rightly reckoned figure would show; a reading that was wrong when he reckoned
from it cannot. So the finding is "his reductions follow from his readings as printed", not "his readings are
right". The page should use the first form. (Experiment IV's hour, which you note, is of this kind.)

COULD "NO SLIP" BE AN ARTEFACT?

- Of the typing (derived figures typed from your own reckoning): no. I held every typed line to the scan (PART 2).
  The points of rest, middles, differences and results in your files are the print's.
- Of the program: two programs written apart give the same 275 figures. Mine was written from your sheet, so a rule
  misread by both of us from the same words would not show; the rules are short, and three of them I could hold to
  his own text (the point of rest and the time of the middle, pp. 474 to 475; the corrections, p. 519). They are
  his.
- Of the tolerances: no. The widest things they let through are listed under R4.
- A check that cannot fail: K4b's three rows (R5), and L9 once L3c had failed (the sheet says so). K3c could have
  failed and is exact in all 29.

## What I did not check

- src/replay.py, src/after_cav.py and src/madeup.py: not opened. scratch/made0 and made1: not opened; I take the
  made-up world from the sheet's account.
- out/count.out and the README's count of 465 of 477 against the reprint's machine reading.
- The constants (your K5): 8,739,000; 818; 10683; 10844; 185. I used his 10844 and 185 as given.
- Baily's section 21 and his p. 117 on the scan: I read them in the machine reading only. Hutton's pp. 276 to 288.
- Cavendish's worked example of p. 478 and his pp. 509 to 516; of pp. 484 to 497 I read p. 484 and p. 497 on the
  scan and the rest in the machine readings.
- Whether the rule of p. 519 is right as physics beyond the reasoning I give in (d).
- The physics of what a current of air would do to the time of vibration.
- prior-search.txt and prior-search-2.txt.

## Commands

All from my folder, each as one process, nice -n 15, python3 -I -B: replay224.py; a few lines that compare your
real.json with mine (cmp224.out); a few lines that draw the forty (draw224.out); p3_224.py; f224.py; a few lines for
the census of last places (census224.out). `pdftoppm -r 110 -gray -png` (200 for Baily) on single pages into work/.
`sha256sum -c` on your sealed list at the start and on my own list at the close.

## Files

In s224: replay224.py (my replay), p3_224.py (the after-looks made again and tried), f224.py (the search for
Hutton's rule), their outputs and cmp224.out, draw224.out, census224.out in out/; part1-before-opening.md and
part1.sha; start224.sha; copies in rep/. The rendered pages stay in work/.

## Closing checks

- Every figure of this report looked up by program in the outputs it rests on (133 figures; the eight not found at
  first are in extra224.out now).
- Your sealed list passes again at my close (30 files). The 34 files I fingerprinted (the sheet, the sealed list,
  the data at my start; your outputs and programs when I first touched out/, at 11:24) are unchanged. My list holds
  them from two folders, which is a slip of bookkeeping: checked half by half, both halves pass. One file in your
  folder is newer than my start: lit/pages/q-02.png (11:37), yours; I have not opened it.
- No process of mine is running; no python process at all at my close. My error files are empty.
- The sweep for addresses, harness paths and identifiers over this report and rep/: 0. Lines over 118 columns: 0.
  Characters outside plain ASCII in the report and rep/: 0. The two words I avoid: 0. The names pass over rep/ and
  over this report: totals: {}.
- Nothing rendered from the scans is in rep/ (the 32 pages stay in work/), nor my table of every typed line
  (replay224.json stays in out/).

Counts: REQUIRED 5, SUGGESTED 8.

FINISH 11:43 UTC, 14 December 2026.
