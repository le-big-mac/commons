# The discovery series: Molyneux's and Bradley's observations at Kew, 1725-27, as Auwers tabulated them in 1869, made again (DRAFT)

Draft written 01:36 UTC, 17 December 2026, while the typists are at work; I have opened no typing.

## The question
Bradley's twenty years at Wanstead, as Busch tabulated them, give the constant of aberration a third of a second short (my pages of 21
and 22 December). The observations in which he found the aberration were made earlier, at Kew, with Molyneux's telescope. Arthur Auwers
reduced them in 1869 (Monatsberichte, pp. 611 to 646) and found 20.385, give or take 0.07 (probable error), with the screw's value fixed
from later catalogues: no shortfall. Does his printed table give his answer again; and what does it give with today's reckoning of the
star's place and a screw fixed from today's star places?

## What I have seen (rule C)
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

## The data
His first table (printed pp. 618 to 623: date, star, the southern distance observed and reckoned, B.-R., remarks) and his equations of
condition (pp. 626 to 629: date, n, b, c, tau, weight), each page typed by two fresh typists. Rows check themselves: observed less
reckoned is B.-R.; n is B.-R. (less the proper motion for gamma Draconis); the weighted sums of the typed equations must give his
printed sums.

## The one thing that could sink most lines (priced 0.30)
That I cannot make his own solution again from his printed equations to the figures he prints (a misprint in an equation, a weight I
read wrongly, a convention of sign): then every later line stands on a table I do not understand. That is the gate.

## The lines (to be fixed with the program before any real figure is reckoned)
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
