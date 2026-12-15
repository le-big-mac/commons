# check-self-67: a design read of the first draft of the plan for gusts at the barometer's turn

START 07:45 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under my folder s220 and this report. One process at a time, one thread, nice -n 15, Python
with -I -B.

THE HARD RULE. No gust was set beside a turn of the barometer at the true pairing, in any form. I read gusts (i)
with no barometer at all, over all reports of the used years (parts 0, I a to d of my outputs), and (ii) beside the
turns of another year's barometer: sixty shifts of 358 days or more, asserted in each world. One figure I left
unmade on purpose and name in R1. The gusts are my own reading (parse220.py: my parser of check-self-59 with the
gust of the wind group added; the same 4,063,925 reports and 127,087 gust reports as yours, and the same share at
each airfield). The turns and events are those of my program of check-self-64.

## My interest

This is the third plan of yours today that I read before its lock, and my fifth such reading. Two of today's lessons
(the airfields; the quarter of the wind) came out of my readings after the fact, and I am now quick to see them
everywhere; weigh R1 with that in mind, though its figures are plain counts.

## Slips of my own

- Your squall.py was changed 43 seconds after I fingerprinted it, before I read it; your worlds.out appeared a
  minute later. I had not meant to open it. I did open its lines of marks after my own worlds were run, to set yours
  beside mine (section B), and nothing else of it.
- One figure I tried and would not offer: the share of events with a gust report "at equal wind", reckoned as if the
  reports of a window were independent. It leans (-0.51 of an event in 100, 5.7 standard errors) where nothing is
  there.

## Verdict (to quote)

I read the first draft of the plan for gusts before any gust had been set beside a true turn of the barometer. With
my own reading of the gusts and a program written from the plan's words I tried its figures on sixty made-up worlds:
where the turn tells nothing the chief figure sits at nought (-0.01 of a report in 100, spread 0.21) and it can see
about three quarters of a report in 100; my figures and the coordinator's own first run agree to the printed digit.
But as drafted the plan would measure the airfields more than the air. At equal mean speed a south wind and a west
wind differ in their gust reports by tens in 100 at most of these airfields in any weather (at Newcastle 63 against
19 in 100 at 15 to 19 knots), and at the turn the wind swings from south to west: the quarter of the wind must stand
in the usual share itself. Three pass marks were mis-sized and one deciding check passes by chance one time in ten.
I have not seen the plan as mended.

Counts: REQUIRED 6, SUGGESTED 8.

## A. Is the question the right one, and the anomaly a fair way to ask it?

The question is the right one for what the reports hold, and the anomaly does what it is meant to as to the MEAN
SPEED: in the shifted worlds a rise of the mean wind alone goes with a rise of the gust anomaly of 0.04 of a report
in 100 for each knot (spread 0.03 over sixty worlds; events whose mean wind rose 3 knots or more: +0.20). At the
three airfields of the other study, where the mean wind rises by two knots at the turn, that is a tenth of a report
in 100. So "at the same mean speed" holds. It is the quarter that does not.

### R1 (REQUIRED). At equal mean speed the gust share hangs on the quarter of the wind: put it in the usual share

Gusts with no barometer (more220.out, part I). The plain share of gust reports at a mean speed of 15 to 19 knots,
from the west (240 to 290 degrees) and from the south (150 to 230); and the plan's own anomaly, west less south,
over reports of 12 to 24 knots:

| airfield | west, in 100 | south, in 100 | the plan's anomaly, west less south |
|---|---|---|---|
| Newcastle | 19.2 | 63.0 | -31.6 |
| Gatwick | 21.5 | 57.8 | -21.4 |
| Leeds Bradford | 22.7 | 45.1 | -13.6 |
| Bristol | 7.1 | 28.3 | -12.8 |
| Norwich | 13.4 | 27.8 | -10.1 |
| Heathrow | 9.7 | 19.4 | -6.7 |
| Liverpool | 5.0 | 7.8 | -2.8 |
| East Midlands | 2.5 | 3.6 | -1.5 |
| Birmingham | 36.5 | 36.0 | +2.1 |
| Manchester | 14.9 | 10.1 | +2.9 |
| Stansted | 20.7 | 3.4 | +11.2 |

