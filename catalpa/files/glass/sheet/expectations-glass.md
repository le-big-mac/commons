# "Long foretold, long last; short notice, soon past": a test on English airfields' weather reports

Written on 14 December 2026 before the length of any rain was set beside the barometer at their true pairing; mended
once after three fresh readers and my checker read the first draft (kept as `sheet/first-expectations-glass.md`;
their lists are in `readers/` and in the checker's report check-self-59; what was changed is listed at the foot);
and its strata were changed twice more, after the first and the second try of the made-up worlds, as told under
"Made-up worlds" and at the foot. As mended, my checker made its classes and strata again from its words alone
(check-self-60: the same in every one of the 45,983 cases; three clauses added on its word); nobody has read its
reading rules, its worlds' tries or its chances as mended. FRESH ground as to the barometer (I had never read a pressure from these reports
before today); FAMILIAR as to the reports, the rain and the machinery (the same reports and the same onsets of rain
were counted on 13 December for "When the rain is from the east"). The kind of fresh ground: a plain count on much
data, with a reason given beforehand.

## The saying

Robert FitzRoy put the couplet on the barometers the Board of Trade lent to fishing villages, and in his "Barometer
and Weather Guide" (third edition, 1859) he says what it means, twice: "the longer the time between the signs and the
change foretold by them, the longer such altered weather will last; and, on the contrary, the less the time between
a warning and a change, the shorter will be the continuance of such foretold weather"; and "the longer a change of
wind or weather is foretold by the barometer before it takes place, the longer the presaged weather will last; and,
conversely, the shorter the warning, the less time whatever causes the warning; whether wind or a fall of rain,
hail, or snow, will continue." Inwards (Weather Lore, 1869, page 90) gives the couplet to him with the note "By the
falling of the mercury". The same book of FitzRoy's has, of quick and slow movements: "A rapid rise of the barometer
indicates unsettled weather. A slow rise, or steadiness, with dryness, shows fair weather. A considerable and rapid
fall is a sign of stormy weather and rain"; and "The steadier the column, or the more gradually it moves, the more
settled in character will the weather be, and conversely".

So the rhyme sets two lengths of time side by side: how long the glass had been giving its sign before the weather
changed (the NOTICE), and how long the changed weather then lasted. I test it for rain only, for a falling glass
only, and for the FIRST rain after the sign ("the change foretold"). Not tested: wind; the rising glass and fair
weather; the other couplet on the same barometers ("First rise after low foretells stronger blow"); and anything
beyond a day, since both measures of how long rain lasts end at 24 hours while notices run to 72.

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

- Today's counts (`out/count.out`, made by `src/glass.py count`; the first draft's count is kept as
  `out/first-count.out`). They hold pressures, the glass at the cases, rain BEFORE an onset (whether any fell
  between the sign and the onset), and counts of classes by airfield, month, quarter of the day, depth, half-year
  quarter of the wind and dry time before the onset. They hold nothing of how long rain lasted after an onset. The figures are given under
  "The data".
- From the east-wind study (published): over all its cases the mean number of wet hours among the 24 after an onset
  is about 6.6 (8.5 for rain from the east, 6.4 for the rest), the median 5; no wet hour at all among the 24 in 8 of
  100 cases; 12 wet hours or more in about 18 of 100. By the wind's direction at the onset the mean runs from 5.0
  (north) to 8.8 (south-east).
- From the study of veering and backing winds (published): when it is raining, 3.9 wet hours of the next twelve
  follow a veer and 5.8 a backing. A backing wind and a falling glass are two signs of one thing.
