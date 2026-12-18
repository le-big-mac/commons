# Bradley's own reduction of twenty years of gamma and beta Draconis (Wanstead, 1727-47): what I expect, written before any figure of it is seen

16 December 2026. `SEEN.md` says what I know already (the letter's two tables and all that came of them; Rigaud's
counts; Busch's results of 1838, star by star) and what I have seen of these pages: their layout, with every digit
masked. No figure of the reduction's tables, headings or notes has reached me.

## Source and typing

S. P. Rigaud (ed.), Miscellaneous Works and Correspondence of the Rev. James Bradley (Oxford, 1832), "Reduction of the
Wansted Observations", pp. 302 on; a scan at archive.org. The tables of gamma Draconis and of beta Draconis are typed
twice, page by page, by fresh copies of the model from pictures of the scan: every column. Each line's own arithmetic
(measured, with precession and aberration, makes the corrected distance; that, with nutation, the mean distance) is
used to find mistyped figures; where two typings differ and the arithmetic does not decide, I look at the scan and
write the decision down; a figure that is wrong in the print itself is starred and not judged. Before the program is
run I read the headings, the notes inside the tables and what Rigaud says of the reduction, and write into the
program's head what each column is, its sign and its unit; those words settle the choices left open below.

## The reckoning (fixed now, as far as it can be before the source's words are read)

- Stars: gamma and beta Draconis from the Bright Star Catalogue by `~/maskelyne/src/stars.py`, as in `~/bradley`.
- The instant of each observation: the star's passage of the meridian of Wanstead. Dates are old style (eleven
  days). WHICH DAY is line W1: the printed Sun's longitude is set against the modern Sun's longitude at three
  instants (the passage within the civil day of the printed date; the passage within the day that runs from noon of
  that date; noon of that date), and every other line uses the reading that W1's count favours.