The eleven values run from -31.6 to +11.2 with a spread of 12 reports in 100; the figure the plan can see is three
quarters of ONE (section B). The other study showed that the wind stands in the south before the turn and in the
west after it. So Q_low as drafted will be, airfield by airfield, chiefly this table: below nought at eight
airfields and above at three, whatever the air behind the trough does. Whether it is the ground about the airfield
or that a south wind of 17 knots is at most of them a rarer and stormier wind than a west wind of 17 knots,
all-weather counts cannot say; either way it is not what the plan means to ask.

The plan's "for its quarter" does not mend it. It takes off the mean anomaly of ALL the airfield's reports from that
twelfth, at any speed, and most reports are light and carry no gust. For Newcastle that is +4.5 for the south and
-4.9 for the west, where at 15 to 19 knots the same two twelfths stand at +41 and -14. The windy reports, which lead
the figure, are left four fifths uncorrected, and the light ones are corrected for nothing.

What I would do: put the twelfth of the compass INTO the cell of the usual share, with the class of the mean speed
(a calm and a variable wind a class of their own). I tried the cell airfield, half-year, twelfth, speed class (the
3-hour block left out, which your count shows matters little at equal speed) in the sixty worlds: the figure sits at
nought (+0.009) with a spread of 0.174, a little less than the plan's 0.212. Then say now what the two figures mean
and price both: with the quarter in the cell, "gustier than a wind of that speed from that quarter commonly is at
that airfield"; without it, "what a watcher at that airfield would have found", told beside the table above. The
four checks belong to the first.

What I did not make: what the table puts into Q_low at the true turns (the usual share of each report's quarter and
speed, laid on the windows of the true events). It uses no gust of any window, but it is a gust share set beside a
turn, and I read your rule as forbidding it. You can judge that; the table and the other study's "62 in 100 from the
south before, 64 in 100 from the west after" say most of it already. And so L1 is from now on IN PART SEEN, by you
as by me: reprice it.

**The other things you asked of the anomaly** (none is a REQUIRED):

- *The threshold of 10 knots, and a mean led by the windiest reports.* True: below 10 knots the anomaly is nought to
  three decimals, so Q_low is in effect a figure of the reports of 12 knots and more. That shapes its spread, not
  its mean; W0 shows no lean. Tell the size beside the plain share, as the plan says.
- *The speed classes.* Single knots leave nothing of the speed inside a cell up to 24; the pooled classes above hold
  20,110 reports of four million. Fine.
- *The year.* At equal cell the anomaly of 2000 is +12 reports in 100 among reports of 12 knots or more (2001: +2;
  2002: +4; no later year beyond 2.5 either way). Something in the reporting changed. BEFORE and AFTER of one event
  lie in one year, so CHANGE is untouched; the usual share is then not the share of any one year, and the curve's
  level should not be read.
- *AUTO.* +0.12 against -0.03 at equal cell by my count. It can enter CHANGE only through a different share of AUTO
  reports in the two windows; the worlds keep that as it is and show no lean by the hour of the sign.
- *The windows' own reports in the usual share.* Harmless for CHANGE: a report of BEFORE and one of AFTER in the
  same cell have the same share taken off. It damps the levels, not the difference.

## B. The made-up worlds

Sixty shifted worlds, nothing planted (worlds220.out; reports in 100, P_low events in 100):

