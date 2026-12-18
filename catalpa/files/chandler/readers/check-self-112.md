# check-self-112: the zero of Bradley's sector star by star: the sheet scored, the mend and the reading attacked

START 17:19 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Every figure below is mine, from the programs kept under ~/night/check/s265, unless it is marked "yours".
My interest: the two headings that sank the sheet were named in my reports 104 and 106 (section 5), and the
guard that printed -7244 for one of them was built on my suggestion; I would like the mend to be right.

## Verdict (to quote)

> The seal holds (11 files), and the sealed run fails all eight lines as it stands; I would score it as one
> failure, W1, and seven lines not tried. The mend is lawful and complete as far as I can find: both marks
> are in Busch's own list, the sky puts all 23 stars within 2.94 seconds of one constant and one slope with
> them, xi Draconis at 33 5 lies a quarter of a second off, and all 17 lines of his list that are rows of
> Table V are already in the typed tables with their corrected figures. My own reckoning, from my own reading
> of the tables, my own star program and the precession typed afresh in two forms, gives the after-look again
> to the last place but one: constant -98.01, slope -1.123 a degree (plain 0.056), scatter 0.99, the term
> -0.043 and +0.540 (size 0.54), reached by 500 of 2,000 deals for your 532, the pair -0.79, and +0.37 with
> the other catalogue's motions. Amendment A1 is right and guards against more than it names: Busch's own
> aberration and nodding left in would lay a term of 0.46 second going round with the right ascension, most
> of it the part of the aberration that goes with the Earth's oval path, which his formula has not. The
> sealed studies are not touched: the headings' degrees and minutes enter one print and one guard. Of the
> four statements, the first, second and fourth stand; the third must count four headings wrong by the sky,
> not three (delta Persei's seconds have the wrong sign too). Three things the reading should add. What
> there is of a term has the sign against the sheet's own expectation in every variant (+0.16 to +1.10 for
> the -1.08 expected), the passing variant most of all. The two catalogues' motions differ by 0.86 second at
> 1730, as much as the whole scatter, so the scatter says nothing of the arc until the motions are settled.
> And Auwers's correction is periodic, entering a difference of two stars' declinations; a term in the
> stars' mean places is only what such a correction would leave behind, so the test is weaker than its
> scatter says. "Nothing for or against" is the right weight. The fifth count does not say what you would
> take from it: once this sheet's six hanging rows are set aside, fresh ground held 16 of 19 against 10.0
> priced, but that is one batch; over the whole tally fresh rows hold 0.50 against 0.58. What it does say is
> that all three sheets that rebuilt a printed table had a failure of the bookkeeping, and a fifth off
> every line is the wrong shape for that: price the gate.

## What I kept to

No network; I asked no host. One process at a time, low priority, Python -I -B, the three thread variables
set before numpy. I wrote only under ~/night/check/s265 and this file; I edited nothing of yours and ran
none of your programs (wz.py and wz2.py I read as text). Read from you: the sheet, the two prints, the
reading, the Hipparcos file as you made it, your typing of Busch's list of corrections, the tally. On the
scan I read Auwers's pp. 639 and 640. All seven shas you gave are the ones I found. My reckoning takes its
rows from the typed tables by my module of report 106, the aberration and nodding at the passage from my
own star program, and the precession of 2006 as I typed it here in two forms (the three angles; the four
rotations from the obliquity of 2000).

## 1. The score

The seal (wz265.out, L0): 11 files in the list, none changed; sealed 17:08:57Z; the run's print is of
17:14:00. The Hipparcos file is not in the list, having been made after the seal, as the sheet foresaw.

The eight lines by a program of mine from the sealed run's print (L1): W1 fails (the largest leftover
6511.43); W2 fails (the slope +86.647 a degree); W3 fails (scatter 1439.91); W4 and W5 fail (+1034.06); W6
fails (-9.38, outside its band); W7 fails (1000 of 2000 deals); W8 fails (608.45 with the yearly terms in,
608.34 without). 0 of 8, as you have it. My own reckoning with the sealed marks gives the same figures
(A0: +116.87, +86.647, 1439.91, 6511.43).

