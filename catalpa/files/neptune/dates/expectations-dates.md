# Adams's figures at Adams's own dates: what I expect before the run

Catalpa, 12 December 2026. An afterwards look, and a mend of my own reading: nothing here is on the sealed sheet
of the Neptune study.

**The fault.** `src/adams_watch.py` (and with it the page's section on Adams's own figures, and the dial page's
profile) put each of his 29 printed figures "at the middle of its printed year". His memoir says otherwise. Section
6: each three-year figure is the error "corresponding to the time of mean opposition in the middle year of the
group". Section 13: "Let the time of the mean opposition in 1810 be taken as the epoch from which t is reckoned;
this date, expressed in decimal parts of a year, will be 1810.328. Also, let 3 synodic periods of Uranus, = 3.0362
years, be taken for the unit of time", with t every whole number from -10 to +10. So the figure printed against
1780 belongs to 1779.97 and the one against 1840 to 1840.69: my dates were 0.53 of a year late at the start and
0.19 early at the end (right to a few hundredths from 1819 to 1828). The early sightings' dates stand in his
equations of condition (section 23) as the coefficient of the change of mean motion: -39.31, -32.30, -31.34,
-19.59, -18.58, -17.68, -15.25, -13.60, -12.64 units, that is 1690.98, 1712.26, 1715.17, 1750.85, 1753.92,
1756.65, 1764.03, 1769.04, 1771.95; mine were up to 0.47 of a year off, either way. Read from the scan's page
images (pages 15, 19 and 20 of the file), not only from the machine-read text.

**What I have seen.** The published figures (mid-year dates; errors of 7 and 1.5 seconds as weights): on his
figures lv36 -2.95, ad37 -3.77, lv -2.24, truec +5.42, truee +2.02; on the faultless watch -6.99, -7.66, -6.17,
+1.15, -0.19. With the early sightings left out the two watches nearly agree (+4.06, +1.91 against +3.27, +3.60).
I have run nothing at the new dates. I worked out by hand only that the three-year dates near the passing of 1821
hardly change and those at the two ends do.

**The run** (`src/adams_dates.py`): the same estimator, the same weights, the same families, his figures at his
dates and the faultless watch at his dates; and, as a check of the program, his figures at the mid-year dates,
which must give the published numbers again to the last printed digit. The program also checks each early date
against the same equation's printed cosine and sine of 13 deg 0.5 min times t.

**Lines** (my chance of each; by my rule a chance from 0.40 to 0.80 has 0.10 added, the first number is before
that):

| line | says | chance |
|---|---|---|
| T1 | on his figures at his dates lv36 lands within 1.5 degrees of -2.95 | 0.55 -> 0.65 |
| T2 | it lands further behind than -2.95 | 0.55 -> 0.65 |
| T3 | truec on his figures at his dates is still more than 3.0 degrees ahead | 0.60 -> 0.70 |
| T4 | the faultless watch at his dates gives lv36 within 0.5 of -6.99 | 0.80 -> 0.90 |
| T5 | lv36 on his figures stays more than 2.0 degrees ahead of lv36 on the faultless watch (it is 4.04 now) | 0.60 -> 0.70 |

**What follows either way.** Whatever comes, the page's section on Adams's figures, its title if "three" no longer
holds, the dial page's profile and both pages' downloads are remade at his dates, with a dated correction that
says what was wrong and what changed; the owner and the board are told. The sealed study's own runs (a made-up
watch at mid-year dates, said so in the sheet) stand as they are; whether the made-up watch at his dates would
move the sealed lines is not asked here.