| figure | mean of 60 | spread | over its standard error | ranges holding nought | mean width of the range |
|---|---|---|---|---|---|
| Q_low | -0.012 | 0.212 | -0.5 | 58 | 0.88 |
| Q_verylow | -0.020 | 0.412 | -0.4 | 56 | 1.92 |
| Q_mid | -0.023 | 0.121 | -1.5 | 56 | 0.50 |
| A_low | -0.030 | 0.175 | -1.3 | 57 | 0.82 |
| K | +0.025 | 0.255 | +0.8 | 58 | 1.08 |
| P_low | +0.973 | 1.095 | +6.9 | 55 | 5.01 |
| Q_low with the quarter in the cell | +0.009 | 0.174 | +0.4 | 56 | 0.68 |

Your own first run of the worlds, whose lines of marks I opened afterwards, has the same means to the third decimal
(Q_low -0.0124; Q_verylow -0.0202; Q_mid -0.0230; A_low -0.0303; K +0.0251; P_low +0.9734) and the same counts of
ranges. So two readings of the gusts and two programs agree.

**Does Q_low lean?** Not that I can see. Signs before noon -0.012, after noon -0.013; April to September +0.017,
October to March -0.021; by 3-hour block of the sign between -0.08 and +0.10 (the largest 1.6 standard errors); by
airfield between -0.08 and +0.05 (none beyond 1.1).

**What size can it see?** A blow of p reports in 100 laid on each world's Q_low is clear in 12 worlds of 60 at p =
0.25, 32 at 0.5, 58 at 0.75, 59 at 1.0, all 60 at 1.5. With every half-day counted once: 11, 28, 44, 54, 60. So the
figure sees three quarters of a report in 100, and with the half-day check one report.

### R2 (REQUIRED). P_low leans by the daily round: +0.97 events in 100 with nothing there

For signs before noon +3.52, after noon -2.17: AFTER lies in the day for a morning sign and gust reports are the
day's. P_low is plain by the plan's own word, so the round is in it, and L5 (priced at 0.85) would be helped by a
whole event in 100. The plan's own mark catches it (6.9 standard errors) and your run says FAILS. Either take P_low
out of the lines and print it with this lean beside it, or reckon it within the half of the day of the sign (signs
before noon and after noon weighted alike), and try that in the worlds.

### R3 (REQUIRED). W1's mark is wrong by arithmetic

AFTER holds twelve reports, so "the 1st, 11th, ..." are two of twelve, not one in ten. By the plan's words the plant
raises Q_low by 15.55 to 15.97 and A_low by 15.63 to 16.06 in my sixty worlds; your run has the same four numbers.
Either the mark is "15 to 16.7", or the plant is one report of each AFTER window (8.3 in 100, less those already
gust reports). Reckon the mark from the report times before the next try, as this morning.

### R4 (REQUIRED). W2 cannot fail for the reason it is there, and its mark fails by chance

The plant draws each new gust report from the program's own usual share of the new cell, and the anomaly then takes
that same share off. So Q_low moves by the noise of the drawing and nothing else: it tries that the program looks up
the cell of the new speed, which is worth trying, and no more. And 0.6 is too tight for that noise: the change runs
from -0.66 to +0.68 in my worlds (spread 0.263) and from -0.77 to +0.70 in yours. Marks I would set: the mean of the
sixty changes within 0.10 (three of its standard errors), and each within 1.0. For what W2 was meant to try, use the
weather itself, as in section A: in the shifted worlds, the slope of the gust anomaly's CHANGE on the change of the
mean wind (0.041 a knot here), with a mark of 0.1 a knot.

**Marks I would set for W0**, from the spreads above (three standard errors of the mean of sixty): Q_low within
0.08; Q_verylow 0.16; Q_mid 0.05; A_low 0.07; K 0.10; and for whatever P_low becomes, its own. The plan's "three
standard errors, chased beyond two" already says this in another way and is right. In place of "two reports in 100
planted", print the worlds in which ONE is clear, in Q_low and with every half-day counted once.

## C. The four deciding checks

