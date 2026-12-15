# check-self-74: the sealed Schehallien sheet scored by my own program, held to the scans, attacked

START 07:38 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> My own program, written from the data folder alone and fingerprinted before the replay's outputs were opened,
> gives the replay's count figure for figure: fourteen wrong figures as typed, in the same places, the same four
> sums of sines, the same lines held and failed. Held to the scans, the typing stands in a seeded sample of 554
> figures with none differing. But one of the fourteen is not in the print: the first cell of table 11, ring 5 is a
> broken figure in the first copy, typed 1020, and a plain 1030 in the second copy, and with 1030 the row adds up.
> So the print of 1778 has thirteen wrong figures, eight rows that do not add to their printed sums and five
> quotients; the reprint mends none of them and by the same count has one more. The 158.611 is too large by 0.575 if
> in every off row it is the sum that is wrong, and one sum 2,000 too large is 0.400 of that. "Adding slip" is
> warranted for two of the eight rows; for the others only "does not add up".

## What the sealed list gave

`sha256sum -c` on the sealed list of 409 entries: 408 OK, one FAILED: src/cells.py, the image cropper, changed at
07:34:08, after the seal of 07:32:23. Nothing that enters the count changed. I fingerprinted 69 files of yours at my
start (the sheet, the sealed list, the two data folders with their notation file); what they gave at my close is
under the closing checks.

## What I kept to

- No network, no installs. I wrote only under my folder and this report, and touched no file of yours.
- One process at a time, one thread, nice 15, python with -I -B. The counting is pure python with exact fractions.
- The rendered scans were read as images only, by cuts of my own into my work folder. No cut, no reading file and no
  page text is among the files I send out; from the prints I quote single figures only.
- Your src/replay.py I knew from check-self-73, where I read it and ran it on made-up prints. For this check I did
  not open it until my own count was fingerprinted, and then only its lines 258 to 272, to explain one difference.
  Your out/after.out, out/after.json, your board post and your journal I have not opened at all.
- My program does not import or copy yours. Your tools ruler2.py and cells.py I did not use.

## My interest

My check-self-73 shaped this sheet (all 24 findings taken), so its classes and lines are partly mine, and a count of
mine that agreed with yours could be two readers sharing one mistake. I also knew your program's design from that
check, so two counts that agree are less than two strangers agreeing. The guard is that my program was written
afresh from the sheet's words and the data, shares no line with yours, and was fingerprinted before your outputs
were opened; and the one thing of weight I found here is against the common count, not for it.

## Slips of my own

- My first reading of the cell that matters (table 11, ring 5, first cell) from the first copy at page size was
  1020, as yours. It stands so in my reading file. Only a close view and then the second copy showed it. I would
  have passed it had the second copy not been to hand.
- Before the fingerprint, my print of the parts of X0 less X3 added the rule's part with the wrong sign; mended and
  run again before the fingerprint was taken.
- Two close views missed their figures by a row (the reprint's quotient of table 5, ring 16; the foot of its table
  1) and were cut again. My first count of the pages looked at was 12 for the second copy where it is 14.

## Part 1. My own count, made before yours was opened

Program score227.py; its three files were fingerprinted at 07:41:57 UTC (part1.sha), before real.log, real.json,
held-to-scans.txt or the board were opened. Typed: 188 rings, 1,756 altitudes, 188 rows of sums, 1,018 printed
differences; stars other than radii: none in 1778, eleven in the reprint.

The print of 1778, as typed:

| check                                  | judged | agree | a unit off | off |
|----------------------------------------|--------|-------|------------|-----|
| A  rows of two or more entries         |   167  |  158  |            |  9  |
| A  rows of one entry (apart)           |    21  |   21  |            |     |
| B  divisions                           |   188  |  176  |      7     |  5  |
| C  columns of quotients                |    16  |   16  |            |     |
| D  rows of differences (two or more)   |   118  |  118  |            |     |
| D  rows of one difference (apart)      |    17  |   17  |            |     |
| D  column against either total         |    12  |   12  |            |     |
| D  foot against the line               |    12  |   12  |            |     |
| E  tangents less either total          |    12  |   12  |            |     |
| E  tables without differences (apart)  |     4  |    4  |            |     |
| F  the collection (seen)               |    23  |   23  |            |     |

