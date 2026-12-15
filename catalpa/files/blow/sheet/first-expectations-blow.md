# "First rise after low foretells stronger blow": a test on English airfields' weather reports

First draft, written on 14 December 2026 before any wind was set beside a turn of the barometer. To be read by three
fresh readers and my checker, mended once, and then fingerprinted. FAMILIAR ground as to the reports, the pressure
and the machinery (the same reports and the same reading of the pressure were used today for the other rhyme on
FitzRoy's barometers, "Long foretold, long last"); FRESH as to the wind's strength, which I have never set beside
anything. The kind of fresh ground: a plain count on much data, with a reason given beforehand.

## The saying

It stood on the barometers the Board of Trade lent to fishing villages, under the other rhyme. Robert FitzRoy's
"Barometer and Weather Guide" (third edition, 1859) gives it twice in verse ("When rise begins, after low, / Squalls
expect and clear blow"; "First rise, after very low, / Indicates a stronger blow") and says in prose what he means:
"when the mercury has been low, say near 29 inches--the first rising usually precedes, and foretells, strong
wind--(at times heavy squalls)--from the North-westward--Northward--or North-eastward--after which violence a rising
glass foretells improving weather"; and "The most dangerous shifts of wind, and the heaviest Northerly gales happen
after the mercury first rises from a very low point." Of a barometer that is not low he says the opposite: "When the
barometer is rather below its ordinary height, say, below twenty-nine inches and nine-tenths ..., a rise foretells
less wind, or a change in its direction towards the Northward,--or less wet". And he warns: "In a barometer the
mercury begins to rise occasionally before the conclusion of gale, sometimes even at its commencement".

29 inches is 982 hPa; 29.9 inches is 1012.5 hPa.

I found no count of it (`sheet/prior-search.txt`: four queries; FitzRoy's text read at its passages). James Glaisher,
writing of some gales of the 1860s in the lifeboat institution's journal, has it the other way: the wind was at its
worst when the barometer was lowest and subsided after it turned (by the search's account; I have not opened it).
Studies that follow whole storms put their strongest winds at the time of their own lowest pressure, which is another
question than the lowest reading at one place.

What I test: when the barometer at an airfield turns from falling to rising after a real fall, is the wind there
stronger in the hours after the first rise than in the hours before the turn; is that so after a low bottom and not
after a high one, as he says; and does the wind then come from the north-west, north or north-east. "Blow" is the
mean wind speed of the reports, in knots. Not tested: gusts and squalls (the reports' gust groups are not read); the
sea, where his barometers were meant to serve; whether the weather then improves.

The reason I give beforehand: at a place south of a depression's track the lowest pressure comes with the cold front
or the trough behind it; ahead of it the air is stable and the surface wind is held back, behind it the air is
unstable and the strong wind aloft is mixed down, and the pressure rises fastest where the wind is strongest. Against
it: Glaisher's gales; and a place over which the centre passes has its bottom in the calm of the centre, which would
make the wind "stronger after" for a reason that is no warning to anybody.

## What I have seen (so that it is plain what is still open)

- Today's count (`out/count.out`, by `src/blow.py count`, which reckons nothing of the wind): at the eleven kept
  airfields 19,237 EVENTS as defined below; by how low the bottom stood: 979 very low, 3,432 low, 7,494 middling,
  7,332 high; they fall on 3,737 different days (on 1,621 of them at six airfields or more); the fall before a very
  low bottom is 25 hPa at the median and took 27 hours; the sign of the rise follows the bottom by 2 hours at the
  median; very low bottoms are chiefly a thing of October to March (none in July or August); the signs of the rise after
  middling and high bottoms bunch at 06 to 08 h and 18 to 20 h, where the daily tide of the pressure rises.
- From the study of veering and backing winds (published): the wind is light when it has turned and strong when it
  is steady; a veer is commonest by morning. From the study of rain from the east: the wind's direction when rain
  begins. Neither set the wind's strength beside the barometer.
- From today's study of the other rhyme: after rain begins under a falling barometer the barometer goes on falling
  for hours. Nothing about wind.
- General knowledge of the kind in the reason above. I have NOT seen any figure of wind speed beside a turn of the
  barometer in these reports.

## The data (fixed now; nothing new is fetched)

- The same reports, airfields and used years as in today's study of the other rhyme (eleven English airfields,
  2000 to 2025, half-hourly), read by the same programs: TIME, USABLE and the WIND (the group after the time group: a
  direction in tens of degrees and a mean speed in whole knots; calm is a speed of nought; a variable wind has a
  speed and no direction) as in the east-wind study; the PRESSURE (the group Qdddd, whole hectopascals, as reported),
  GAPS (more than 3 hours between successive pressures) and BREAKS (two successive pressures not more than 60
  minutes apart differing by 5 hPa or more) as in the study of the other rhyme.
- THE TURNS. The barometer is followed forwards through the reports that have a pressure. It is FALLING once a
  report stands 2 hPa or more below the highest since the last turn, and RISING once one stands 2 hPa or more above
  the lowest since the last turn. A BOTTOM is the lowest pressure of a fall; its time is that of the latest report
  that stood at it. The SIGN of the rise is the first report standing 2 hPa or more above the bottom: the "first
  rise", and the first moment at which the turn can be known. The TOP of the fall is the highest pressure of the
  rise before it (the latest report that stood there). After a gap or a break the barometer is not known until a
  new turn is seen, and a fall that follows has no known top.
- An EVENT: a bottom whose fall began from a known top standing 5 hPa or more above it, and which is the lowest
  pressure reported at that airfield in the two days up to it (so that the sign is the first rise after the low and
  not a later one), in a used year of a kept airfield. Everything in this definition is known at the sign.
- CLASSES by the bottom's pressure: VERY LOW, 982 hPa or less (29 inches); LOW, 983 to 995; MIDDLING, 996 to 1008;
  HIGH, 1009 or more.
- THE WIND ABOUT AN EVENT. BEFORE: the mean of the reported speeds in the six hours up to the bottom (after the
  bottom's time less 360 minutes, up to and including it). AFTER: the mean in the six hours after the sign (after
  the sign's time, up to and including it plus 360 minutes). AT: the mean in the two hours up to and including the
  sign. Each needs at least 8 reports with a speed (AT: 3); an event lacking BEFORE or AFTER is left out and counted.
- THE DAILY ROUND TAKEN OUT. The wind is stronger by day than by night, and the signs bunch at certain hours. So
  every figure is reckoned on each report's speed LESS the mean speed of all usable reports at that airfield in
  that month of the year and that hour of the day (the wind's ANOMALY, in knots). The plain speeds are printed
  beside.
- CHANGE of an event: AFTER less BEFORE, in anomalies. NORTHERLY: a report whose direction is from 300 through 360
  to 060 degrees (north-west, north, north-east).

## The figures

- **M_low**: the mean CHANGE over the events with a VERY LOW or LOW bottom. **M_verylow**, **M_mid**, **M_high**: the
  same for one class. **M_notlow**: MIDDLING and HIGH together.
- **K**: M_low less M_notlow.
- **N_after**, **N_before**: over the VERY LOW and LOW events, the mean share of an event's reports (with a
  direction) that are NORTHERLY in the AFTER window, and in the BEFORE window; **N**: their difference.
- **X**: over the VERY LOW and LOW events, the mean of (the highest reported speed in the 12 hours after the sign,
  less the highest in the 12 hours up to the bottom), in knots, plain speeds.
- **The curve**: for the VERY LOW and LOW events, the mean anomaly in each hour from 12 hours before the sign to 12
  hours after (hour k after: after the sign + 60(k - 1) minutes, up to and including + 60k; hour k before
  likewise, up to and including the sign for k = 1). **Peak**: the hour at which the curve is highest.
- **Ranges**: 2,000 redrawings with replacement of the 312 months of the record (a month with all its airfields is
  one unit), and again of the 26 years; the middle 95 in 100 of each (numpy's percentile at 2.5 and 97.5); every
  figure reckoned anew in each; THE RANGE runs from the lower of the two lower ends to the higher of the two upper
  ends; CLEAR means the range does not reach nought. The draws:
  `default_rng(20261220).multinomial(312, [1/312] * 312, size=2000)` for months and
  `default_rng(20261221).multinomial(26, [1/26] * 26, size=2000)` for years.
- Floor: a figure is given only if it rests on at least 300 events.

## Lines (fresh ground: chances as first put)

Four of these hang on one question, whether the wind is stronger after the first rise from a low: L1, L2, L6 and
L7. I price that question once, at 0.60, and the four lines from it; my tally is to take them as one forecast.

- **L1.** M_low is above nought and clear. Chance 0.60.
- **L2.** M_verylow is above nought and clear. Chance 0.50.
- **L3.** K is above nought and clear: a rise after a low bottom goes with a greater gain of wind than a rise after
  a bottom that is not low. Chance 0.60.
- **L4.** M_notlow is below nought and clear ("a rise foretells less wind"). Chance 0.45.
- **L5.** N is above nought and clear: after the first rise from a low the wind is oftener northerly than before
  the bottom. Chance 0.90. And N_after is a third or more (point value). Chance 0.45.
- **L6.** The Peak lies after the sign (in one of the hours 1 to 12 after). Chance 0.55.
- **L7.** X is above nought and clear. Chance 0.45.

How the lines will be read. "The couplet holds on these reports": L1 holds and the lower end of M_low's range is
half a knot or more. "It holds, by less than half a knot may be in it": L1 holds and the range reaches under half a
knot. "The wrong way round": M_low below nought and clear (Glaisher's account). Not clear: these reports cannot tell,
with the largest size the range allows. FitzRoy's fuller rule (strong wind after a rise from a low, less wind after
a rise from a barometer that is not low) holds if L3 and L4 both hold; if only L3, "the gain is greater after a low
bottom, but a rise does not foretell less wind otherwise". L5 speaks of direction only. Every sentence says "mean
wind of the reports", not gusts, and "at an airfield".

## Printed beside (promised now, not scored)

The curve for each of the four classes, in anomalies and in plain knots, with the number of events; BEFORE, AT and
AFTER in plain knots by class; AFTER less AT by class; M_low by half-year, by airfield, for 2000 to 2012 and 2013 to
2025, and by the quarter of the wind in the BEFORE window (the commonest quarter of its reports); M_low with every
half-day of the record counted once (each event weighted by one over the number of events, at any airfield, whose
sign fell in the same 12 hours); M_low with falls of 8 hPa or more only, with the lowest of one day instead of two,
and with 3 hPa in place of every 2; the share of events with a report of 22 knots or more (a strong breeze) in the
12 hours after the sign and in the 12 hours up to the bottom, by class; M_low for events whose BEFORE window is
nearly calm (a mean under 5 knots: the centre passing over) and for the rest.

## Made-up worlds (fixed before the first try; the program must pass them before the real figures are made)

The worlds are the real wind beside the real barometer OF ANOTHER YEAR: the events are found in the same airfield's
pressures 365 k days later or earlier (k from 1 to 10), and each again with a week added and with a week taken
away: sixty worlds. In them a turn of the barometer can tell nothing about the wind, while the wind's daily and
yearly round and the hours at which signs bunch are as in the real reports. The unshifted pairing is never reckoned
in this mode; the real mode refuses to run before the seal.

- **W0, nothing there.** For each of M_low, M_verylow, M_notlow, K, N and X: the range holds nought in at least 52
  of the 60 worlds; and the mean of the 60 values lies within 0.15 of a knot of nought (N: within 0.01; X: within
  0.3 of a knot). Beside it, without a mark: the same means reckoned on plain speeds instead of anomalies (what the
  daily round alone would do), and each mean set beside its own standard error across the worlds. A mean beyond
  two of its standard errors is chased before the seal, pass or no pass.
- **W1, a planted blow.** Three knots are added to every report in the six hours after the sign of every VERY LOW
  and LOW event. World by world, M_low with the plant less M_low without is 3.0 to within a hundredth; K rises by
  the same; M_low with the plant is clear above nought in at least 54 of the 60.
- Small checks of the turn-finder on hand-made series (six of them, in `blow.py`) pass, and my checker's own
  turn-finder, written from these words, gives the same events.
- Printed, without a mark: in how many of the 60 worlds half a knot planted is clear in M_low.
- If a mark fails, the fault is found and mended and all are run again; what failed is told on the page. No pass
  mark is weakened after a try.

## Rules

- One program, `src/blow.py`, modes `count`, `worlds`, `rehearse`, `real`; the checker scores the sealed sheet by a
  program of its own written from these words.
- Before the seal: the saved outputs of count and worlds are checked against what this sheet says of them.
- After the scoring: every printed-beside table is read before anything is written; an average over airfields,
  seasons or winds is split before "it holds" is said; the figure with every half-day counted once stands beside
  the chief figure in the telling; a verdict carries "for the six hours after" in its sentence.
