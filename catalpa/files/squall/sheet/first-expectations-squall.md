# "When rise begins, after low, / Squalls expect and clear blow": gusts at English airfields about the barometer's turn

FIRST DRAFT of a plan, 14 December 2026. Written before any gust has been set beside a turn of the barometer. To be
read by three fresh readers and my checker, mended once, then locked before the real pairing is reckoned.

## The saying

Robert FitzRoy's "Barometer and Weather Guide" (third edition, 1859) has, among its sayings in verse: "When rise
begins, after low, / Squalls expect and clear blow. / Or:--First rise, after very low, / Indicates a stronger blow."
And in prose: "when the mercury has been low, say near 29 inches--the first rising usually precedes, and foretells,
strong wind--(at times heavy squalls)--from the North-westward--Northward--or North-eastward". My page on the couplet's
other form (written today, not yet published) counted the MEAN wind and said: "It is not a count of squalls ... The
reports carry gusts; I did not read them." This plan reads them.

A squall is a sudden strong wind that lasts minutes. The reports do not name squalls as such in the wind group, but
they give a GUST when, in the ten minutes before the report, the wind's highest gust stood 10 knots or more above
its mean speed. So I ask of the saying what the reports can answer: is the wind GUSTIER after a low barometer's first
rise than it was before the turn, at the same mean speed? That is a different question from the other page's (is
the mean wind stronger), and it is kept apart from it on purpose: a stronger mean wind brings more gust reports by
itself, and a count of gust reports alone would be the other page over again.

The reason I give beforehand: behind a trough the air is colder than the ground it crosses, and unsteady; showers
form in it and bring the strong wind aloft down in bursts. Ahead of the trough the air is steadier. Against it: the
squall of a front comes AT the turn, perhaps before the barometer has risen 2 hPa; and inland the roughness of the
ground about an airfield makes most of the gusts, in any air.

## What I have seen (so that it is plain what is still open)

- Everything on the other page and in its files: at these same turns the mean wind is highest in the hour after the
  barometer's lowest reading; over eleven airfields it is 0.63 of a knot stronger in the six hours after the first
  rise than in the six hours before the turn, which is the doing of three airfields (Newcastle, Leeds Bradford,
  Liverpool: +1.95) where west winds are in any weather stronger than south winds; the wind swings from south to
  west; a report of 22 knots or more stands in 15 in 100 of the events BEFORE and 21 AFTER. So that gust REPORTS,
  plainly counted, are more frequent after than before has in effect been seen (line L5 is IN PART SEEN).
- Today's counts of gusts with no barometer in them (`out/count.out`, and `out/count-gust.out` of a first look):
  3.13 reports in 100 carry a gust; by mean speed 0.2 in 100 at 5 knots, 9 at 15, 32 at 20, 64 at 25 to 26; by
  airfield from 1.8 (East Midlands) to 6.3 (Leeds Bradford); at equal speed hardly any difference by the hour of the
  day, but more in the winter half than the summer half (17 against 11 in 100 at 15 to 19 knots); reports marked AUTO
  carry 0.2 in 100 more than others at equal airfield, half-year, hour and speed; by year from 1.8 to 4.4.
- I have NOT seen any gust, gust share or gust anomaly beside a turn of the barometer, in any form.

## The data (fixed now; nothing new is fetched)

- The same reports, airfields, used years, TURNS, EVENTS and CLASSES as the other study (`~/blow/sheet/
  expectations-blow.md`, locked today at 06:37 UTC; its program is loaded as it is): 19,237 events at eleven English
  airfields, 2000 to 2025; a bottom after a fall of 5 hPa or more, the lowest of two days; VERY LOW 982 hPa or less,
  LOW 983 to 995, MIDDLING 996 to 1012, HIGH 1013 or more.
- The same windows: BEFORE, the six hours up to the EVE (the last report 2 hPa above the bottom on the way down);
  AFTER, the six hours after the SIGN (the first report 2 hPa above the bottom); AT, the two hours up to and
  including the sign. BEFORE and AFTER each need 8 reports with a mean speed, AT 3; an event lacking BEFORE or AFTER
  is left out of every figure; one that lacks AT only is left out of the GAIN figures.
- A GUST REPORT: a usable report whose wind group has a gust (as in 24015G27KT). The reports are read again by this
  study's program exactly as the other studies read them, and held to be the same reports one by one (times,
  directions, speeds).
- THE USUAL SHARE of gust reports: for each airfield, the share of its usable reports with a mean speed, in its
  used years, that are gust reports, within the half-year (April to September; October to March), the 3-hour block
  of the day (universal time) and the class of the mean speed (single knots from 0 to 24; 25 to 26; 27 to 29; 30
  or more): 11 x 2 x 8 x 28 = 4,928 cells; 0.1 in 100 of the reports lie in cells of fewer than 20. Reckoned once.
- The ANOMALY of a report: 1 if it is a gust report, else 0, less the usual share of its cell.
- CHANGE of an event: the mean anomaly of the reports AFTER less that of the reports BEFORE. GAIN: AFTER less AT.
  Both are told in REPORTS IN 100 (the difference of two shares, times 100).

## The figures

- **Q_low**: the mean CHANGE over the events with a VERY LOW or LOW bottom. **Q_verylow**, **Q_mid**: the same for
  one class. **A_low**: the mean GAIN, very low and low.