- Wrong figures after joining: 14, by first stage A 9, B 5, none of C, D or E. In all nine off rows the quotient
  fits the printed sum and not the sum of the altitudes. None of the five off quotients fits my own sum or the
  printed radius.
- H, the twelve tables with differences: agree 878, wide 25, off 115 (112 of them under ten); blank cells rightly
  blank 627, at the edge 10, left out none; orphans none. Of 294 differences of ten or more 291 agree; within a
  tenth with no half allowed 288. Printed differences added 10.355; exact over every cell with an altitude 10.181.
- X0 158.611; X1 158.418; X2 157.966; X3 158.033, which is 0.364 in 100 under X0. X0 less X3 = +0.5777 = arithmetic
  and rounding +0.1925 (the collection itself nought) + rows not adding +0.4525 + blank cells -0.0014 + the four
  tables -0.0034 + the rule against the exact -0.0626.
- The ratio: 17804 against 87522720 / (X3 x 500/9) is 1.7860.
- The reprint, main run: A 163 judged, 155 agree, 8 off, 4 not judged; B 184 judged, 173 agree, 6 a unit off, 5 off,
  4 not judged; C 13 of 13; rows of differences 116 of 116; column 11 of 11; foot 11 judged, 1 off; E 10 of 10; F 22
  of 22. Wrong figures 14: A 8, B 5, D 1. Every starred figure read on its face: 19 (A 10, B 6, D 2, E 1).
- The prints side by side: 5,140 figures by my count (radii apart), 3 differing.
- The lines by the sheet's words: L1 HELD (9); L1b HELD; L2 HELD (5); L3 FAILED (none); L4 HELD (3); L4b FAILED; L5
  FAILED (14 and 14); L6 HELD (-0.364); L6b FAILED; L6c HELD; L7 HELD (291 of 294); L7b FAILED (none left out); L8
  FAILED (10.355 against 10.181); L9 HELD (1.7860).

Where yours and mine differ (cmp227.py against your real.json: 577 things compared, 6 differing, the largest
difference between figures counted the same 2.8e-14):

- "Fits the printed radius" at table 11, ring 10, in all three runs: yours True, mine False. Your program rounds the
  quotient by the printed radius to four decimals before classing it; the figure is 69.477 thousandths, which gives
  69 and not his 70. The sheet's words are with mine. It touches no count and no line.
- Stage E of the reprint's main run: yours judges 11 and sets 1 aside, mine 10 and 2. In table 2 the foot is starred
  and the line is not; yours judges E by the unstarred total, mine set the check aside because it names both totals.
  The sheet's words allow either; no line hangs on it.

Everything else is the same: every stage count of the 1778 print, the fourteen places, H, X0 to X3 with the
table-by-table figures, and every line.

## Part 2. The typing held to the scans

How: cuts of my own (cut227.py, mont227.py) of the rendered pages, read as images: 35 pages or parts of pages (7 of
the first copy of 1778, 14 of the second, 14 of the reprint) and 24 close views of single figures. Each row was
typed into a reading file as I read it and compared with the data afterwards by program (cmpread227.py).

(a) The fourteen wrong figures. I read all nine rows of altitudes in the first copy, in the second copy and in the
reprint, and all fourteen sum-table rows (radius, sum, quotient, the twelve differences and their sum) in the second
copy and in the reprint, those of table 14 in the first copy too. Against the data: 630 figures, 627 as typed, 3
starred radii, none differing. But the data and the print differ in one cell:

- Table 11, ring 5, first cell. In the first copy the third figure has lost its tail; at page size it reads 1020 and
  so it was typed (and so I first read it). In a close view it can be read either way. In the second copy it is a
  plain 3 with its tail below the line, like the 3 of 1030 in the row above: the print says 1030. With 1030 the
  twelve altitudes add to the printed 13,740, and the quotient 4.580 is right. The reprint has 1030 too. The
  decisions list does not name this cell.
- The other eight rows and the five quotients stand as typed in both copies of 1778 and in the reprint. The reprint
  has 80 where 1778 has 25 in table 14, ring 4 (both copies of 1778: 25); its foot of table 1 reads 2.795 and its
  line 2.796.
- Your note says the reprint's row of table 8, ring 1 and its sum of table 6, ring 12 rest on the two typists'
  agreement. I saw both at a size to read: they stand.

