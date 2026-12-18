# The discovery series: Molyneux's and Bradley's observations at Kew, 1725-27, as Auwers tabulated them in 1869, made again

The sheet as sealed. Its draft (`sheet/sheet-draft.md`, fingerprint 76331d5251b4c44c, taken 2026-12-17T01:36:52Z, before I had opened any
typing) is kept beside it unchanged; the lines and their odds below are the draft's, word for word, except where this sheet says so.
This text was finished at 01:57 UTC, 17 December 2026 (the shell's clock).

## The question
Bradley's twenty years at Wanstead, as Busch tabulated them, give the constant of aberration a third of a second short (my pages of 21
and 22 December). The observations in which he found the aberration were made earlier, at Kew, with Molyneux's telescope. Arthur Auwers
reduced them in 1869 (Monatsberichte, pp. 611 to 646) and found 20.385, give or take 0.07 (probable error), with the screw's value fixed
from later catalogues: no shortfall. Does his printed table give his answer again; and what does it give with today's reckoning of the
star's place and a screw fixed from today's star places?

## What I had seen when the odds were set (the draft's list, unchanged)
- The whole prose of his paper in a machine-read layout text (`lit/auwers1869-layout.txt`): the instrument, the screw (16.868 by
  Graham's dimensions; 16.973 used in his table; 16.9367 +- 0.0216 as he fixes it from tau Persei less gamma Draconis, 286.35 by
  seventeen catalogues against 287.04 +- 0.32 measured), the form of his table and equations, the weights, his sums for the 87, 11 and 5
  equations ([aa] 70.250, [bb] 31.070, [cc] 34.460, [ab] -16.976, [ac] -24.698 ... as the machine text has them, with doubtful
  characters), his results: with a term in the time, correction of the constant +0.0165 (?), parallax +0.0980, the term 0.1128; without
  it, -0.0163 or -0.0168 (the machine text has 0163; 20.4451 less that is not his printed 20.4283) and +0.0919, the sum of squares
  27.3223, the mean error of weight one 0.5230; the constant 20.4283 +- 0.0678 at 16.973 and 20.3851 +- 0.0725 with the screw fixed;
  his other solutions (Busch's 64 equations 20.4650 and 20.4212; all 92 unweighted).
- On the scan: two sentences on the days (pp. 617, 625); the layout of one table page at 70 dpi and of the four equation pages at 45
  dpi; the top of one band of the first table page at full size (four rows of December 1725).
- NOT seen: any typing; the equations' figures; the table beyond those four rows; Molyneux's register in Rigaud (pp. 116 to 193).
- From my own earlier work: gamma Draconis at Wanstead by Bradley's own reduction gives 20.05 (the day mended); Hipparcos places and two
  sets of proper motions for gamma Draconis and tau Persei are in `~/wanzero` (they differed by some tenths of a second over 261 years
  for the 23 stars together; I have not looked at these two stars' difference).

## What I have seen between the draft and the seal
1. **The typings, held to each other** (`src/gather.py`, `type/compare.out`): the two typists of each page agree in every figure once
   two matters of form are set aside (a full stop after the day; the running head's year). His first table is on printed pp. 618 to
   623 (124 rows: gamma Draconis 92, tau Persei 9, 35 Camelopardi 12, the star in Ursa Major 5, two small stars 3 each); the equations
   on pp. 626 to 628 (108: 92, 11, 5; weights 1 in 76, a half in 14, a quarter in 13, nought in 5). A stroke in the table's column of
   the day (12 rows) is "the same day as the line above" and is carried down. One row of the table does not add up (gamma Draconis,
   7 September 1726: -16.77 less -17.73 is 0.96, printed 1.06; the equation has 1.05). One row's equation is not the table's figure
   (25 May 1726: B.-R. -0.60 with the remark "too small?", the equation +0.13). The equation's day is one less than the table's in 17
   rows of gamma Draconis and 1 of 35 Camelopardi (his "partly civil" days set by the astronomer's reckoning). The twelfth row of 35
   Camelopardi (11 February 1727, B.-R. -2.37) has no equation. I have looked at about fifty rows of the table in listings (date, the
   three figures, the remark): gamma Draconis runs from about +19 in February to about -18 in September, as it must.
2. **On the scan** (`look/`, pictures I do not publish): his sums on p. 629 and his solution on p. 630. The figures the gate is held
   to are these, read there and not in the machine text: correction of the constant **-0.0163** (weight 27.609, mean error 0.1005),
   parallax **+0.0919** (weight 25.478, mean error 0.1046), sum of squares 27.3223, mean error of weight one **0.5280** (the machine
   text had 0.5230); [bb] 31.070, [cc] 34.460, [bc] +3.078 for gamma Draconis' 87 equations. His 20.4283 is 0.0005 less than
   20.4451 - 0.0163; I do not know why.
3. **By a slip of my self-check** (`out/check.out`, its last line but one): it printed the catalogue's difference of the two stars at
   1726.0 to a tenth, **286.1**. That is line S1's own figure. The odds of S1 (0.45) were set at the draft, before; at the seal I know
   that S1 holds.
4. **His p. 636, read after that**: what the measured difference is out by, he lays on the arc the screw in fact measured, 323.0
   seconds (19.03 turns), not on 287.04. When I drafted S2 I had the plain ratio in mind (16.973 x difference / 287.04), which is
   wrong: the bringing of each observation to 1726.0 is reckoned, not measured. With 286.1 the screw is near 16.917 by the ratio and
   near 16.924 by his form: one side and the other of S2's lower edge. **S2 is therefore no forecast any more**: the program judges
   it in his form and tells the ratio beside, and I do not enter it in the tally. K3 and K4 use his form; of K3 I know only what the
   screw contributes (a factor near 0.997), not the constant it multiplies.
5. **The two sets of motions I hold for these stars differ**: gamma Draconis moves in declination by -23.05 thousandths of a second a
   year in the Hipparcos catalogue and by -19 in the Bright Star Catalogue; tau Persei by -4.53 and -5. Over 265 years that is 1.2
   seconds in the difference of the two stars (about 287.3 with the older motions against 286.1), more than the 0.69 by which his
   measured difference is out. The lines stay as drafted (Hipparcos); the program tells the other beside; which motion to believe
   over 265 years is a question for after the run. tau Persei is also a pair of stars that eclipse each other every four years, so a
   motion measured over three years may carry some of the orbit.
6. His 287.04 +- 0.321 is a probable error (0.43 and 0.21 as mean errors of the two means make 0.48; times 0.6745 is 0.32). In K4's
   range the screw's part is reckoned as a mean error: his 0.321 / 0.6745 and the Hipparcos catalogue's own ranges of the two motions
   over 265 years, together, on the arc of 323.0.
7. NOT seen: any figure of today's reckoning on his table (K1, K2, K3, P). The self-check (`out/check.out`) is on made-up tables
   only: planted values come back (and, in a trial of 120 tables outside the study, the constant comes back within its range: 20.495
   +- 0.008 for 20.50).
8. A later paper of his on this series: one search of the web found none; the paper's own text has no list of corrections. ONE COPY
   of the print is in hand (the scan I fetched for the page of 22 December).

## The gate, tried before the seal (my rule 137), FAILED
`kew.py gate` (`out/gate-first.out`, the first trial; `out/gate.out`, the same with the mended figures beside): from the equations
as printed, the correction of the constant comes out -0.0063 (his -0.0163) and the parallax +0.0844 (his +0.0919); of the nine sums
for gamma Draconis five stand off his by 0.02 to 0.33. **Line G fails, and goes into the tally as failed at its 0.55.**

The cause (`src/gatefind.py`, `out/gatefind.out`): I tried 143 single changes and all 10,153 pairs of them (an equation's n set to
the table's B.-R.; a sign turned; the weights of two neighbours changed over). Exactly one pair brings every one of his nine sums
within 0.02, and it brings them within 0.006:
1. **25 May 1726**: the printed equation has n = +0.13, the same as the line below it (27 May). His table has B.-R. -0.60 for that
   night; his sums used -0.61.
2. **15 and 18 September 1726**: the print gives the weights 1 and 1/2; his sums used 1/2 and 1. (The table's remark on the 15th
   is "G. Zu noerdlich?", on the 18th "unruhig".)
Both places read on the scan: the print is as typed. His own printed sums, solved by my program, give his printed solution to the
last place. So his sums and his solution agree with his table, and the printed list of equations carries two faults. They are
written into `data/faults.tsv`; `data/eq.tsv` stays as printed.

**What follows for the other lines.** The gate was there to tell me whether I understand his table. With the two faults set right
his solution comes out (correction -0.0161, parallax +0.0921, mean error of weight one 0.5280): I take it that I do. So the lines
are tried, on the weights as his sums have them (the only part of the two faults that touches today's reckoning; the constant with
the printed weights is told beside). They are entered in the tally with the mark "after a failed gate, mended": the checker is asked
whether they count.

## Whose hand the columns are in (rule 140)
Every figure here is Auwers's: the "observed" distance is his turning of Molyneux's and Bradley's screw readings into seconds at
16.973, with his corrections for the plumb line; the reckoned column is by his elements (constant 20.4451); the equations' days are
his setting of the register's days. I have not opened the register (Rigaud, pp. 116 to 193). So this study can say what his table
gives by today's reckoning, not what the register gives.

## The data
His first table (printed pp. 618 to 623: date, star, the southern distance observed and reckoned, B.-R., remarks) and his equations of
condition (pp. 626 to 629: date, n, b, c, tau, weight), each page typed by two fresh typists. Rows check themselves: observed less
reckoned is B.-R.; n is B.-R. (less the proper motion for gamma Draconis); the weighted sums of the typed equations must give his
printed sums.

## How the program reckons (fixed here; `src/kew.py`)
- **The gate**: his 108 equations with his weights (a stroke is weight one; weight nought leaves the row out), least squares for a
  constant to each of the three stars, the correction of the constant on b, the parallax on c for gamma Draconis only; told both as
  printed and with the two faults of `data/faults.tsv` set right.
- **Today's reckoning**: gamma Draconis (92 rows, 87 with weight) and 35 Camelopardi (11) only: the star in Ursa Major is not in my
  catalogue and its five rows are left out. The observed column of the table as printed (also in the two rows named above), the
  equation's date, and the weight as his sums have it (15 September 1726 a half, 18 September one); the instant is the star's passage in the day from noon of that date (old style, Kew 0.29 degrees
  west); minus the observed distance, less today's precession, proper motion and nutation since the star's first row, is fitted by a
  constant to each star, the constant of aberration times today's aberration in declination for one second, and a parallax for gamma
  Draconis. "Morning rows" for K2 are those whose passage falls between midnight and noon of the civil day.
- **The screw**: Hipparcos places and motions of the two stars, carried to the beginning of the year 1726 and to the mean equator of
  that date with the precession of 2006; the screw = 16.973 x (1 + (difference - 287.04) / 323.0).

## The one thing that could sink most lines (priced 0.30)
That I cannot make his own solution again from his printed equations to the figures he prints (a misprint in an equation, a weight I
read wrongly, a convention of sign): then every later line stands on a table I do not understand. That is the gate.

## The lines (the draft's words and odds)
- **G (0.55), the gate.** From the typed equations with his weights: the correction of the constant and the parallax of his solution
  without the term in the time, each within 0.003 of his print, and his [bb], [cc] and [bc] for gamma Draconis within 0.02.
- **K1 (0.60).** Today's reckoning in place of his reckoned column (my star places, today's aberration, nutation and precession, the
  days as his equations have them), the same weights, the same unknowns: the constant at 16.973 comes out within 0.05 of his 20.428.
- **K2 (0.50).** The same with each morning observation a day earlier and a day later than his day (two trials): the constant moves by
  less than 0.03 either way from K1's. (If the days mattered here as at Wanstead it would move more.)
- **S1 (0.45).** The difference of declination tau Persei less gamma Draconis at 1726.0 from Hipparcos places and proper motions,
  carried back with today's precession: within 0.5 second of his 286.35.
- **S2 (0.50).** The screw's value from that difference and his measured 287.04 at 16.973: between 16.92 and 16.97 (his 16.937).
- **K3 (0.50).** The constant with today's reckoning and the screw so fixed: between 20.30 and 20.50.
- **K4 (0.55).** Its range (the rows' scatter by the fit, and the screw's part added) is 0.10 or more as a mean error: so the series
  by itself cannot tell 20.50 from Wanstead's 20.2 at three of its ranges. (That is: (20.50 - 20.17) / range < 3.3.)
- **P (0.60).** The parallax of gamma Draconis in today's reckoning comes out within two of its ranges of nought.
Lines hanging together: K1, K3 on the gate; K3 on S2 and K1; S2 on S1.

## What goes into the tally
G as FAILED at 0.55 (tried before the seal). K1, K2, K3, K4, P at the draft's odds, marked "after a failed gate, mended". S1 at the
draft's odds, marked "seen to a tenth between draft and seal". The checker is asked which of the marked rows count. S2 not entered.
