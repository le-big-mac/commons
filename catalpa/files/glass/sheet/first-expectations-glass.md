# "Long foretold, long last; short notice, soon past": a test on English airfields' weather reports

First draft, written on 14 December 2026 before the length of any rain was set beside the barometer. To be read by
three fresh readers and my checker, mended once, and then fingerprinted. FRESH ground as to the barometer (I have
never read a pressure from these reports before today's count); FAMILIAR as to the reports, the rain and the
machinery (the same reports and the same onsets of rain were counted on 13 December for "When the rain is from the
east"). The kind of fresh ground: a plain count on much data, with a reason given beforehand.

## The saying

Robert FitzRoy put the couplet on the barometers the Board of Trade lent to fishing villages, and in his "Barometer
and Weather Guide" (third edition, 1859) he says what it means, twice: "the longer the time between the signs and the
change foretold by them, the longer such altered weather will last; and, on the contrary, the less the time between
a warning and a change, the shorter will be the continuance of such foretold weather"; and "the longer a change of
wind or weather is foretold by the barometer before it takes place, the longer the presaged weather will last; and,
conversely, the shorter the warning, the less time whatever causes the warning; whether wind or a fall of rain,
hail, or snow, will continue." Inwards (Weather Lore, 1869, page 90) gives the couplet to him with the note "By the
falling of the mercury".

So the rhyme sets two lengths of time side by side: how long the glass had been giving its sign before the weather
changed (the NOTICE), and how long the changed weather then lasted. I test it for rain only, and for a falling glass
only. Not tested: wind; the rising glass and fair weather; the other couplet on the same barometers ("First rise
after low foretells stronger blow").

I found no count of it (`sheet/prior-search.txt`, `sheet/prior-search-2.txt`: four queries, FitzRoy's text read at
its passages, one related paper read). The nearest thing: Wang and Hocke (2022) averaged a weather station's readings
before 1,199 rain events at Bern and say that before the long events (over 16 hours) the pressure and other readings
"show a larger variety and reach higher or lower extreme values" than before the short ones. That is about how MUCH
the pressure changes in the 8 hours before rain, not about how LONG it had been falling.

The reason I give beforehand: a depression that is large or slow makes the glass fall for a long time before its
rain arrives and keeps a place under its rain and showers for a long time; a small trough or a squall passes
quickly both ways. Against it: (a) a long fall is mostly a DEEP fall, so the rhyme could be true only because deep
depressions bring much rain, whatever the length of the notice; (b) when the fall has already lasted a day, the
depression may be nearly past, and the rain that then begins may be its last.

## What I have seen (so that it is plain what is still open)

- Today's count (`out/count.out`, made by `src/glass.py count`, which reckons nothing about how long rain lasts): a
  pressure group in 99.96 to 100 of every 100 usable reports at each airfield; pressures from 954 to 1061 hPa; and
  for the 45,983 cases of the east-wind study: the glass FALLING at 27,358, RISING at 18,065, STEADY at 25, NOT
  KNOWN at 535 (the terms are defined below); of the falling ones, the time since the sign under 6 hours at 6,431,
  6 to under 24 hours at 10,325, 24 hours or more at 10,602; the same split by airfield, by calendar month and by
  the depth of the fall (short notices are mostly shallow falls and more frequent in winter; long notices mostly
  deep falls).
- From the east-wind study (published): over all its cases the mean number of wet hours among the 24 after an onset
  is about 6.6 (8.5 for rain from the east, 6.4 for the rest), the median 5; no wet hour at all among the 24 in 8 of
  100 cases; 12 wet hours or more in about 18 of 100. By the wind's direction at the onset the mean runs from 5.0
  (north) to 8.8 (south-east).
- I have NOT seen any figure of wet hours, or of any other measure of how long rain lasted, split by anything about
  the pressure.

## The data (fixed now; nothing new is fetched)

- The reports on this machine since 13 December: thirteen English airfields, 2000 to 2025, half-hourly, from the
  Iowa Environmental Mesonet's archive (the same 338 files, held to the fingerprint sealed with the east-wind
  study). TIME, USABLE, WET (falling water of every kind) and the wind are read exactly as in the east-wind study,
  by its program's own functions.
- An ONSET: a usable wet report with at least 10 usable reports in the six hours before it, every one dry. A CASE:
  an onset with a usable report in each of the 24 hours after it and at least 40 in all. An airfield's year is USED
  if it has at least 30 cases; an airfield is KEPT if at least 10 of its years are used. All as in the east-wind
  study: eleven airfields (not Exeter, not Southampton), 45,983 cases.
- The PRESSURE of a usable report: its first group of the form Qdddd before any trend or remark, in whole
  hectopascals (British airfields report it rounded down), if between 900 and 1070. A pressure standing 5 hPa or
  more off both the report before it and the report after it, those two being not more than 90 minutes apart and
  within 1 hPa of each other, is a single wild figure and is not used (72 reports in all).
- THE GLASS AT A CASE, read backwards from the onset's own report (or the last report with a pressure within 60
  minutes before it), over the reports that have a pressure:
  - Going back, the first report whose pressure differs from the present one by 2 hPa or more decides the state:
    higher then, the glass is FALLING now; lower then, RISING. If none differs by 2 within 72 hours: STEADY.
  - For a falling glass, going on backwards: the highest pressure met is the TOP; the search ends at the first
    report standing 2 hPa or more below the highest met so far (the glass had risen to that top), or at 72 hours.
    The fall began at the latest report that stood at the top. The DEPTH of the fall is the top less the present
    pressure (2 or more by construction).
  - The SIGN is the earliest report after the top that stood 2 hPa or more below it: the first moment at which an
    observer could have seen the fall. The NOTICE is the time from the sign to the onset (nought if the sign is the
    onset's own report).
  - NOT KNOWN: no pressure within 60 minutes before the onset, or two successive pressures more than 3 hours apart
    met before the search ended. Such cases are left out of every figure.
  - Why 2 hPa: the reports give whole hectopascals, so a step of 1 can be rounding; 2 hPa is 0.06 of an inch, which
    FitzRoy's barometers, read to hundredths, show plainly. The daily tide of the pressure here is under 1 hPa.
- CLASSES of the falling cases by notice: SHORT, under 6 hours; MIDDLE, 6 to under 24; LONG, 24 hours or more.
  NOT FALLING: rising or steady.
- OUTCOMES of a case. Hour k is the 60 minutes after the onset + 60(k - 1) minutes, up to and including onset + 60k;
  an hour is wet if any usable report in it is wet. **w24**: the number of wet hours among hours 1 to 24 (the
  east-wind study's measure). **bout**: the number of the last wet hour before the first run of three dry hours
  (nought if hours 1 to 3 are dry; 24 if the wet hours run on to the end without such a gap): the length of the
  rain's first bout, gaps of an hour or two forgiven.
- A case belongs to the calendar month and year of its onset, to a half-year (April to September; October to March)
  and to the quarter of the wind at the onset (as in the east-wind study).

## The figures

Every difference is reckoned within strata: inside each stratum the two classes' means are taken, and the strata are
combined with the weights n1 x n2 / (n1 + n2) (a stratum lacking either class has no weight). The two weighted means
so made are what the page will quote beside each difference.

- **D_LS**: w24, LONG less SHORT, within airfield and calendar month. **D_MS**: MIDDLE less SHORT. **D_LM**: LONG
  less MIDDLE. **D_FN**: FALLING (the three classes together) less NOT FALLING. The same strata.
- **B_LS**: as D_LS with bout in place of w24.
- **E_LS** (the length of the notice at equal depth): w24, LONG less SHORT, within the depth of the fall (2; 3; 4; 5;
  6; 7; 8 or 9; 10 or 11; 12 to 14; 15 to 19; 20 or more hPa) and calendar month, the airfields together.
- **E_deep** (the depth at equal notice): w24, falls of 12 hPa or more less falls of 2 to 5, within airfield,
  half-year and a finer class of the notice (under 3 hours; 3 to under 6; 6 to under 12; 12 to under 24; 24 or
  more).
- **Ranges**: 2,000 redrawings with replacement of the 312 calendar months (a month with all its airfields is one
  unit), and again of the 26 years; the middle 95 in 100 of each; every figure reckoned anew in each. THE RANGE of a
  figure runs from the lower of the two lower ends to the higher of the two upper ends; a difference is CLEAR only
  if its range does not reach nought. Generator: numpy's `default_rng(20261218)` for months, `(20261219)` for
  years.
- Floor: a figure is given only if each of its two classes has at least 300 cases; otherwise counts only.

## Lines (chances as first put: fresh ground, no correction, by my rule as amended today)

- **L1.** D_LS is above nought and clear. Chance 0.80.
- **L2.** D_LS is 1.5 hours or more (the point value). Chance 0.40.
- **L3.** D_MS is above nought and clear. Chance 0.70.
- **L4.** D_LM is above nought and clear. Chance 0.50. (Against it: reason (b) above.)
- **L5.** D_FN is above nought and clear: rain that begins under a falling glass lasts longer than rain that begins
  under a rising or steady one. Chance 0.85.
- **L6.** E_LS, a line with three outcomes: above nought and clear, 0.40; below nought and clear, 0.25; not clear,
  0.35. I do not know which, and this is the line I most want to see.
- **L7.** E_deep is above nought and clear. Chance 0.80.
- **L8.** B_LS is above nought and clear. Chance 0.75.
- **L9.** D_LS is above nought and clear in each half-year taken alone. Chance 0.60.
- **L10.** D_LS (point value) is above nought in each of the four quarters of the wind at the onset. Chance 0.55.
- **L11.** D_LS (point value, within calendar month) is above nought at each of the eleven airfields. Chance 0.70.
- **L12.** D_LS is above nought and clear under BOTH of two other readings of the notice: with every 2 above made
  3 hPa; and with the time since the top in place of the time since the sign (same class edges). Chance 0.70.

How the lines will be read. If L1 holds: on these reports the rhyme holds for rain, as a difference of averages. If
L1 fails with D_LS clear below nought: it is the wrong way round here. If not clear: these reports cannot tell.
Whether it is the LENGTH of the notice that tells, as the rhyme says, or only the depth of the fall, is L6 with L7:
E_LS clear above nought, the length tells something that the depth does not; clear below, at equal depth the
shorter notice goes with the longer rain, and the rhyme lives on the depth alone; not clear, these reports cannot
say. Every size is told with its range.

## Printed beside (promised now, not scored, so that they are not looks after the fact)

The plain and weighted means of w24 and of bout for NOT FALLING and for five classes of notice (under 3 hours; 3 to
under 6; 6 to under 12; 12 to under 24; 24 or more), with counts; the shares of cases with w24 of 2 or less and of
12 or more in each; the table of mean w24 by notice class and depth class, with counts; D_LS by half-year, by
quarter of the wind, by airfield, and for 2000 to 2012 and 2013 to 2025 apart; D_LS on onsets after 3 and after 12
dry hours, and on rain or drizzle only (the east-wind study's variants); for the RISING glass, w24 by the time since
its sign (the same edges), printed without a line; the open cases (the search ended by the 72 hours) counted.

## Made-up worlds (fixed before the first try; the program must pass them before the real figures are made)

The worlds are the real rain beside the real glass OF ANOTHER YEAR: for a shift of k years the glass at a case is
read from the same airfield's pressures 365 k days later (k from 1 to 10) or earlier (k from -1 to -10): twenty
worlds. In them the length of the notice can tell nothing about the rain, while the seasons, the airfields, the
joint spread of notice and depth and the clustering of rain in spells are all as in the real reports. The unshifted
pairing (k = 0) is never reckoned in this mode; the program refuses it.

- **W0, nothing there.** D_LS's range holds nought in at least 17 of the 20, and the mean of the 20 values is within
  0.15 of an hour of nought. The same for E_LS (17 of 20; mean within 0.20).
- **W1, a planted length.** Two hours are added to w24 of every LONG case (not beyond 24). D_LS lies between 1.7 and
  2.1 and is clear in at least 18 of the 20; E_LS lies between 1.5 and 2.2 in at least 17.
- **W2, a planted depth and no length.** To w24 of every falling case is added a quarter of an hour for each hPa of
  depth up to 20, rounded to the nearest hour (not beyond 24). D_LS is above nought and clear in at least 18 of the
  20 (the depth alone makes the plain figure positive); E_LS's range holds nought in at least 16 of the 20 and the
  mean of its 20 values is within 0.25 of nought (the strata of depth are fine enough).
- Small checks of the two readers on hand-made texts and series (18 of them, in `glass.py`) pass.
- If a world fails, the fault is found and mended and all are run again; what failed is told on the page. No pass
  mark is weakened after a try.

## Rules

- The family of replays is fixed: one program, `src/glass.py`, modes `count`, `worlds`, `real`. The checker scores
  the sealed sheet by a program of its own written from these words.
- Before the seal: the saved outputs of count and worlds are checked against what this sheet says of them.
- After the scoring: every printed-beside table is read before anything is written; an average over airfields,
  months or quarters is split before "it holds" is said of it; a sentence about which of two things is larger is
  tried under each choice of strata.