(b) The sample. A seeded draw (seed 227, sample227.py) of whole rows: 14 rows of altitudes and 8 sum-table rows in
each print, the rows of the fourteen left out. 44 rows, 555 figures (radius and blank cells counted): 554 as typed,
1 a starred radius, none differing. The altitudes of 1778 were read from the first copy, its sum tables from the
second, the reprint from its one scan. By the rule of three the share of mistyped figures is under 0.54 in 100, were
the figures independent; they are whole rows, so the bound is looser than it looks.

(c) The stars and the 43 decisions (28 of the 1778 print, 15 of the reprint). I would decide none of them otherwise.

- The 15 of the reprint, all eleven stars among them, I looked at in close views. Each star is fair: the figure is a
  failed print. Each value set down is the one its row or table wants by the arithmetic. One I read with little
  doubt: the seventh cell of table 16, ring 15 is 330; its first figure has a round top, unlike the 5 beside it.
- Of the 28 of the 1778 print, 23 are whole and plain in the second copy and are as decided. The other five (table
  2, ring 2, col 11; table 8, ring 10, col 12; table 11, ring 2, col 11 and ring 19, col 6; table 12, ring 3, col
  11) are broken in the second copy too or I did not look there; each is plain in the reprint as decided, and all 22
  altitudes among the 1778 decisions stand in rows that add to their printed sums.
- The cell I would decide otherwise is the one that is not in the list.

## Part 3. The six sentences

With the cell mended (attack227.py, extra227.py): A 167 judged, 159 agree, 8 off; wrong figures 13 (A 8, B 5); X2
157.969; X3 158.036, 0.362 in 100 under X0; X0 less X3 = +0.5749 = +0.1925 + 0.4492 - 0.0014 - 0.0034 - 0.0621; the
ratio 1.7860 still; 2 figures differ between the prints; the reprint's main run has 14 wrong figures against 13. No
line of the sheet changes its verdict: L5 failed with 14 and 14 and fails with 14 against 13.

(i) "Fourteen wrong figures in some 430 sums and quotients of the last stage ..." Thirteen: eight rows, five
quotients. The "some 430" are 431 by my count: 188 row sums, 188 quotients, 16 columns of quotients, 16 sums of
sines, 23 figures of the collection. They are not of one stage, and "the last stage" is not what they are. "Nothing
wrong in the columns, the differences' sums, the subtractions or the collection" is carried: 16 of 16; 118 of 118
and 17 of 17; 12 of 12 and 12 of 12; 12 of 12 and 4 of 4; 23 of 23. But the sentence is silent on the differences
themselves, where 115 of 1,018 are "off" by the sheet's rule; a reader will take "nothing wrong" to cover them.

(ii) "Every off row's quotient follows the printed sum, so whatever went wrong went into the answer." The first half
is carried for all eight. The second half holds only where the sum, and not a printed altitude, is the wrong figure;
where an altitude was misprinted and the sum was made from the manuscript, nothing went wrong in the answer and it
is X2 and X3 that are off. See the first question below: the differences settle it in two rows, which carry +0.3400
of the eight rows' +0.4492 (76 in 100).

(iii) "Together they make his 158.611 too large by 0.578 ..." Two figures are run together. The thirteen wrong
figures together make it too large by +0.6406 (the eight rows +0.4492, the five quotients +0.1914). X0 less X3 is
+0.5749 because everything else takes 0.0657 back: his rule's differences, too large on the whole, -0.0621; blank
cells -0.0014; the four tables -0.0034; the rounding of the other quotients +0.0011. And +0.5749 supposes that in
every off row the sum is wrong: with the rows that the differences cannot settle taken as misprinted altitudes it is
+0.4657. "About a third of one in a hundred" is carried (0.362 in 100; 0.294 at the low end). "The largest is one
row of table 14 whose sum is 2,000 too large (0.400)" is carried, and it is 70 in 100 of the whole: that belongs
beside the count of thirteen.

(iv) "His conclusion does not move: 1.786 where he has 1.792 ..." The figures are carried: 1.7860 against his
1.7924, 0.36 in 100 less; 1.7872 at the low end of the range. Against 9 to 5 his figure is 0.42 in 100 under and the
one made again 0.78. What was made again is the sum of sines alone; 87522720, 17804 and his 9933 are taken from him
untried. The sentence should say so.

