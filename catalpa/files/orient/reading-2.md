# The reading after the checker's attack (reading-1.md was the first; check-orient-2.md took it apart)

5 December 2026. Of the twelve sentences of the first reading the checker let one stand, changed nine, and two fell (2 and 9). Every figure below that is
not in the sealed output is from `after/look3.out`, where I reckoned the checker's figures again with my own program; where a figure is the checker's
alone it says so. Everything beyond the sealed lines is a look made after the scoring.

**The sealed lines.** Twelve of twenty-one held. The nine that failed, with what each had asked:

- A3 (the saint slope's p at 0.01 or less): p 0.87. Nothing there.
- B3 (every country's peak north of east): Croatia, Denmark and Italy lie at or south of east.
- B5 (no country within 3 degrees of the Easter-sunrise mean): Belgium and Hungary come within it.
- B6, B7 (the offset grows with latitude): slopes -1.1 and -0.2, with ranges of about 12 either way.
- B8 (the peak broader north of 55 than south of 45): 10.8 against 17.6, the other way.
- B11, B12 (the sunrise law fits the cells better than one offset): it fits no better (9,020 against 8,868), and does so in 3 of 10 drawings of countries.
- C1 (England's west and east differ by 4 degrees or more): 3.9.

1. **The patron saint's day leaves no trace over all.** 56,223 usable outlines have a name that gives one of the sixteen feasts. The slope of axis on the
   saint's sunrise direction is -0.0012, where dealing the saints again gives a scatter of 0.0033; summer feasts less winter feasts is -0.04 degrees
   (scatter 0.22). One church in a hundred set on its saint's sunrise would give a slope of +0.010, and on its sunset -0.012 (the checker's planting), so
   either alone is under about one in a hundred. The sealed test cannot see the two together (they cancel); a second test made afterwards, which can, puts
   them together under about one in eighty (-0.011 where the scatter is 0.007). The bound is weak for feasts near the equinoxes (Michael, the Assumption,
   Lawrence, Bartholomew: a quarter of the rows), and in small countries.
2. **Two countries of sixteen show a small slope in the sunrise sense, and I leave it open.** The Netherlands +0.080 on 342 rows (p 0.007 as sealed; 0.007
   to 0.015 with other dealings) and Great Britain +0.016 on 6,657 (p 0.015). Britain's does not go away when the saints are dealt inside finer cells
   (+0.014, p 0.03; inside one-degree squares +0.015, p 0.02), so it is not Britain's west-east difference, as I had guessed; the checker found that no one
   feast carries either. Two p's that small among sixteen come by chance about once in forty; against that, the sixteen slopes together are within chance
   (p 0.11, the checker's sum) and ten of them are negative, and the 0.015 was picked after the p's were seen. In Britain it would be about one church
   in sixty.
3. **Half of the usable outlines belong to a peak about east, and the peak leans north.** Its top lies between due east and some 2.5 degrees north of it,
   by how the histogram is smoothed (0.3 to 0.8 by my running mean, 0.9 to 2.7 by the checker's). It leans: 56,585 outlines lie 10 to 40 degrees north of
   east and 40,398 as far south, ten for every seven. So the centre of a normal curve fitted to it is 3.7 degrees north (3.0 to 4.3; 3.6 with no model),
   with an s.d. of 15.5, and the fit misses the shape: a sharper top and hollower shoulders than a normal curve. On the top sits a small spike: 9,733
   outlines within one degree of due east where the next two degrees either side would give 8,034. I cannot say what the spike is; 300 outlines stand at
   90.00 exactly. The other half of the outlines lie nearly evenly round the compass.
4. **The countries differ, mostly in how far the peak leans.** By the fitted centre they run from -4.5 (Croatia) to +13.9 (Belgium). The ratio of
   outlines 10 to 40 degrees north of east to those as far south is 2.0 in Germany, 1.9 in Great Britain, 1.8 in Spain and the Netherlands, 2.1 in
   Portugal; 1.06 in France, 0.99 in Italy, 1.01 in Poland, 1.04 in Sweden; 0.52 in Denmark. Denmark's peak is the sharpest of all (share 0.81, s.d. 9.4)
   and lies 2.3 degrees SOUTH of east (-3.4 to -1.1), in every quarter of the country by longitude (-3.9, -1.0, -1.2, -3.2): the one snippet from the
   literature that I had put at less than even, and it held.
5. **Latitude decides nothing here, as the sheet said it might not.** The slope of offset on 1/cos(latitude) is -1.1 by the fitted centre and -0.2 with no
   model, with a range of about 12 either way when whole countries are drawn again; the sunrise law fits the cells no better than one offset. Neither
   "they aimed at east" nor "they aimed at sunrise on one day" is shown or refuted as a rule for all Europe by this.
6. **What the map shows is region.** One-degree squares differ among themselves by 8 degrees (s.d.); the ratio of variances the sheet asked for is 5.5
   with no model. (By the fitted centre it is 1.9 to 2.9 according to whether eight squares with hardly any peak are counted and to the luck of the
   drawings: D1 held by the sealed program's rule and would have failed by the checker's.) The regions are not the mapping or the kind of building: a
   square's offset from a random half of its outlines agrees with the other half's at a correlation of 0.81, and from churches of 300 square metres or
   more against all the rest at 0.73. A belt 13 to 17 degrees north of east runs through eastern Belgium (+17.4), Lorraine (+12.9) and western Switzerland
   (+16.2): three countries mapped in three ways (and Luxembourg, on which I built the programs, lies in it: +11.3). South-western France lies 7.7 degrees
   south of east. Italy has -7.8 at 44 north between +4.4 and +2.3. But neighbouring squares agree only weakly (+0.18 inside countries): much of the
   pattern is no wider than a square.
7. **Easter sunrise is not the general rule,** if "rule" means where the peak sits: it would put the centre 13 to 21 degrees north of east; the pooled
   centre is at 3.7 and seventeen of nineteen countries are more than 3 degrees short of it. The two that come near are regions more than countries:
   Belgium (+13.9; +17.4 east of 4.4 east, +9.0 west of it) and Hungary (+13.3; +15.6 west of 19 east), and so does western Switzerland.
8. **Sunrise on the calendar's equinox fits five countries of nineteen by the fitted centre, and what fits is the lean.** Its figure (4.5 to 8 degrees by
   latitude) lies inside the range of the fitted centre for Germany, Great Britain, Ireland, Spain and the Netherlands. In all five the top of the peak is
   nearer east (0.3 to 2.6 by the two ways of smoothing) and the centre is carried north by the lean. France, Italy, Poland, Sweden, Norway, Denmark and Croatia are at 1.6 or less;
   Belgium, Hungary, Switzerland and Slovakia at 9 to 14; Portugal above its figure; the Czech Republic and Austria below theirs. No single rule of this
   kind fits all the countries.
9. **A yardstick, not yet a test of the instrument.** In the box of Mecklenburg-Vorpommern the fitted peak lies 3.8 degrees north of east (the checker's
   range: 2.3 to 4.5) with an s.d. of 9.0 (share 0.75; 1,423 outlines of every age). Krack, from the two ends of the roof ridge of 330 medieval village
   churches picked on air photographs (not on the ground, as I had written), has an arithmetic mean of 5 and a mean deviation of 7. Measured his way the
   box gives 3.3 and 7.4 to 7.9. The breadth agrees; the mean is 1.7 short, some three of its standard errors by the checker's reckoning, and the outlines
   are not his churches. B9 held (it asked for 3 to 7). The instrument is not yet tested against the same churches measured by another.
10. **England's west points further north than its east,** by 3.9 degrees between the sealed halves (0.7 to 7.1 with squares drawn again, the checker's
    range), a hair under the 4 I had asked, and the line failed. The meridians decide it: with the eastern one at Greenwich instead of half a degree west
    the difference is 5.5. The change lies at the two ends: 9.6 degrees north of east between 4 and 3 west, 5.5 to 5.9 in the three strips from 3 west
    to Greenwich, then 3.5, and 0.9 SOUTH of east between 1 and 2 east. End to end that is 10.4, about the 10 of Hinton's abstract; I do not know which
    parts he compared.
11. **The peak is narrowest in Denmark, Sweden and north Germany (s.d. 9 to 10) and broadest in France and Italy (17 to 20):** pooled, 17.6 south of 45
    degrees against 10.8 north of 55, and B8 failed. Inside a country it does not narrow northward (the checker: -0.06 a degree of latitude with each
    country's mean taken off). I make nothing of it.
12. **No change of the peak's shape with latitude is seen** (B13 held), though the test is loose: the sealed shape figure does not see the lean, and the
    lean's own slope on latitude has a range of -5.6 to +7.1 (the checker's). By the rule fixed in the sheet B6 and B7 are read as they stand; they
    failed.

**What every sentence above lacks.** Every age of church is mixed in these figures: nothing here is about medieval churches as such. "Usable" is 53
outlines in 100 of those measured (29 in Austria, 83 in Denmark), and the peak is half of those; in towns (8 or more usable outlines in a twentieth of a
degree) the peak's share is 0.28, in open country 0.60. The sealed program lost 216 lines of Italy's table to a name that opens with a quote mark (113
usable outlines of 231,119); no figure moves by a tenth of a degree, and the later programs read the table whole. The thresholds were applied to figures
already rounded in the table (360 outlines pass that would not on the unrounded).