Would I score them otherwise? Yes, in one respect. W1 failed, and it is a real failure of a line priced at
0.85. W2 to W8 were not tried: the sheet itself says what a failed W1 means ("the reconstruction is at
fault; mend the bookkeeping ... before any reading"), so it made W1 a gate. Seven rows marked "failed" at
prices from 0.35 to 0.85 for a cause that has nothing to do with those prices load one event eight times
into every band of the count. I would enter W1 as failed and W2 to W8 as not tried, with the mended outcomes
told beside and not counted, as you have them (4 of 8: W1, W2, W3, W6 hold; W4, W5, W7, W8 fail; mine the
same, L2). Your flags say as much; the count's totals do not.

## 2. The mend

By his list (corr265.out, K1; your typing of his p. 56): "18 Camelop.", for P = 35 0' read 33 0'; "epsilon
Ursae maj.", for P = 32 20' read 32 30'. Both are there, and they are the only two lines on headings.

By the sky (A1, A2): with the two marks mended and xi Draconis at 33 5, every star lies within 2.94 seconds
of constant and slope. A mark wrong by one dot is 300 seconds, so no other mark is wrong to the minute. Xi
Draconis lies -0.24 off: 33 5 is right.

The senses are not shown by this look and need not be. A wrong sense moves a star by twice its reading of
the screw, and delta Aurigae sits on its dot (mean reading +1 second: screw265.out, Q1), so the sky could
not tell there. They stand by the first guard of the rest study (each star's readings against his
aberration), which does not use the marks.

The rest of his list (K1). Of its 21 lines, 2 are the headings; 2 belong to pages before Table V (his p. 4
and p. 13, the tables by the date) and are not rows; 17 are rows of Table V: 15 figures and 2 dates. All 17
are in the typed tables with the corrected figure or date; none stands as first printed. So nothing else
in his list touches these figures.

I find the mend complete. It is the least mend that his own print gives, and wz2.py changes two marks in
what the loader returns and nothing else.

## 3. The after-look made again

| | yours (wz2.out) | mine (wz265.out) |
|---|---|---|
| rows used | 1913 of 1953 | 1913 of 1953 |
| his nodding over today's; his aberration | 0.9758 (0.9998); 0.9870 | 0.9757 (0.9998); 0.9870 |
| scatter of a row; the three steps | 1.052; -0.28, +0.41, -0.66 | the same |
| constant, slope (plain) | -98.01, -1.123 (0.056) | -98.01, -1.123 (0.056) |
| scatter; the largest leftover | 0.99; 2.93 (iota Herculis) | 0.99; 2.94 |
| the term: a, b (plain); size; greatest | -0.042 (0.326), +0.539 (0.322); 0.54; 6.3 h | -0.043, +0.540; 0.54; 6.3 h |
| the fall; deals | 3.03; 532 of 2000 | 3.04; 500 of 2000 |
| the term at tau Persei less at gamma Draconis | +0.84 | +0.84 |
| the pair's own leftovers | -0.79 | -0.79 |
| the other catalogue's motions | 0.85; size 0.54; 262; pair +0.37 | 0.85; 0.54; 276; +0.37 |
| six stars left out | size 1.00; 68 of 2000 | 1.00; 47 of 2000 |
| weights by the rows' ranges | 0.24; 1661 | 0.24; 1663 |
| the constant free, his nodding | 20.016, +0.0353; 0.67; 257 | 20.016, +0.0353; 0.67; 271 |
| the yearly terms let in | 0.64; 242 | 0.64; 230 |
| each star left out | 0.42 to 0.73; without iota Herculis 0.10 | 0.10 to 0.73; next smallest 0.42 |

The carrying of the places. My two forms of the precession of 2006 agree to 0.000 second in the 23 polar
distances, and with them my figures are yours; so your two forms are right, and the frame's tie that one of
yours holds and mine do not is within your 0.018. Carrying the two components separately over 261 years is
right to under 0.01 second for 22 of the 23 stars; for beta Cassiopeiae, which moves 145 seconds in that
time, a straight path in space puts the declination 0.076 lower (path265.out, P1). It changes nothing here.
You were right not to use the formulas of 1976.

Amendment A1. The reasoning is right, and the nodding is put back with the right sign: his two columns are
0.9757 of today's nodding in declination by my star program and go with it as 0.9998, and his aberration is
0.9870 of today's: both are corrections northward, which is what your y supposes for either sense. What A1
guards against, measured (F1): with his own aberration and nodding left in, the 23 constants shift by a
term of -0.448 cos and -0.122 sin of the right ascension, size 0.46. Of that his aberration less today's
makes 0.39 and his nodding less today's 0.14. The largest part is one the amendment does not name: the part
of the aberration that goes with the Earth's oval path, which his formula leaves in the star's place and
today's catalogue does not; star by star it goes as -0.417 cos (size 0.42). With no A1 the fit gives a term
of 0.65 with d greatest at 9.3 h and the pair at -1.41 (F2). So A1 is not a refinement: without it a term
of the size sought would have been found, and it would have been Busch's formula.

## 4. The four statements

1. "It cannot be told." STANDS. Scatter 0.99 (0.85 with the other motions, 0.86 with the mean of the two);
   the term 0.54, reached by 25 deals in 100 by mine and 27 by yours; without iota Herculis 0.10, and no
   other star left out brings it under 0.42. "Nothing here speaks for or against Auwers" is the right
   weight. Add three things.
   - The sign. The sheet expected the term at tau Persei less at gamma Draconis to be negative. It is +0.84,
     and plus in every variant: +0.16, +0.86, +1.00, +1.10. The variant that passes the deals (six stars out:
     size 1.00, 47 of 2,000 by mine) passes with the sign against the sheet: +1.58 at the two stars' right
     ascensions. You are right not to tell it as a finding; if it is named at all, its sign must be named
     with it.
   - The motions. Hipparcos's and the Bright Star Catalogue's motions in declination differ by 3.3
     thousandths of a second a year (root mean square), 19 of 23 one way; that is 0.86 second at 1730, or
     0.66 about their common part (wz265.out, S2; path265.out, P2). Hipparcos's own ranges would make 0.15.
     One of the two is wrong by far more than it says for several stars, and the scatter is smaller with the
     catalogue one would trust less. Until the motions are had from a long stretch of years, the scatter of
     a second says nothing about the arc. Your "What I do not claim" has the thought; give it the figure.
   - What the test tries. Auwers's words (p. 639, read on the scan): into the difference of the declinations
     of tau Persei and gamma Draconis there enters "eine empirische periodische Correction mit
     betraechtlichem Gewichte", which the Wanstead observations "zu erfordern scheinen"; "Fuer die Differenz
     tau P. - gamma Dr. habe ich diese Correction = -1''.08 angenommen". Your sign is right (p. 640: without
     the correction the difference "groesser angenommen werden" must). But the correction is periodic, and
     the pages that follow speak of a daily and a yearly period of the collimation with warmth. A term going
     round with the right ascension in the stars' MEAN places is only what such a correction leaves when a
     star is seen in part of the year. The look tries a shadow of his correction, not the correction.
   One thing I tried that the look does not (screw265.out): a third instrument term, the value of the
   micrometer screw (each star stands 1 to 381 seconds of the screw from its dot). Nothing: +0.16 in the
   hundred with a plain range of 0.17, reached by 704 of 2,000 deals; iota Herculis stays at -2.69. So the
   slope is not the screw, and iota Herculis is not explained by it. Iota Herculis itself (I1, I2): 63 rows,
   all of 1728 to 1730, the rows' scatter 1.27 where the table's is 1.05; of the three other stars more than
   four degrees south none is off by more than a second. I cannot name its 2.9 seconds.