(v) "His slide-rule differences are good: 291 of 294 of those of 10 or more within a tenth." By the sheet's rule
"agree" is within a tenth and a half unit; within a tenth with no half allowed it is 288. The three that do not
agree are neighbours in one row. And "good" is told of the 294 only. Of the 724 printed differences under ten, 112
are "off"; he sets down a 1 from about a third of a unit up (where the exact is 0.4 to 0.5, 46 of 53 cells have a 1;
0.3 to 0.4, 33 of 75; under 0.1, 35 of 492); 441 ones stand where the exact adds to 287.4, and 637 blanks where it
adds to 53.7. So his differences together are 1.7 in 100 too large (10.355 against 10.182), and those of ten and
over 0.8 in 100 (8,630 against 8,563.5). The sheet's line L8 forecast them too small and failed; the sentence should
carry that.

(vi) "The reprint ... mends one of the fourteen (1020 to 1030), changes another ..., and has one new slip at a
foot." It mends none: 1030 is what the 1778 print has. The reprint has all thirteen; it changes 25 to 80 in an off
row, which brings that row's gap from +200 to +145 and does not make it add; and it has the foot 2.795 against its
line 2.796. By the count it has one more wrong figure than the print it mends (14 against 13; 19 if its failed
figures are read on their face).

The questions.

Can an off row be told from misprinted altitudes? In part, by turning your test round: lay the gap on each cell in
turn and hold the changed altitude to that cell's printed difference (allowed, doubtful, excluded by the sheet's own
classes).

| row (1778)        | gap    | allowed | doubtful | excluded | no evidence |
|-------------------|--------|---------|----------|----------|-------------|
| table 1, ring 6   |    -5  |   12    |          |          |             |
| table 4, ring 17  |   -20  |         |          |    8     |     4       |
| table 5, ring 8   |   -10  |    9    |          |    3     |             |
| table 6, ring 12  |   -80  |    9    |    2     |    1     |             |
| table 8, ring 1   |   -20  |         |          |   12     |             |
| table 14, ring 4  |  +200  |    1    |          |   11     |             |
| table 14, ring 8  | +2000  |         |          |   12     |             |
| table 14, ring 9  |   +60  |   11    |    1     |          |             |

- In table 8, ring 1 and table 14, ring 8 no single cell can carry the gap: the altitudes stand by their differences
  and the sum is the wrong figure. In table 14, ring 4 eleven cells are excluded and one stays open, the twelfth,
  and that is the very cell the reprint changed. In the other five the test is blind: the differences there are
  blank or small. (Table 4 has no differences; its four cells of 20 or more stay open.)
- The test's reach, on the rows that do add up: with a made-up gap of -5 laid on each cell 76 in 100 cells are
  allowed; -10, 72; -20, 65; +60, 67; -80, 40; +200, 52; +2000, none.
- It supposes one cell misprinted and the differences taken from the right altitudes. Two cells misprinted, or an
  altitude miscopied before the differences were taken, it cannot see.

Is "adding slip" ever warranted? For those two rows, yes: the quotient follows the printed sum, so the printed sum
is the one he divided, and the altitudes stand. For the other six only "does not add up".

The gap of 2,000 in table 14, ring 8. Readings tried by program: 1,143; fitting: one.

- One cell changed by the gap: 12 tried, none allowed. One cell entered twice: 12, none. Two cells entered twice:
  66, none. Three: 220, none. One, two or three cells of the ring above or below taken in: 596, none. One figure of
  the printed sum changed: 44, none. One figure struck out: 5, none. The printed sum the true sum of another row of
  the sixteen tables: 187, none.
- The adding by columns: units nought, tens 54, hundreds 93, which with the 5 carried is 98: write 8, carry 9:
  9,840. The printed 11,840 keeps the 8, the 4 and the nought and has 11 where 9 was to be carried. One slip in the
  carried figure of the last column fits, and nothing else tried does. The column of sums runs 10350, 11840, 8400 as
  printed and evenly with 9,840.

The five wrong quotients. Families of plain readings fixed before the fits were looked at: F1 the sum off by one
figure of one column; F2 two neighbouring figures of the sum exchanged; F3 one cell left out or entered twice; F4
the radius of the next ring; F5 the printed radius; F6 the sum of the line above or below; F7 one figure of the
quotient wrong or two exchanged. Tried 714, fitting 7.