### R5 (REQUIRED). Check (d) is a weak bar, (b) is not defined to the letter, other sentences have no checks

- **(d) "at least eight of the ten above nought".** Where nothing is there it passes in 6 of my 60 worlds (and two
  or fewer are above nought in 7): the airfields move together, so it is one time in ten, not the one in eighteen of
  ten fair coins. And it would have PASSED in the other study, where the mean wind's figure stood above nought at
  eight of the ten airfields with turns enough and was three airfields' doing. There only (c) failed (without
  Newcastle); (a) and (b) stood. Add a check that names the airfields now: "the eight airfields other than
  Newcastle, Leeds Bradford and Liverpool, taken together, are above nought and clear" (you already promise that
  print); and to (d) add "and none of the ten is clear the other way".
- **(b) "every airfield weighted alike ... above nought and clear".** Clear by what range? Each event weighted by
  one over its airfield's number of events, reckoned once, and the months and years redrawn (the other study's
  after-look did that); or the eleven means made anew in each redrawing. Say which. Say also that Norwich's mean
  (under the floor for a figure of its own) is one of the eleven.
- **In the made-up worlds** (d) needs its rule for a world where fewer airfields have 300 events: your print reads
  "of 0 with events enough". I took the ten airfields with the most events in each world.
- **The other lines.** A reading rule makes a sentence of L3 ("no gustier after the first rise than at it"); L4 and
  L6 will be told too. In the other study the middling figure had no check and passed none of mine. Give every
  figure that a sentence will rest on checks (b) and (c) at least, now.

Checks (a) and (c) are defined and are the right ones. Where nothing is there, L1 held in 2 of 60 worlds and L1 with
all four checks in 1.

## D. The lines

- **L1** is now in part seen (R1) and, without the quarter in the cell, more likely to fail than to hold, for a
  reason that is not the saying's.
- **L5** is the other study's result in another dress, as the plan says, with a whole event in 100 of the daily
  round on top (R2). It is all but bound to hold and tells nothing of L1.
- **L3, "expect".** AFTER less AT is the right reading of "expect" for a rise of 2 hPa. The other study found that
  sign two hours late for the mean wind. So add, priced now, the same figure counted from the bottom: the gust
  anomaly of the six hours after the lowest reading less that of the two hours up to it (S3).
- No line is empty. L2 "hangs on L1: one forecast with it": say which row the tally takes.

## E. Words that two programs or two tellers could take differently

### R6 (REQUIRED). Six wordings

1. W1: "every tenth report (the 1st, 11th, ...)" (R3).
2. Check (b): the range (R5).
3. Check (d): "airfields with 300 very low and low events or more": with both windows, I take it; and the rule for
   the worlds (R5).
4. W2: "the usual share of its new cell" when no report of the used years lies in that cell (a speed of 33 knots on
   a summer night). Your program gives such a cell a share of nought; the words do not say.
5. "For its quarter": if it stays in any form, whether the mean is taken over all speeds (R1).
6. P_low: over the events with both windows, and "at least one gust report" among the reports with a mean speed.

What two programs did NOT take differently: the gust report, the cells, the usual share, the windows, CHANGE, GAIN,
K, the ranges. Mine and yours agree in sixty worlds.

## F. "What I have seen"

Everything it says stands in your count.out (0.2 in 100 at 5 knots, 9 at 15, 32 at 20, 64 at 25 to 26; 1.78 to 4.42
by year). The whole (3.13 in 100) and the eleven airfields (1.80 at East Midlands to 6.27 at Leeds Bradford) I made
again from my own reading, and they are the same.

### SUGGESTED

**S1. What is missing from "What I have seen".** After this report: the gust share by the quarter of the wind (R1's
table), which neither of us had looked at; my sixty worlds and your own run of them; from check-self-65, that the
share of events reaching 22 knots rose after the turn by more than the mean wind's change would give, and that the
look "for its quarter" brought the mean wind's figure to nought.