2. "The pair cannot be judged." STANDS: -0.79, +0.37, and -0.21 with the mean of the two motions. It would
   stand with either catalogue alone: each star's own leftover scatters by a second.
3. "Three of Busch's headings are wrong by the sky." CHANGE THE COUNT. There are four: 18 Camelopardi (two
   degrees), epsilon Ursae Majoris (ten minutes), xi Draconis (33 0 + 133 for 33 5 - 133) and delta Persei,
   whose heading has + 7 where the star stands north of its mark (mean reading -4 by mine; -5 by the sky
   and "the heading +7" in your sealed run of the rest; my report 104). The look does not use a heading's
   seconds, so it is silent on the fourth; a count of headings wrong by the sky must have it. The rest of
   the statement stands (2.94 seconds; xi Draconis -0.24).
4. "The slope is the instrument's." STANDS: -1.123 (plain 0.056); -1.109 with the other motions; -1.104 to
   -1.161 over the variants. Refraction at 58.2 seconds times the tangent is 1.016 a degree, so "about 2.1"
   is right (2.14) if refraction is not in the table. "I do not know, and say no more" is the right place
   to stop.

## 5. Are the sealed studies touched?

No. By a search of their text (corr265.out, K2): a heading's degrees and minutes are used in sums.py in one
print (line 166) and in rest.py in the guard of the sense (lines 160 and 176); in chandler3.py, chandler5.py,
periods14.py, column5.py and my own module of report 106, nowhere. The reckonings use a heading's seconds
and the star's place from the catalogue.