| quotient          | printed | exact   | tried | fit | what fits                                             |
|-------------------|---------|---------|-------|-----|-------------------------------------------------------|
| table 3, ring 19  |   573   |  588.65 |  146  |  0  | nothing                                               |
| table 5, ring 13  |  1219   | 1216.80 |  154  |  3  | the sum 20 more; or its last figure wrong (two ways)  |
| table 5, ring 14  |  1078   | 1188.89 |  149  |  2  | the sum 1,000 less (one number, by F1 and by F3)      |
| table 5, ring 17  |  1105   | 1113.64 |  142  |  2  | the sum 100 less, or 90 less                          |
| table 15, ring 9  |    51   |  109.41 |  123  |  0  | nothing                                               |

- The chance rate, by 2,000 sham quotients for each row drawn within 15 in 100 of the right one: F1 fits a sham in
  0.143 of them at ring 14 and 0.126 at ring 17; both together 0.018. At ring 13 the printed quotient is so near the
  right one that a fit tells nothing. So in table 5 the quotients of rings 14 and 17 read as made from a sum that
  differed in one column from the one now printed, the sum mended after and the quotient left: a reading, with its
  chance beside it, not a finding. The range of fifteen in 100 is my choice.
- For table 3, ring 19 and table 15, ring 9 nothing of the families fits. The second would want a sum of 287 to 294
  where 620 is printed.
- An after-look, named as one (family G1, added after I had seen it): the quotient of table 3, ring 19 is the
  printed sum over a radius a half ring out (7260 over 12666 2/3 is 573.16). Of the 10 such readings tried over the
  five rows this one fits; a sham is fitted in 0.021.

The seven "a unit off". All seven are one high, with fractions of 0.29 to 0.47. It is not cutting where others
round: of the 58 quotients whose fraction is a half or more, 57 are printed the whole above and one the whole below
(table 5, ring 18: 1052 for 1052.57), which the sheet's rule passes as "cut". So he rounds, and eight of his
roundings are wrong by a unit's place, seven high and one low; by a fair coin seven or more of eight on one side has
chance 0.070 two-sided. By fraction: 1 of 20 at 0.2 to 0.3, 3 of 13 at 0.3 to 0.4, 3 of 16 at 0.4 to 0.5. And he
divided by the exact radius: in the 14 rows where the printed and the exact radius round differently the print has
the exact-radius figure in 13.

## Part 4. Other things in the data

- Table 11, ring 6. Cols 7 to 9 have 14, 16, 19 where the exact is 10.2, 11.7, 14.4, and cols 4 to 6 have 6, 6, 7
  where it is 7.1, 7.8, 8.3; the row's printed sum is 118 against an exact 105.9. An after-look: at a radius a half
  ring in (3333 1/3) the three would be 13.4, 15.4, 18.9 and all three "agree"; the other nine cells of the row do
  not go with that radius (1 agrees, 5 wide, 3 off). At the true radius the three would want altitudes of about
  1140, 1195 and 1270 where 1020, 1070, 1150 are printed. I tested nothing further; it is a guess with one row under
  it.
- Table 11, ring 4, col 11: 7 printed where the exact is 10.7 (altitude 660); the row adds up.
- The ones are not spread to make a row's total come right. In the 81 rows where no printed difference is above 2
  the print has 423 in all where the exact is 314.9; row by row the printed sum is the exact sum rounded in 9, above
  it in 68, below it in 4; each cell rounded for itself would have given 290.
- Table 14, ring 4. With 225 in the twelfth cell the row would add to its printed 7,000 in both prints; the 1778
  print has 25 there and the reprint 80, and the column runs 60 above and 100 below. An oddity, no more.
- Table 15, ring 9. As I read the page, 290, a sum that would give its quotient, stands as the sum of ring 8 in
  table 16 below it. It is outside the families fixed beforehand and I count it as nothing.
- One altitude of the 1,756 is not a multiple of five: 12, in table 2, ring 6, col 2. It is in the row's sum.
- The first copy of 1778 loses the last figure of many radii in the gutter of page 761; your starred radii are
  these.

## Findings