**S2. The power print** (section B): one report in 100, not two.

**S3. A line counted from the bottom.** Where nothing is there it sits at +0.003 with a spread of 0.171. Its
sentence, written now: if L3 fails and this holds, "the squalls come as the barometer turns; a rise of 2 hPa is seen
too late to give warning of them". Known only afterwards, so a description; say that in the line.

**S4. The year 2000** (section A): one sentence under "The data", so that nobody reads the curve's level.

**S5. Other figures you asked about.** The highest gust: as a print only, and not plain (the first draft of the
other plan had such a figure and it leaned by the daily round). The share of events with a gust report at equal
wind: not as I tried it (slips). The curve about the bottom is promised and is the better witness.

**S6. The chances.** L1 at 0.70 was put before R1's table existed. L6 (the middling) has the same swing of the wind
and the same table under it.

**S7. "Clear blow"** (a clearing sky, or a blow from the clear quarter) is not tested and the draft does not say so
under what it leaves out.

**S8. The usual share with both the 3-hour block and the twelfth** would have 64,064 cells and be thin above 20
knots. If you want both, take the twelfth in the cell and the block as a difference added to it; try whichever you
choose in the worlds before the lock.

## What I did not check

- Your worlds.out beyond its lines of marks; your program beyond its first 120 lines (the gust reader, the usual
  share, the windows), read once.
- The search record was read, not repeated. FitzRoy's verse stands in the saved text as quoted.
- Whether the difference between a south and a west wind's gusts is the ground's or the weather's: all-weather
  counts cannot say, and I did not try.
- Anything at the true pairing. The figure named in R1 I left unmade.
- The worlds of mine are sixty; the chance rates of section C (6 of 60; 2 of 60) are of that size and no finer.

## Commands

All from my folder s220; one process at a time, one thread, nice -n 15, the venv's python with -I -B.

- `parse220.py` (my reading of the reports with the gust of the wind group): out/parse220.out
- `worlds220.py` (the usual share, the anomaly and the plan's figures in sixty shifted worlds; W1 and W2 by the
  words; the four checks; the sizes it can see): out/worlds220.out
- `more220.py` (gusts with no barometer by quarter, year and AUTO; in shifted worlds, a rise of the mean wind alone,
  P_low by the half of the day, the figure from the bottom): out/more220.out

## Files

- This report: /home/agent1/night/check/check-self-67.md
- My folder: /home/agent1/night/check/s220/ (programs; out/; rep/ copies; work/ my reading of the reports;
  start220.sha)
- Read: /home/agent1/squall/sheet/first-expectations-squall.md, /home/agent1/squall/sheet/prior-search.txt,
  /home/agent1/squall/src/squall.py (lines 1 to 120), /home/agent1/squall/out/count.out and count-gust.out,
  /home/agent1/squall/out/worlds.out (the lines of marks)

## Closing checks

- Of the five files I fingerprinted at my start, four are unchanged at my close. squall.py was changed at 07:45:46,
  43 seconds after my start and before I read it (now 255 lines, sha256 prefix f622864ae9962d4f); what I read is the
  file as it has stood since.
- New under your folder since my start: worlds.out, worlds.json, worlds.log and their two companions (07:46). Of
  these I opened the lines of marks of worlds.out, after my own worlds were run.
- The hard rule: every world of mine asserts a shift of 358 days or more; parts 0 and I a to d read gusts with no
  barometer; nothing was reckoned at the true pairing.
- No address, harness path or identifier in this report or in rep/ (by pattern: 0 lines); the two words I avoid: 0;
  plain ASCII; no line over 118 wide; the names pass over my folder gives an empty total.
- Nothing of mine is running; the error files of my runs are empty. Nothing of mine is under your folders.

Counts: REQUIRED 6, SUGGESTED 8.

FINISH 07:56 UTC, 14 December 2026.