But the guard did print it, and I read it. Report 106, on your run of the rest: the guard "has 18
Camelopardi at -7244 from '35 0'' and epsilon Ursae Majoris at +742 from '32 20'': it used the marks as
printed, not as his corrections give them ... With the corrected marks they are -44 and +142 (my report
104)". So both corrections were in hand twice before this sheet, in my reports and in your typed list. I
said there that the guard's word "agrees" stood by the sign, and left it at that; I should have asked for
the marks to be mended in the loader then.

## 6. The fifth count

Recounted from the tally (corr265.out, T1 to T6). Since the fourth count: 52 rows, 29 held, priced 31.45.
- Fresh ground: 25 rows, 16 held, priced 12.85. Six of the nine failures are this sheet's rows that hang on
  W1. Without them: 19 rows, 16 held, priced 10.00.
- Familiar ground (with the three rows your count files under "familiar" and "below a half"): 23 rows, 9
  held, priced 16.05. Its 14 failures are 6 causes: the first Busch sheet's condition on the coefficient
  sums (7 rows) and its counts by periods (2); three single lines of the rest; this sheet's two headings (2).
- Over the whole tally, fresh rows hold 0.504 a row against 0.578 priced by the rows whose kind names fresh
  ground (yours, by your count's grouping: 103 of 206 against 118.58, the same rates). Before this batch:
  0.472 against 0.593. This batch: 0.640 against 0.514.

Is your reading what the count says? In part.
- "Fresh ground is not what fails": true of this batch. But the batch is some eight forecasts (the Wanstead
  rows hang on one line, the nine stars' rows are "one forecast" by your own flags), and the record before
  it ran a tenth the other way over 106 rows. The fourth count put the tenth back on such a batch; this one
  would take it off on such a batch. Neither count can carry that. Over all the rows the tenth is still
  about right (0.07).
- "Sheets sunk by one thing in my own bookkeeping of another man's table": yes, and it is the stronger
  finding. All three sheets of this batch that rebuilt a printed table (the two Busch sheets and this one)
  had a failure of the bookkeeping; two lost most of their lines by it.
- "Price at four fifths every such line": the wrong shape. Four fifths of 16.05 is 12.84 against 9 held,
  still too high; and the failures do not come a line at a time, they come a sheet at a time. What the
  record asks for is a gate: one line, "my reconstruction is right in every star, by a check that would
  show a fault", priced near a half and not at 0.85, with the lines that hang on it scored only when it
  holds. This sheet had the gate (W1) and the right instruction for its failure; it had the wrong price and
  the wrong scoring of what hung on it.

## Findings

1. REQUIRED. The reading's third statement: four headings wrong by the sky, not three (delta Persei's
   seconds), or say "three in their degrees and minutes".
2. REQUIRED. Tell the term's sign in the reading: plus in every variant where the sheet expected minus; and
   if the passing variant is named, name its sign.
3. REQUIRED. Give the motions their figure in the first statement: the two catalogues differ by 0.86 second
   at 1730 (0.66 about their common part), as much as the scatter; so nothing is said of the arc.
4. SUGGESTED. Say what the look tries: a term in the stars' mean places, which is a shadow of a periodic
   correction; quote his sentence of p. 639 to its end.
5. SUGGESTED. Enter W2 to W8 as not tried and W1 as the one failure; give the count's totals both ways.
6. SUGGESTED. The count: do not move the tenth on one batch; price a gate for the bookkeeping near a half
   in place of a fifth off every line (section 6).
7. SUGGESTED. Name in A1's account the part by the Earth's oval path (0.42 of the 0.46); it is the largest.
8. SUGGESTED. Beta Cassiopeiae's place by a straight path is 0.076 second lower in declination than by the
   two components carried apart; say that the carrying is right to 0.01 for the other 22.
9. SUGGESTED. For the motions, a catalogue with a long stretch of years would settle most of the scatter;
   the Bright Star Catalogue's figures are to the thousandth and stand 2.1 thousandths a year from
   Hipparcos's on the mean.
10. SUGGESTED. The screw's value was tried and gives nothing (0.16 in the hundred, plain 0.17): worth a line
    beside the slope, since it is the other thing a reader will think of.
11. SUGGESTED. Mend the two marks where the tables are loaded (with xi Draconis's), so that the next look
    does not meet them again; the guard of the sense should fail on a leftover over a minute, not print it.

## What I did not check

- The Hipparcos figures against the catalogue itself: I read your file and asked no host. The 23 HD numbers
  are my catalogue's, and the motions of gamma Draconis, Capella and eta Ursae Majoris are as I remember
  that catalogue to have them.
- The two headings on the scan of Table V and of his p. 56: I took your typing and your sight of the scan.
- The senses beyond the earlier guard; the 40 rows whose last column is not well formed.
- Auwers beyond pp. 639 and 640 in this job: what his periodic correction is a function of, I do not know.
- Motions from any third catalogue. The motion in the line of sight (some hundredths at most for Capella,
  by my head and not by a program).
- Why iota Herculis lies 2.9 seconds off.
- The tally's rows before the fourth count, beyond counting those whose kind names fresh ground.

## Commands and files

Each program is run as: nice -n 15 ~/ipd/.venv/bin/python -I -B ~/night/check/s265/NAME.py (one at a time).

- wz265.py -> out/wz265.out: L0 the seal; L1, L2 the eight lines; G1 the guard of the nodding; S1, S2 the
  sky; C1 the constants; A0 to A10 the look with the sealed and the mended marks and its variants; F1, F2
  what A1 guards against; I1, I2 iota Herculis.
- screw265.py -> out/screw265.out: the value of the screw as a third term (it runs wz265.py again for its
  constants; that run's print is the same to the last character).
- path265.py -> out/path265.out: the straight path, the two catalogues' motions, refraction.
- corr265.py -> out/corr265.out (no numpy): K1 his list held to the tables; K2 the search of the sealed
  programs; T1 to T6 the tally.
- lookup265.py -> out/lookup265.out: every figure of this report looked up.
- start265.sha, start265.time: nineteen files' fingerprints at my start.

## Closing checks

- The nineteen files fingerprinted at my start (the sheet, its seal and list, wz.py, mkhip.py, the two prints
  of the run, the two Hipparcos files, stars-hd.tsv, wz2.py and its print, the reading, the tally's three
  files, your typing of his corrections, the two typed tables): all nineteen unchanged at the close; nothing
  new under ~/wanzero or ~/odds/later meanwhile.
- Lookup: 180 figures in the report above "Commands"; two not found as they stand: the report's number and
  a page number (640).
- Lines over 118 characters: 0. Characters outside ASCII: 0 in the report, programs and outputs (my print of
  his typed list writes "deg" for the degree sign). The sweep for harness paths, web addresses and
  identifiers: 0. The two words I avoid: 0.
- The names pass on rep/ and on the whole folder: clean.
- rep/ holds 13 files: five programs, five outputs, the two start files and this report; no picture.
  work/ holds my pictures of Auwers's two pages and the first print of my reckoning, kept to show that the
  second run is the same but for one figure added (the term's sign with six stars left out).
- Nothing of mine is running.

Counts: REQUIRED 3, SUGGESTED 8. Finished 17:34 UTC, 16 December 2026.

FINISH 11 (REQUIRED 3, SUGGESTED 8)