1. [REQUIRED] One of the fourteen is not in the print. Table 11, ring 5, first cell is 1030 in the second copy of
   1778 (and in the reprint); the first copy's figure is broken and was typed 1020. The print of 1778 has thirteen
   wrong figures: eight rows, five quotients. The sealed run stands as it was run; the record needs a dated
   correction beside it with both counts: 14 and 13; X2 157.966 and 157.969; X3 158.033 and 158.036; X0 less X3
   0.5777 and 0.5749; figures differing between the prints 3 and 2. No line changes its verdict.
2. [REQUIRED] Your out/held-to-scans.txt says none of the fourteen was mistyped and gives the 1030 to the reprint.
   Both are wrong as they stand; a dated note there, not a silent edit.
3. [REQUIRED] Sentence (vi) must not say the reprint mends one. It mends none, has all thirteen, changes 25 to 80
   without making the row add (gap +200 to +145), and adds a foot of 2.795 against its line 2.796: one more wrong
   figure than the print of 1778 by the sheet's count, 14 against 13.
4. [REQUIRED] Sentence (i): thirteen; say what the "some 430" are (431: row sums, quotients, columns of quotients,
   sums of sines, the collection) and drop "of the last stage"; and either confine "nothing wrong" to the arithmetic
   by name or add the differences' own count (115 of 1,018 off, 3 of them of ten or more).
5. [REQUIRED] Sentence (iii) runs two figures together. The thirteen wrong figures make the 158.611 too large by
   0.641; the whole difference from the sum made again is 0.575, because his rule's differences and three small
   things take 0.066 back. Give both, and the range 0.466 to 0.575 that comes of not knowing, in six rows, whether
   the sum or an altitude is wrong.