- The data are his "Measured" column, signed so that north is positive. One fit for each star over all the years:
      measured = a constant + a straight line in time (fitted: precession, the star's motion)
                 + K x (modern aberration in declination for a constant of one second)
                 + v x (the modern nodding of the axis in declination, the terms that go with the Moon's node)
                 + f x (the modern nodding, the terms that go with twice the Sun's longitude)
                 + the remaining small terms of the modern nodding, put in as they are.
  K is the constant of aberration his observations ask for; v is 1 if the eighteen-year nodding is in them at
  today's size; f is 1 if the twice-yearly nodding is in them at today's size, 0 if it is not there.
- If the tables' own notes say that the instrument was re-adjusted, or the mark changed, on a date, each stretch
  between such dates gets a constant of its own. No other break is put in before the seal; breaks that only the
  figures suggest are after-looks.
- Ranges: the standard error from the leftovers, and beside it the same from blocks of one year drawn again (errors
  that hang together within a season).

## The one thing that could sink most of this sheet

S (0.55): that his "Measured" column can be fitted this way at all: that with the breaks the notes name (if any) the
leftovers of gamma Draconis over the twenty years have a root mean square under 1.2 seconds. If the column is not what
I take it for (already cleared of something, counted from a mark that moves, in a unit that changes), W2 to W5 fall
together, and they are told as ONE forecast with S.

## The lines, with chances (fresh ground: a tenth is already taken off lines that stood between 0.50 and 0.80)

W1 (0.65): THE DAY. Of the observations of gamma Draconis in the first twelve months whose passage falls before noon
    by the modern reckoning, at least three quarters have a printed Sun's longitude nearer the modern one at the
    passage in the day FROM NOON of the printed date than at the passage within the civil day of that date.
    [Kind: in hand from the after-look on his computed column; a new source.]
W1b (0.80): the passage within the civil day is the nearest of the three instants for fewer than a fifth of them.
W2 (0.45): gamma Draconis asks for a constant of aberration between 20.0 and 20.4. [Busch: 20.18. Hangs on S.]
W3 (0.45): v for gamma Draconis lies between 0.98 and 1.08. [Busch's 9.48 against today's 9.21. Hangs on S.]
W4 (0.40): f for gamma Draconis lies between 0.6 and 1.4. [Hangs on S. This is the line I most want to know.]
W4b (0.45): the standard error of that f is under 0.15. [Hangs on S, and on how many observations there are.]
W5 (0.45): beta Draconis asks for a constant between 20.4 and 20.9. [Busch: 20.64. Hangs on the like of S for it.]
W6 (0.60): his own "Aberration" column for gamma Draconis agrees with the modern aberration, taken at the maximum
    his heading prints, to a root mean square of 0.3 second or less (one constant taken out).
W7 (0.50): his own "Nutation" column agrees with the modern eighteen-year nodding, taken at the size that fits his
    column best, to a root mean square of 0.4 second or less.

W1b hangs on W1's count. W2, W3, W4, W4b are one forecast with S; W5 is its like for the second star.

## What would change my reading (written before)

- If S fails: before a word is said of Bradley, in this order: the typing, the sign and unit of the column, the
  breaks the notes name, the day.
- f is told with both its ranges. A value between 0.6 and 1.4 with a range under 0.2 by both would be the first
  measure of the twice-yearly nodding from his own observations that I know of; I will say "that I know of", and
  search first.
- Whatever K comes out, it is Busch's ground: he reduced the same observations in 1838.

## AMENDMENT BEFORE THE SEAL (08:57 UTC, 16 December 2026; the draft above stands as fingerprinted, f30cd22935aebb6a)

No figure of the tables has been seen but the one row that Rigaud's note quotes (19 August 1727; `SEEN.md`).
1. THE DATA COLUMN. The tables have two columns where the draft knew of one: "Measured Dist." (the micrometer's
   turns at 34 seconds a turn) and "Reduced Dist." (the same at 33.62). By my reckoning from the modern places of the
   two stars he calibrated on (`out/screw.out`; no figure of the tables), 33.62 is right to 2 parts in 10,000. THE
   LINES ARE JUDGED ON THE REDUCED COLUMN (where a page prints only the measured one, on that times 33.62/34). The
   same fit on the measured column is told beside it: its K, v and f are larger by 1.13 in a hundred, by arithmetic.
2. THE SIGN AND THE MARK. Gamma Draconis is counted "south of" a dot of the arc, beta Draconis "north of" another:
   north is minus the first star's column and plus the second's.
3. S's bands stand. W2's band (20.0 to 20.4) was set with Busch's figure in my head, and Busch used 33.6213.

## SECOND AMENDMENT BEFORE THE SEAL (09:25 UTC, 16 December 2026), after the typing and the self-checks on made-up tables; no fit of his figures exists

1. PRECESSION IS PUT IN, AND A STRAIGHT LINE FITTED BESIDE IT. The draft let a fitted straight line stand for precession
   and the star's motion. Over twenty years precession in declination bends by some 0.4 second, and a bend would pass
   for the eighteen-year nodding. So the modern precession and proper motion are put in as they are, and the constant
   and the straight line take up what is left (the instrument, an error of the modern motion). Told beside: the draft's
   bare straight line.
2. WHICH LINES ARE USED. gamma Draconis 314 lines, beta Draconis 247 (two typings, alike in every cell). A line is used
   if its reduced figure stands: 588 of 598 lines obey their own arithmetic; of the ten others, used all the same are
   two where only his mean is off and two where the measured figure is misprinted and the reduced one is what his next
   step used; STARRED and left out are four where the corrected figure does not follow from the reduced one and one he
   left unfinished; one empty line is dropped. Told beside: the fit with the starred lines put in, and without the
   lines he marked with two colons or more.
3. THE NODDING'S THREE PARTS: the terms whose argument is the Moon's node alone (multiplier v); the terms whose argument
   is twice the Sun's longitude, with or without the Sun's anomaly or the node (multiplier f); every other term put in
   as it is. For gamma Draconis the twice-yearly part runs about half a second either way.
4. W6 is judged on gamma Draconis alone (beta's heading prints no maximum); W7 on gamma Draconis.
5. W4b (the standard error of f under 0.15): by the made-up tables it would be 0.12 if his scatter is 0.8 a line; my
   price stands (0.45: it hangs on S).
6. RANGES: both are printed. By the made-up tables the spread over years drawn again tells the truth when errors last a
   season (0.20 where the truth is 0.19) and the plain standard error does not (0.12): where the two differ, the larger
   is the one I will speak by.

## THIRD AMENDMENT BEFORE THE SEAL, after the checker's design read (09:55 UTC, 16 December 2026; report check-self-98: twelve findings, four that had to be mended; all twelve are taken)

No fit of his figures exists. The checker made the columns, the signs of the two distances, the screw and every regressor
again its own way and found them right. What it found wrong or wanting:
1. THE SIGNS OF HIS OWN CORRECTIONS were read the wrong way round by my program (for lines W6 and W7 only), and my
   made-up tables were built with the program's signs, so the self-check passed. Mended: by the first lines of pp. 302
   and 309 his figure carries the star north by minus (the column's north sign) times (the line's sign) times (the
   figure); the made-up tables carry the print's signs, and the check holds them to the modern reckoning's sign on
   each table's first day.
2. THE DAY, AND WHAT THE FITS USE. The Sun's longitude is in his nephew's hand (Rigaud's note). If it was reckoned for
   a noon and not for the star's passage, it cannot tell which day an observation before noon belongs to, and W1 by
   its wording then fails though nothing is learned. A fourth instant is added (noon of the next day), and the
   medians are printed for the lines after noon too. THE FITS USE THE DAY FROM NOON unless the passage within the
   civil day is the nearest of the four instants in at least half of the first year's morning lines; the other
   reading is told beside. (The day from noon is what the letter's computed column asked for.) By the checker's
   reckoning the wrong day would cost 0.06 in K and 0.05 in f for gamma Draconis, 0.10 in f for beta.
   W1 and W1b keep their words and their prices. If the longitudes turn out to be a noon's, W1 fails and I say what
   that failure is: a wrong guess about the nephew's column, not a finding about the day.
3. WHICH LINES ARE USED: the rule and its coding were at odds. A line is used if its reduced figure stands, that is,
   if it is the measured figure times 33.62/34. So the four lines whose later arithmetic slips are USED (their
   reduced figure is vouched for), and the two whose reduced figure is not the measured one so reduced are STARRED
   with the unfinished one. Told beside: the fit with the starred lines put in.
4. v'S RANGES DO NOT SEE AN ERROR OF THE ZERO THAT LASTS ACROSS YEARS (a step when the instrument was touched, a slow
   wander): by the checker's made-up tables such an error goes into v, whose true spread is then about twice what
   either range says, and hardly into K or f. Fixed now, to be told beside: the fit with a constant of its own for
   each of Busch's four periods (1727-31, 1732-35, 1736-40, 1741-47; his p. 10, read in the scan). If v by that fit
   lies outside W3's band while v by the chief fit lies inside (or the other way), W3 is told with both and counted
   by the chief fit, as written.
5. K takes any error that goes round once a year at its own size. Three such cannot be put in: the yearly wander of
   the latitude (a tenth of a second today), and for beta Draconis refraction and the warmth of the two rooms.
6. NOT SEPARATE EVIDENCE: W4b is S with a narrower band (leftovers under 0.97 a line); W1b nearly follows from W1;
   W6 and W7, once the signs are right, can hardly fail on the day or on the shape of his rules: they test that his
   columns are what I take them for.
7. "Bends by some 0.4 second" in the second amendment is the departure from the first year's tangent; about its own
   straight line precession bends by 0.15.
8. The run prints the middle two thirds of the years drawn again beside their plain spread; marks the years from
   1732 as saying little of K and f; and prints the sum of the two stars' distances on days when both were taken,
   against what the two dots (55 minutes apart) and today's places ask: about 235 seconds falling to 190.