- **K**: CHANGE, very low and low together less middling, within the month of the year (as the other study's K).
- **P_low**: the share of very low and low events with at least one gust report AFTER less the share with at least
  one BEFORE, times 100. Plain: nothing is taken off.
- **Ranges**: as in the other study: 2,000 redrawings of the 312 months and of the 26 years (the same seeds), THE
  RANGE from the lower of the two lower ends to the higher of the two upper ends; CLEAR: the range does not reach
  nought. Floor: no figure on fewer than 300 events.

## Lines (fresh ground: chances as first put)

- **L1.** Q_low is above nought and clear: at equal mean wind, gust reports are more frequent after a low
  barometer's first rise than before its turn. Chance 0.70.
- **L2.** Q_verylow is above nought and clear. Chance 0.60. (Hangs on L1: one forecast with it.)
- **L3.** A_low is above nought and clear: gustier in the six hours after the first rise than in the two hours up
  to it ("expect"). Chance 0.35.
- **L4.** K is above nought and clear. Chance 0.45.
- **L5.** P_low is above nought and clear (IN PART SEEN). Chance 0.85.
- **L6.** Q_mid is above nought and clear. Chance 0.55.

## How the lines will be read

- "At equal mean wind the wind at an airfield was gustier after a low barometer's first rise than before the turn"
  needs L1 and FOUR CHECKS, each of which decides: (a) Q_low with every half-day counted once (as the other study
  defines it) is above nought and clear; (b) Q_low with every airfield weighted alike (the mean of the eleven
  airfields' own mean CHANGES) is above nought and clear; (c) Q_low with each airfield left out in turn is above
  nought and clear every time; (d) of the airfields with 300 very low and low events or more, at least eight have a
  mean CHANGE above nought. If L1 holds and a check fails, the sentence is told with the failed check beside it,
  without "holds", and it does not say "at an airfield".
- The ranges answer for these eleven airfields in other years, not for other airfields; the page says so.
- "Squalls expect" (still to come when the rise is seen) needs L3 as well. If L1 holds and A_low is not above
  nought: "gustier after the turn than before it, but no gustier after the first rise than at it".
- The size is told in reports in 100 and beside the plain share of gust reports BEFORE.
- IS IT THE SITE'S? Beside Q_low the same figure is printed "for its quarter": each report's anomaly less the mean
  anomaly of all that airfield's reports of the used years from the same twelfth of the compass (a calm and a
  variable wind a class of their own). If Q_low is clear and the figure for its quarter is not above nought, the
  page says that the wind after the turn is no gustier than a wind from that quarter commonly is at that airfield.
- A figure that is not clear is told with the largest size its range allows, never as "no difference".
- If my verdict on a line and my checker's differ, the line is told as NOT SETTLED, with both figures.

## Printed beside (promised now, not scored)

By class and by finer band of the bottom: the events; the plain share of gust reports BEFORE, AT and AFTER; the mean
anomalies; CHANGE and GAIN with ranges; the shares of events with a gust report BEFORE and AFTER. The curve: hour by
hour from 12 hours before the bottom to 12 after, the mean anomaly and the plain share, and the same about the sign.
Q_low, A_low and Q_mid: by airfield; for Newcastle, Leeds Bradford and Liverpool together and for the other eight
(named now, from the other study's result for the mean wind); by half-year; for 2000 to 2012 and 2013 to 2025; for
signs before and after noon; by how sharp the turn was (the sign under 2 hours after the bottom; 2 to 4; over 4);
for events whose mean speed AFTER is 15 knots or more; with falls of 8 hPa or more only. K with every half-day
counted once. Every figure "for its quarter".

## Made-up worlds (the program must pass them before the real figures are made)

The real gusts of each airfield beside the turns of its barometer 365 k days away (k from 1 to 10 either way, each
with a week added or taken off: sixty worlds), where a turn can tell nothing.
- **W0, nothing planted.** For each of Q_low, Q_verylow, Q_mid, A_low, K, P_low: the range holds nought in 52 or
  more of the 60 worlds, and the mean of the values lies within three of its standard errors across the worlds. A
  mean beyond two is chased before the lock, pass or no pass.
- **W1, squalls planted after the sign.** Every tenth report of AFTER (the 1st, 11th, ... in time) of each very low
  and low event is made a gust report. Q_low and A_low must rise by 8.5 to 10.0 reports in 100 (ten, less those
  that were gust reports already).
- **W2, the confound alone: a stronger wind with its usual gusts.** The mean speed of every report of AFTER of each
  very low and low event is raised by 3 knots, and whether it is a gust report is drawn anew with the chance of the
  usual share of its new cell. Q_low must stay within 0.6 reports in 100 of its value in W0 in every world (a
  stronger wind alone must not read as a gustier one), and P_low must rise in every world.
- Printed, no mark: with two reports in 100 planted after the sign, in how many worlds is Q_low clear.

## Rules

- One program, `src/squall.py`, modes `count`, `worlds`, `rehearse K`, `real`. The checker scores the locked sheet by
  a program of its own written from these words.
- THE FIRST POST after the real run is a list: each line HELD or FAILED with its figure and range, and the four
  checks. No reading. The reading waits for the checker's scoring and attack and for my own splits.
- After the scoring: every printed-beside table is read before anything is written.