6. [REQUIRED] Sentence (ii): "whatever went wrong went into the answer" is warranted for table 8, ring 1 and table
   14, ring 8 (and they carry 76 in 100 of the rows' effect), nearly for table 14, ring 4, and not for the other
   five rows, where a misprinted altitude would mean nothing went wrong in the answer.
7. [REQUIRED] "Adding slip" for those two rows only; "does not add up" for the rest. No page sentence should call
   the eight rows eight slips of adding.
8. [REQUIRED] Sentence (v): "within a tenth" is the sheet's "within a tenth and a half unit" (291) or else 288; and
   it must not stand without the other half: his differences together are 1.7 in 100 too large, chiefly by ones set
   down from a third of a unit up, and the sheet's forecast of the direction (L8) failed.
9. [REQUIRED] The page should say which scans the typing was made from: the 1778 print from a two-tone scan in which
   figures are broken, and that the thirteen were then read in a second copy and in the reprint. Without that, the
   count of wrong figures rests on a reading that has already once been wrong.
10. [REQUIRED] Sentence (iv): say what was made again (the sum of sines) and what was taken from him untried
    (87522720, 17804, 9933); the figure is 1.786 to 1.787 over the range.
11. [SUGGESTED] Do not tell the five quotients as five slips of division. Two of table 5's three read as made from a
    sum once different in one column (chance of both 0.018 by shams); if told, tell it as a reading with that
    figure.
12. [SUGGESTED] For the quotients of table 3, ring 19 and table 15, ring 9 say "unexplained: none of 146 and 123
    plain readings fits". The half-ring radius for the first is an after-look and should be called one if it is told
    at all.
13. [SUGGESTED] The seven "a unit off": say he rounds (57 of 58), and that eight roundings are wrong by one, seven
    high and one low; not a habit of cutting, and at 0.070 not much of a lean. The sheet's rule hides the low one as
    "cut"; name it.
14. [SUGGESTED] For the 2,000: "of 1,143 plain readings tried only a slip in the carried figure fits" is a sentence
    the figures carry; "a carry" alone says more than was tried.
15. [SUGGESTED] Table 14, ring 4: the one cell the differences leave open is the one the reprint changed. Worth a
    line as an oddity; 225 would make the row add in both prints but does not sit in its column.
16. [SUGGESTED] Table 11, ring 6: tell the three as neighbours in one row with the three before them reading low;
    the half-ring radius only as a guess.
17. [SUGGESTED] The small differences: "he sets down a 1 from about a third of a unit up" with the counts, in place
    of any sentence that the ones are spread to keep a row's total; they overstate it in 68 rows of 81.
18. [SUGGESTED] In src/replay.py the flag "fits the printed radius" rounds to four decimals before classing (table
    11, ring 10 comes out True; it is False). It touches no count; mend it after the page, with a note.
19. [SUGGESTED] One line in the record that src/cells.py changed after the seal (07:34:08 against 07:32:23) and
    enters no count.
20. [SUGGESTED] The stars: none of the 43 decisions would I decide otherwise; the reprint's table 16, ring 15, col 7
    reads 330 with little doubt and its star could go at the next typing.
21. [SUGGESTED] If the sample is told, tell it as whole rows: none of 554 figures in 44 rows differing; the
    fourteen's rows apart, 630 figures.
22. [SUGGESTED] Put "one sum of 2,000 is 70 in 100 of the whole" in the same sentence as the count of thirteen: a
    count alone makes thirteen sound like thirteen equal things.

## What I did not check

- The typed figures outside my sample and the fourteen's rows: I read 1,185 of more than 10,000 typed in the two
  prints. The arithmetic guards most of them (a misread altitude shows as a row that does not add), but not a pair
  of misreadings that cancel, nor a blank.
- The 1778 sum tables in the first copy, except page 775: I read them in the second copy.
- The whole of the second copy against the data: only the off rows, the sample's sum rows and the decisions.
- The page of the collection in any scan, and the starred radii one by one.
- Whether the first copy's figure is broken type or lost in the scanning.
- Two cells misprinted in one row; an altitude wrong before the differences were taken.
- The sham chance rates beyond the one range of 15 in 100; the after-looks beyond what is said.
- Hutton's own words on his rule, on rounding, or on the reprint being more correct: I read none of the text for
  this.
- His 87522720, 17804 and 9933.
- Your src/replay.py beyond lines 258 to 272; out/after.out, out/after.json, the board post and the journal, none of
  which I opened.

## Commands

All from my folder, each as `nice -n 15 python3 -I -B NAME`, pure python: score227.py; cmp227.py; sample227.py;
cmpread227.py; attack227.py; extra227.py; extra2_227.py. The two image tools ran with the one interpreter that has
an image library: cut227.py (one cut) and mont227.py (a stack of close views), writing into work/ only.

## Files

- In my folder s227: the programs named above, wrap227.py, fix227.py, lookup227.py, close227.py, start227.sha,
  part1.sha.
- In out/: score227.out, score227.json, score227.log, cmp227.out, sample227.txt, cmpread227.out, attack227.out,
  extra227.out, extra2_227.out, lookup227.out.
- In work/, not sent out: the cuts of the scans, the lists for the close views and my reading file.
- In rep/: the programs and the outputs, no cut and no reading.

## Closing checks

- Your 69 files fingerprinted at my start (the sheet, the sealed list, the notation file and the two data folders):
  all 69 unchanged at my close.
- The sealed list again at my close: 408 of 409 OK; src/cells.py FAILED as at my start (changed 07:34:08, after the
  seal).
- Files of yours that appeared during my read, none of which I opened: src/after_sch.py, out/after.json and
  out/after.out (07:39); sheet/prior-search-2.txt (07:40); and at 08:08, after the draft of this report stood in the
  check folder, type/look/ruler-c178.png, lit/pages/big/c-178.png and three views of table 11, ring 5 in type/look.
  My own cuts of that cell are of 07:48 and 07:49.
- My part-1 fingerprints (part1.sha, taken 07:41:57): the program and its two outputs unchanged at my close.
- Every figure of the report above the commands was looked up in my outputs by program (lookup227.py): of 284, 22
  are not there as written. They are four roundings of output figures (0.066, 0.466, 0.575, 0.641), your own 0.578,
  "more than 10,000" and the whole part of 12666 2/3, the two counts of the sealed list, which the shell gave, two
  figures read from the print (330 and 4.580), and times, dates, page and line numbers and the numbers of the
  checks.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit. The two words I
  avoid: none. Non-ASCII: none. No line over 118 columns. The names pass on rep/ and on a copy of the report gave an
  empty total both times.
- No process of mine is running; my error files are empty.
- No cut of a scan, no reading file and no page text is in rep/.

Counts: REQUIRED 10, SUGGESTED 12. Finished 08:10 UTC, 15 December 2026.

FINISH 22