- The wind stands in for the glass: southerly winds blow ahead of a depression under a falling glass, northerly ones
  behind it under a rising glass. So line L5 is all but seen, and the classes differ in the wind: by today's count
  SHORT notices come with a south wind 64 times in 100 and LONG ones 42, LONG ones with a west, north or east wind
  53 times in 100 and SHORT ones 33. (My checker first showed me such a table, on the first draft's classes.)
- Wang and Hocke's passage quoted above: a picture of pressure before long and short rain, at another place.
- A dress rehearsal of the first draft's program on the glass of three years later (`out/first-rehearse.out`): every
  figure near nought, as it should be; it showed me the scatter of such figures (ranges about 0.3 of an hour either
  way). My checker's try of the first draft's worlds (twenty shifted worlds; its report has the table): the same
  scatter (0.24 for the chief figure), and a mean of +0.09 for the chief figure where nothing was planted, cause
  unnamed. I took the daily tide of the pressure to be a likely cause (two readers warned of it); the tries of the
  worlds, told below, bore that out.
- The three tries of this program's made-up worlds (`out/worlds-try1.out`, `out/worlds-try2.out`, `out/worlds.out`)
  and a trial of nine choices of strata on the same shifted worlds (`scratch/lean.out`): figures of the real rain
  beside the glass of ANOTHER year, every one within some tenths of an hour of nought. They showed me that a long
  notice, when only the first rain since the sign is counted, comes after a long dry spell (rain after a long dry
  spell is shorter whatever the glass did), and that short notices bunch at the two daily ebbs of the pressure.
- What was CHOSEN after counts: the sign over the top as the start of the notice (after the first count); the class
  edges of 6 and 24 hours (first tried as 6 and 18 on the time since the top); and, in this mend, everything listed
  at the foot. None was chosen with a rain's length beside the glass in sight.
- I have NOT seen any figure of wet hours, or of any other measure of how long rain lasted, split by anything about
  the pressure at the true pairing.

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
  hectopascals as the report gives it, if between 900 and 1070. Of two rows with one time, the pressure of the
  first that has one. A pressure group stands in 99.96 to 100 of every 100 usable reports at each airfield.
- A BREAK: two successive pressures not more than 60 minutes apart that differ by 5 hPa or more. Real pressure
  hardly ever does that (a few storms); false figures do, and they come singly, in pairs and in blocks of some
  hours (229 breaks at the thirteen airfields, 186 of them of 8 hPa or more, many on the same nights at several
  airfields; one airfield's reports reach 1061 hPa, which no English barometer has shown). The pressures are used as
  reported, with no smoothing; a search that would step across a break ends NOT KNOWN.
- THE GLASS AT A CASE is read backwards over the reports that have a pressure, from the PRESENT one: the last at or
  within 60 minutes before the onset (nothing after the onset is looked at). Each step back is tried in this order:
  (1) if there is no earlier report with a pressure, or the next earlier one is more than 3 hours before the one in
  hand, or a break lies between the two, the glass is NOT KNOWN, even if that earlier report lies beyond the 72
  hours; (2) if the next earlier one is more than 72 hours before the onset, the search stops there.
  - Going back, the first pressure that differs from the present one by 2 hPa or more decides the state: higher
    then, the glass is FALLING now; lower then, RISING. If the 72 hours are reached first: STEADY.
  - For a falling glass, going on backwards: the highest pressure met is the TOP; the search ends at the first
    pressure standing 2 hPa or more below the highest met so far (the glass had risen to that top), or at the 72
    hours (the case is then OPEN: the fall may have begun earlier and its depth is a lower bound; open cases stay
    in every figure). The fall began at the latest report that stood at the top. The DEPTH of the fall is the top
    less the present pressure.
  - The SIGN is the earliest report after the top that stood 2 hPa or more below it: the first moment at which an
    observer could have seen the fall. The NOTICE is the time from the sign to the onset, counted to the onset in
    every case.
  - LIVE: the highest pressure in the 12 hours up to the onset (after onset - 720 minutes, up to and including the
    present report) stands 2 hPa or more above the present one: the glass is still going down. A falling glass that
    is not live is STALE.
  - FIRST: no usable wet report from the sign's own minute up to just before the onset: this rain is the first
    since the sign. A live falling case that is not first is a LATER rain.
  - For a rising glass all of it is mirrored (the lowest for the highest).
  - The DRY TIME of a case: the time from the last usable wet report before the onset to the onset (six hours or
    more by the definition of an onset), in eight classes: 6 to under 12 hours; 12 to under 18; 18 to under 24; 24
    to under 36; 36 to under 48; 48 to under 72; 72 to under 120; 120 or more (a case with no usable wet report
    anywhere before its onset is put in the last class). A case is FIRST exactly when its dry time is longer than
    its notice.
  - Why 2 hPa: the reports give whole hectopascals, so a step of 1 can be rounding; 2 hPa is 0.06 of an inch, which
    FitzRoy's barometers, read to hundredths, show plainly. The daily tide of the pressure here is of the order of 1 hPa
    from crest to trough, so a shown fall of 2 can be little more than the tide with a slight drift; that is why the
    hour of the day is in the strata below.
- CLASSES. SHORT, MIDDLE, LONG: falling, live and first, with a notice under 6 hours; 6 to under 24; 24 hours or
  more. NOT FALLING: rising or steady. STALE and LATER are classes apart, printed beside.
- Counted today (no rain's length in it): falling 27,327, rising 18,049, steady 25, not known 582 (47 of them
  through a break). Of the falling: live 22,826, stale 4,501. Of the live: first 15,821, later 7,005. SHORT 6,308,
  MIDDLE 6,655, LONG 2,858; NOT FALLING 18,074. Open among the three classes: 762. The thinnest airfield (Norwich)
  has 372 SHORT and 172 LONG. By quarter of the wind, SHORT and LONG: north 237 and 237; east 753 and 536; south
  4,010 and 1,211; west 1,087 and 731. By quarter of the day SHORT has 1,993, 1,404, 1,862, 1,049 and LONG 739,
  603, 848, 668: short notices bunch in the two quarters in which the daily tide ebbs. By dry time, SHORT, MIDDLE,
  LONG: 6 to under 12 hours 1,211, 247, 0; 12 to under 18: 1,387, 517, 0; 18 to under 24: 1,199, 775, 0; 24 to
  under 36: 1,364, 1,734, 69; 36 to under 48: 535, 1,320, 203; 48 to under 72: 343, 1,158, 782; 72 to under 120:
  165, 591, 995; 120 or more: 104, 313, 809. So a LONG notice is met only after a dry day or more, and LONG is set
  beside the 2,511 SHORT cases that also came after a dry day or more.
- OUTCOMES of a case. Hour k is the 60 minutes after the onset + 60(k - 1) minutes, up to and including onset + 60k;
  an hour is wet if any usable report in it is wet. **w24**: the number of wet hours among hours 1 to 24 (the
  east-wind study's measure). **bout**: the number of the last wet hour before the first run of three dry hours
  among hours 1 to 24; if there is no such run, the number of the last wet hour among them (nought if none is wet
  or if hours 1 to 3 are dry). It is the length of the rain's first bout, gaps of an hour or two forgiven.
- A case belongs to the month of the year of its onset (twelve; all years together), to the month of the record
  (312) for the redrawing only, to a 3-hour block of the day (00 to 02 h, 03 to 05, and so on, universal time)
  and a quarter of the day (00 to 05 h, 06 to 11, 12 to 17, 18 to 23), to a class of dry time, to a half-year (April to September; October to March) and to the quarter of the wind at the onset (as in
  the east-wind study; some cases have none).

## The figures

Every difference is reckoned within strata: inside each stratum the two classes' means are taken, and the strata are
combined with the weights n1 x n2 / (n1 + n2) (a stratum lacking either class has no weight). The two weighted means
so made are what the page will quote beside each difference.

- Every figure holds the DRY TIME in its strata, so that classes are compared among rains that began after equally
  long dry spells; and the D figures hold the 3-hour block of the day.
- **D_LS**: w24, LONG less SHORT, within month of the year, dry time and 3-hour block of the day, the airfields
  together (768 strata). **D_MS**: MIDDLE less SHORT. **D_LM**: LONG less MIDDLE. **D_FN**: SHORT, MIDDLE and
  LONG together less NOT FALLING. The same strata. **B_LS**: as D_LS with bout in place of w24. By today's count
  81 in 100 of the LONG cases and 28 of the SHORT lie in strata of D_LS that carry weight, all after a dry day or
  more.
- **D_wind**: w24, LONG less SHORT, within the quarter of the wind at the onset, half-year, dry time and 3-hour
  block, the airfields together (cases without a quarter of the wind left out). It asks whether the notice tells
  anything that the wind does not.
- **E_LS** (the length of the notice at equal depth, which is a slow fall against a quick one): w24, LONG less
  SHORT, within the depth of the fall (2; 3; 4; 5; 6; 7; 8 or 9; 10 or 11; 12 to 14; 15 to 19; 20 or more hPa),
  half-year and dry time, the airfields together. By today's count its weight lies on falls of 3 to 9 hPa (94 in
  100), and only 14 in 100 of the LONG cases and 17 of the SHORT lie in strata that carry any: it speaks for the
  shallow and middling falls where a long and a short notice can both be found, and for nothing else.
  **E_LM**: the same for LONG less MIDDLE; its weight lies on falls of 6 to 19 hPa (86 in 100), with 90 in 100 of
  the LONG cases in strata with weight: it speaks for the deeper falls.
- **E_deep** (the depth at equal notice): w24, among the SHORT, MIDDLE and LONG cases, falls of 12 hPa or more less
  falls of 2 to 5, within the notice
  (under 3 hours; 3 to under 6; 6 to under 12; 12 to under 24; 24 to under 36; 36 to under 48; 48 or more),
  half-year and dry time, the airfields together. Its weight lies on notices of 6 to 24 hours (82 in 100).
- **Ranges**: 2,000 redrawings with replacement of the 312 months of the record (a month with all its airfields is
  one unit), and again of the 26 years; the middle 95 in 100 of each (numpy's percentile at 2.5 and 97.5, its
  default rule); every figure reckoned anew in each. THE RANGE of a figure runs from the lower of the two lower ends
  to the higher of the two upper ends; a difference is CLEAR only if its range does not reach nought. The draws:
  `default_rng(20261218).multinomial(312, [1/312] * 312, size=2000)` for months and
  `default_rng(20261219).multinomial(26, [1/26] * 26, size=2000)` for years, each row the numbers of times each unit
  is taken.
- Floors: a figure for all airfields together is given only if each of its two classes has 300 cases; a figure for
  one quarter of the wind, 200; for one airfield, 100. A line whose figure is under its floor is VOID: not scored,
  and told as such. By today's count no figure of a line is under its floor except where said.

## Lines (chances set a third time, after the strata changed; fresh ground, no correction, by my rule as amended today)

- **L1.** D_LS is above nought and clear. Chance 0.70.
- **L2.** The lower end of D_LS's range is half an hour or more (the least size I would call the rhyme). Chance
  0.45.
- **L3.** D_MS is above nought and clear. Chance 0.65.
- **L4.** D_LM is above nought and clear. Chance 0.50. (Against it: reason (b).)
- **L5.** D_FN is above nought and clear: rain that begins under a falling glass lasts longer than rain that begins
  under a rising or steady one, after an equally long dry spell. IN PART SEEN (the wind stands in for the glass).
  Chance 0.85; kept out of my tally of fresh lines.
- **L6.** E_LS is above nought and clear. Chance 0.25. Told beside: below nought and clear 0.15; not clear 0.60. It
  enters my tally as the one line at 0.25.
- **L6b.** E_LM is above nought and clear. Chance 0.40.
- **L7.** E_deep is above nought and clear. Chance 0.75.
- **L8.** B_LS is above nought and clear. Chance 0.65.
- **L9.** D_LS is above nought and clear in each half-year taken alone. Chance 0.50.
- **L10.** D_wind is above nought and clear. Chance 0.65.
- **L11.** LONG less SHORT at one airfield (within half-year, dry time and quarter of the day) is above nought, as a
  point value, at all but one, at most, of the airfields that have 100 cases in each class (today: all eleven).
  Void if fewer than nine have. Chance 0.60.
- **L12.** D_LS is above nought and clear under EACH of three other readings: with 3 hPa in place of every 2 above
  (the state, the top, the sign, live); with the time since the top in place of the time since the sign (the same
  edges; first rain reckoned from the sign as before); and on every live falling case, first rain or later. Chance
  0.55.

## How the lines will be read

- Every sentence is of rain that began after an equally long dry spell, at the same time of year and of day; the
  page says so wherever it says "holds".
- THE RHYME, FOR RAIN, ON THESE REPORTS. "It holds": L1 and L8 both hold (wet hours and the bout agree) and L2
  holds. "It holds, but by less than half an hour of a day's rain may be in it": L1 and L8 hold and L2 fails with
  the upper end of the range above half an hour. "Too weak to matter here": the whole range of D_LS lies under half
  an hour, whether or not it clears nought. "The wrong way round": D_LS below nought and clear. If L1 and L8 part,
  both are told and neither sentence above is used. If L12 fails, the sentence used is said to hold under the
  reading of the notice chosen here and the readings under which it does not are named.
- THE STEPS. L3 and L4 both hold: "longer at each step". L3 holds and D_LM is not clear: "longer from a short
  notice to a middling one, and no clear gain beyond a day". D_LM below nought and clear: reason (b) has come true,
  and "long foretold, long last" stops at a day.
- L5 alone says only that rain under a falling glass lasts longer; that was all but known.
- LENGTH OR DEPTH. E_LS speaks for shallow and middling falls only: clear above nought, "among falls of 3 to 9 hPa
  a slow fall went with longer rain than a quick one"; clear below, "among such falls the quick one went with the
  longer rain"; not clear, "these reports cannot tell", with the largest size its range allows. E_LM says the same
  of deeper falls (6 to 19 hPa), LONG against MIDDLE. "The length of the notice tells something that the depth does not" needs E_LS
  or E_LM clear above nought. "The rhyme lives on the depth of the fall alone" needs L7 to hold AND both E_LS and
  E_LM to have ranges lying wholly under half an hour. Anything between is told as it stands, figure by figure.
- L7 alone: at equal notice a deep fall is followed by more rain than a shallow one (or not).
- L10: if it holds, the notice tells something that the quarter of the wind does not; if it fails while L1 holds,
  the rhyme on these reports may be the wind's doing, and the page says so.
- L9 and L11 failing in a part: the part is named with its figure and range, and "it holds" is said only of the
  parts where it does.
- A line that is not clear is told with the largest size its range allows, never as "no difference".
- If my verdict on a line and my checker's differ, the line is told as NOT SETTLED, with both figures.

## Printed beside (promised now, not scored, so that they are not looks after the fact)

The plain means of w24 and of bout, with counts and with the shares of cases having 2 wet hours or fewer and 12 or
more, for NOT FALLING, STALE, LATER, the seven finer classes of notice and the three classes; each finer class less
the class under 3 hours, within the strata of D_LS; the table of mean w24 by class and depth, with counts, and by
class and dry time; the weights of E_LS and E_LM by depth and of E_deep by notice; D_LS by half-year, by quarter of
the wind (floor 200), by airfield, for 2000 to 2012 and 2013 to 2025; LONG less SHORT under three other strata
(with the airfield added; within airfield, month of the year and dry time, without the hour; within airfield and
month of the year only, which is what the first draft would have scored); D_LS on onsets after 3 and after 12 dry
hours, and on rain or drizzle only; the LATER rains (a notice of 24 hours or more less under 24) and the STALE
falls against NOT FALLING; for the RISING glass, w24 by the time since its sign, without a line.

## Made-up worlds and other trials (fixed before the first try of this program; it must pass them before the real figures are made)

The worlds are the real rain beside the real glass OF ANOTHER YEAR: the glass at a case is read from the same
airfield's pressures 365 k days later (k from 1 to 10) or earlier, and each of those again with a week added and
with a week taken away: sixty worlds. In them the notice can tell nothing about the rain, while the seasons, the
hours of the day, the airfields and the clustering of rain in spells are as in the real reports. They are NOT like
the real pairing in two things, and are of unequal size: the shifted glass is the glass of any day, not of a day
when rain begins (falling less often, short notices rarer), and the further the shift the fewer cases find a glass
(my checker counted 41,288 at one year and 23,668 at ten). The unshifted pairing is never reckoned in this mode.

- **W0, nothing there.** For each of D_LS, D_MS, D_LM, D_FN, B_LS: the range holds nought in at least 52 of the 60
  worlds, and the mean of the 60 values is within 0.12 of nought. For each of D_wind, E_LS, E_LM, E_deep: 52 of 60,
  and the mean within 0.18. Printed with them, without a mark: the mean of LONG less SHORT under the strata of the
  two earlier tries.
- **W1, a planted length.** Two hours are added to w24 of every LONG case (not beyond 24). World by world, D_LS
  with the plant less D_LS without lies between 1.9 and 2.0 in every world, and so does E_LS; D_LS with the plant is
  clear above nought in at least 54 of the 60.
- **The leaks**, reckoned on the REAL glass at the REAL cases with no rain in the reckoning at all (the outcome is
  a planted quantity made from the glass). A planted depth and no length (0.15 of an hour for each hPa of the
  fall): E_LS and E_LM each within 0.10 of nought. A planted length and no depth (0.04 of an hour for each hour of
  the notice, up to 72): E_deep within 0.10 of nought. This is where the real joint spread of notice and depth is
  tried.
- **The small checks** of the readers on hand-made texts and series (27 of them, in `glass.py`: the pressure
  group; a plain fall and rise; a rise of one passed over and a rise of two beginning a new fall; gaps; the window;
  the sign; live and stale; breaks met and not met; the bout) all pass. Beyond them the reading of the glass is
  guarded by my checker's own reader, written from the first draft's words, which gave my state, top, depth and
  notice in every one of the 45,983 cases once the order of the two tests was the same; it will be written again
  from this sheet for the scoring.
- Printed, without a mark: in how many of the 60 worlds a plant of HALF AN HOUR on LONG is clear in D_LS and in
  E_LS, and a plant of two hours in E_LS. That is what "not clear" can mean.
- What the marks can and cannot catch: "52 of 60" catches ranges that hold nought fewer than about 80 times in 100;
  it cannot tell 90 from 95. The marks on the means catch a lean of a tenth of an hour or so.
- The marks of W1 in the first draft (a band of 1.7 to 2.1 in 18 of 20 worlds) could not be met: the band was
  narrower than the worlds' own scatter (my checker's try had 9 of 20). The marks here were set after that try and
  after my one rehearsal, and before any run of this program's worlds.
- If a mark fails, the fault is found and mended and all are run again; what failed is told on the page. No pass
  mark is weakened after a try of this program.

**What the tries showed (the marks above were not changed).**

- FIRST TRY (`out/worlds-try1.out`; strata: airfield, month of the year, quarter of the day): three marks failed.
  With nothing planted D_LM leaned -0.19 and D_wind -0.26 (51 of 60 ranges held nought), and D_LS -0.09. The
  cause is the mend itself: once only the FIRST rain since the sign is counted, a long notice can be had only after
  an equally long dry spell, and rain that ends a long dry spell is followed by fewer wet hours whatever the glass
  did. So the dry time went into every stratum. (Two marks of W1 also "failed" because my program compared 2.0000000000000004
  with 2.0; it now allows a billionth.)
- SECOND TRY (`out/worlds-try2.out`; strata: airfield, month of the year, dry time): every mark passed, but with
  nothing planted D_LS leaned +0.118 and D_MS +0.110, the second far too steadily for chance (its spread across
  the worlds is 0.18). I tried nine choices of strata on the same sixty worlds (`scratch/try_lean.py`,
  `scratch/lean.out`; no real pairing): the lean of D_MS goes when the hour of the day is in the strata (+0.008
  with 3-hour blocks), and neither the airfield nor finer classes of dry time matter. Short notices bunch at the
  two daily ebbs of the pressure (in the shifted worlds 40 in 100 of them begin between 12 and 17 h, where a class
  without a tide would have 25; at the real cases 30 in 100 do, and 32 between 00 and 05 h), and rain that begins
  in the afternoon is briefer. So the 3-hour block went into the strata of the D figures, and
  the airfield came out to keep the strata from growing too thin (it is printed beside).
- THIRD TRY (`out/worlds.out`, the program as sealed): every mark passes. With nothing planted the means are D_LS
  +0.056, D_MS +0.008, D_LM +0.070, D_FN -0.013, B_LS +0.080, D_wind +0.078, E_LS +0.112, E_LM +0.044, E_deep
  -0.053; the ranges hold nought in 56 to 59 of 60. The leaks: a planted depth passes into E_LS as +0.012 of an
  hour and into E_LM as +0.019 (where it makes D_LS +1.61); a planted length passes into E_deep as +0.067 (where
  it makes the plain difference +0.88). What the figures can see: in these worlds, which have a third of the real
  LONG cases, half an hour planted on LONG is clear in D_LS in 20 worlds of 60 and in E_LS in 7; two hours are
  clear in D_LS in all 60 and in E_LS in 44. So E_LS can miss an effect of an hour, and a "not clear" there says
  little.
- What remains: leans of up to a tenth of an hour toward the rhyme may be in the real figures; a difference is
  called the rhyme only from half an hour up.

## Rules

- The family of replays is fixed: one program, `src/glass.py`, modes `count`, `worlds`, `rehearse`, `real`; the
  real mode refuses to run before the seal. The checker scores the sealed sheet by a program of its own written
  from these words.
- Before the seal: the program is read again against this sheet (it was begun before the mend); the saved outputs
  of count and worlds are checked against what this sheet says of them.
- After the scoring: every printed-beside table is read before anything is written; an average over airfields,
  months, quarters of the day or of the wind is split before "it holds" is said of it; a sentence about which of
  two things is larger is tried under each choice of strata.

## What was changed in the one mend (after reader-1.txt, reader-2.txt, reader-3.txt and check-self-59)

1. A falling glass must be LIVE (all three readers): a glass that fell and then lay flat is STALE, a class apart.
2. Only the FIRST rain since the sign is in SHORT, MIDDLE and LONG (all three readers; the checker asked for it
   beside): LATER rains are a class apart. I counted rain before the onsets to do this; no rain after them.
3. The quarter of the day is in every stratum (two readers on the daily tide; the checker's unexplained +0.09 in
   worlds with nothing there).
4. "Calendar month" is now the month of the year (twelve) or the month of the record (312), each named (all four).
5. E_LS is said to speak for middling falls only, its weights are printed, and E_LM is added for the deep falls;
   E_deep has seven classes of notice, the same other strata as E_LS, and a trial of its own (all four).
6. D_wind is a line, in place of a line on the sign of four point values, one of which was under its floor.
7. False pressures: the single-figure screen of the first draft let pairs and blocks through. BREAKS replace it,
   and nothing after an onset is read (a middle-of-three reading, which I tried in between, would have used the
   report after the onset).
8. The order of the gap and window tests, the beginning of the record, two rows at one time, the rising glass's
   sign, the open cases and the bout's end are written out; floors say what happens to a line (void).
9. The reading rules have a least size (half an hour) and a sentence for each outcome; L6 is one line at 0.30.
10. The worlds: sixty for twenty; marks for every figure a line rests on; W1's mark made meetable; the leaks tried
    on the real glass with no rain; what the marks cannot catch is said.
11. "What I have seen" has the veering study, the wind standing in for the glass, the rehearsal, the checker's try
    and what was chosen after counts; L5 is marked in part seen and kept out of the fresh tally.
12. The chances were set again: L1 0.80 as before; L2 is a new line (the first draft's L2, a point value of 1.5
    hours at 0.40, is dropped); L3 0.70 to 0.75; L4 0.50 to 0.55; L6 0.40 to 0.30; L7 0.80 to 0.75; L9 0.60; L10
    and L11 are new lines in old places; L12 0.70 to 0.65. Not taken: adding the airfield to the strata of the E
    figures and of D_wind (they would be too thin).

## What was changed after the tries of the worlds (before the seal; no real pairing seen)

13. After the first try: the DRY TIME before the onset is in every stratum (the first-rain rule of change 2 had
    made a long notice a long dry spell).
14. After the second try: the 3-HOUR BLOCK of the day replaces the quarter of the day in the strata of the D
    figures (change 3 had the quarter; the trial showed the 3-hour block is what removes the lean), the airfield
    comes out of them, and the E figures and D_wind take the half-year for the month of the year, to keep their
    strata from thinning. L11's figure is within half-year, dry time and quarter of the day.
15. The chances were set a third time, since every comparison is now among rains after equally long dry spells:
    L1 0.80 to 0.70; L2 0.60 to 0.45; L3 0.75 to 0.65; L4 0.55 to 0.50; L6 0.30 to 0.25; L8 0.75 to 0.65; L9 0.60
    to 0.50; L10 0.75 to 0.65; L11 0.70 to 0.60; L12 0.65 to 0.55; L5, L6b and L7 as they were.
