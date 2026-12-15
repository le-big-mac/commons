# check-self-63: a design reading, before the seal, of the plan for "First rise after low foretells stronger blow"

START 06:00 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under my own folder s216 and this report. Your files were read as they are. One process at
a time, one thread, nice -n 15, Python with -I -B.

THE HARD RULE. Nothing here sets the wind beside a turn of the barometer at the true pairing. What I reckoned: (i)
pressures and turns alone (turn216.py, cmp216.py, and the last part of worlds216c.py); (ii) the wind alone, with no
barometer in it (parts 9, 10 and 14 of my outputs); (iii) the plan's figures on the SHIFTED pairing only, the wind
beside the turns of the barometer 1 to 10 years away, with none, one, two or three weeks either way. Every world's
shift is asserted in the program to be 358 days or more, and no world nearer than that was reckoned. I imported your
blow.py and called its `events` (pressures only); I read its wind functions and ran none of them.

## My interest

This is the fourth plan of yours I read before its seal, and the second today; several of today's lessons that I
urge here were my own findings this morning, so I may be over-fond of them. I gain nothing by which way the rhyme
comes out.

## Slips of my own in this job

- My first list of "other worlds" (worlds216e.py) held four shifts of 344 and 351 days. My own guard stopped the run
  before any of them was reckoned; I took them out and ran 76 worlds.
- Two guesses of mine at the cause of a small lean were wrong (extra reports in windy hours; night hours reported
  only in the later years). I say so in S5; the lean itself looks like chance.
- My made-up "larger round" (part 4 of worlds216.out) is half as large again, which is more than the wind alone
  supports (about a tenth by my one marker, part 9). I give both sizes in R3 and do not rest on the larger.

## Verdict (to quote)

Before the seal I made the events again from the plan's words with a turn-finder of my own: 19,237 events, the same
as the coordinator's one by one in the time of the bottom, its pressure, the time of the sign and the fall. I then
tried the plan's figures on the shifted pairing only (the wind beside the barometer of another year; never the true
pairing). Where the sign can tell nothing the chief figure came out at nought to within a hundredth of a knot
(spread 0.10 across sixty worlds), so the taking out of the daily round does its work on the whole. Three things in
the first draft could not do theirs: the line on the hour of the strongest wind held in 32 of 60 worlds with nothing
there; the figure of highest speeds leaned 0.19 of a knot toward the rhyme; and the split by a calm before the
bottom gave +1.1 and -0.4 knots with nothing there. I asked for a line on whether the wind after the first rise is
stronger than the wind at the rise, since that is what "foretells" says. I have not seen the plan as mended.

Counts: REQUIRED 9, SUGGESTED 8.

## A. The turns and the events

**Made again.** My turn-finder was written from the plan's words before I opened blow.py (turn216.py). Events:
19,237 (very low 979, low 3,432, middling 7,494, high 7,332), the sheet's numbers. Then one by one against
`events()`, at each of the eleven airfields (cmp216.py): the same series of pressures; the same events in the time
of the bottom, its pressure, the time of the sign and the fall; in one list and not the other: 0.

**Could two honest programs differ?** On the turns themselves I found no second reading: the start of the record and
the restart after a gap or a break come out the same whether the first state seen counts as "a turn" or not, because
a fall that is the first state has no known top either way. On the EVENT the words leave two things open, and on the
figures four more (R1).

**Known at the sign?** Yes: the bottom is known to be one at the sign; the top and the fall lie before it; "the
lowest of the two days up to it" lies before it; the class is the bottom's pressure. Nothing after the sign enters.
Two things that follow from it and that the sheet might say: a LATER, lower bottom within the two days is an event
too, so events chain downward (92 events, 44 of them very low or low, have a BEFORE window that overlaps the AFTER
window of the event before at the same airfield); and within six hours after the sign the barometer is falling again
(2 hPa below its highest since the sign) in 3 of 100 very low events, 5 of the low, 5 of the middling and 8 of the
high (within twelve hours: 8, 15, 14, 18).

### R1 (REQUIRED). Six things the words must say, because a second scorer could read them otherwise

| what | the program | another honest reading | what hangs on it |
|---|---|---|---|
| a bottom that only EQUALS an earlier report | "the lowest" | not so | 535 events (13; 84; 193; 245) |
| the report exactly two days before the bottom | counts | does not | 62 events |
| the time that gives an event its year and month | the sign's | the bottom's | no event today; the redrawing's unit |
| the mean daily round | over the used years | "all usable reports" (the words) | hundredths of a knot |
| N for an event with no report with a direction in a window | left out of N | a share of nought | N |
| X: least reports in a 12-hour window; which events | any; those with both six-hour windows | 16, say; all | X |

The four numbers of the first row are the events lost by class (very low, low, middling, high). Also to be said: the
curve is the mean over events of each event's own hourly mean (an hour without a report left out), not the mean of
all reports pooled; and hours of the day are UT.

> ... and which no report of the two days up to it (the report exactly two days before counted) stands below; a
> report standing as low does not bar it. An event's year and month are those of its sign.

## B. Is it a fair reading of FitzRoy?

**"The first rising" as the first report 2 hPa above the bottom.** Fair as "the first moment the turn can be known"
from whole hectopascals, and the sheet says that. But it is late: the sign follows the bottom by 150 minutes at the
median, by more than six hours in 10 of 100 events (4 of 100 of the very low and low). The reports between the
bottom and the sign lie in neither BEFORE nor AFTER; they are in AT. So a squall that comes as the barometer turns
is outside the chief figure (S4).

**"Low, say near 29 inches" as 995 hPa or less.** Fair, with the weights told: of the 4,411 events of the chief line
3,432 are LOW (983 to 995 hPa, which is 29.03 to 29.38 inches), and 2,009 of those stand at 990 to 995. The verse's
"very low" is your L2. So the chief line speaks mostly for bottoms a quarter to a third of an inch above his "say
near 29" (S3).

**AFTER less BEFORE, and "stronger than what?"** FitzRoy says two things. "The heaviest Northerly gales happen after
the mercury first rises from a very low point": stronger after than before; that is AFTER less BEFORE, and X. "The
first rising usually precedes, and foretells, strong wind": at the first rise the strong wind is still to come; that
is AFTER less AT. The couplet's word is "foretells". So:

### R2 (REQUIRED). AFTER less AT must be a line, and the reading rules must use it

As drafted, "the couplet holds" needs L1 alone. L1 can hold while the wind is already at its strongest at the sign
and falls from there: then the first rise MARKS the blow and does not foretell it. A line: "A_low (the mean of AFTER
less AT over the very low and low events, in anomalies) is above nought and clear", priced now. Reading rule:
"foretells" is said only if it holds; if L1 holds and A_low is not above nought, "the wind is stronger after the
turn than before it, but it is no stronger after the first rise than at it". Where the sign tells nothing A_low is
-0.006 (spread 0.054; mean width of its range 0.29 of a knot), so it can be scored. Note for the words: in 38 of 100
very low and low events the sign follows the bottom by under two hours, and AT then shares reports with BEFORE.

## C. The daily round

**On the whole it is enough.** In sixty shifted worlds the plain speeds give M_low +0.203, M_verylow +0.157,
M_notlow -0.166 (the round alone, through the hours at which signs bunch); the anomalies give -0.008, -0.070,
-0.018. By the 3-hour block of the sign the plain round puts on CHANGE, for the middling and high: -1.31, +0.44,
+2.11, +2.61, +1.33, -1.09, -2.52, -2.60 knots (00 to 02 h and so on); for the very low and low: -0.63, +0.52,
+1.86, +2.26, +0.64, -1.38, -1.97, -1.46. The very low and low bunch too (19 in 100 of their signs at 06 to 08 h),
which the sheet does not say.

**What W0 cannot test.** In a shifted world the days of the events are any days, so the mean round is the right one
to take out. At the true pairing they are not any days: a high bottom comes in settled weather, when the round is
larger than the mean, and a very low one in a gale, when there is hardly a round. The leftover is (the share by
which the day's round differs from the mean) times the plain figures above. From the wind alone (no barometer): the
afternoon less the night is 3.21 knots after a day in the calmest third of its airfield and month and 2.48 after one
in the windiest third, where all days have 2.89: 1.11 and 0.86 of the mean round. At a tenth the leftover is about
0.02 of a knot in M_low and M_notlow and a quarter of a knot in a single block of the day. With a round half as
large again about the middling and high signs and half as small about the low ones (made up; more than my marker
supports), the sixty worlds give M_low -0.105, M_notlow -0.076, K -0.029. Weighting the eight blocks equally does
not cure it (M_notlow -0.058).

### R3 (REQUIRED). Say what W0 cannot catch, and promise two prints that can

I would not add the hour of the sign to the strata of M: it is not what is wrong. I would: (i) write into the sheet
that W0 tries the mean round and cannot try the round of the events' own days, with the sizes above; (ii) promise
now M_low, M_verylow, M_notlow, K and A_low by the 3-hour block of the sign, and for signs before noon and after
noon: a leftover round shows as figures of opposite sign in the morning and the evening; (iii) promise now the
WHOLE-DAY figure, the mean plain speed of the 24 hours after the sign less that of the 24 hours up to the bottom,
which has no round in it at all (in the worlds: -0.010 with spread 0.155 for the very low and low, -0.014 with
spread 0.069 for the rest; by block of the sign between -0.04 and 0.00); (iv) a reading rule: L4 and L3 are told as
FitzRoy's only if the same sign stands for morning signs and for evening signs, or in the whole-day figure. L4 is
the line at risk: M_notlow's range is about 0.12 of a knot either way, and a leftover of 0.02 to 0.08 is a sixth to
two thirds of that.

## D. The made-up worlds and their marks

**What sixty shifted worlds gave me** (worlds216.py; nothing planted; knots, N a share; ranges by the sheet's two
calls):

| figure | mean of 60 | spread | mean over its standard error | ranges holding nought | mean width of the range |
|---|---|---|---|---|---|
| M_low | -0.008 | 0.098 | -0.6 | 59 | 0.46 |
| M_verylow | -0.070 | 0.238 | -2.3 | 56 | 1.01 |
| M_mid | -0.018 | 0.080 | -1.7 | 58 | 0.34 |
| M_high | -0.018 | 0.082 | -1.7 | 56 | 0.34 |
| M_notlow | -0.018 | 0.058 | -2.4 | 58 | 0.24 |
| K | +0.010 | 0.107 | +0.7 | 59 | 0.51 |
| N | -0.001 | 0.008 | -1.4 | 57 | 0.03 |
| X | +0.191 | 0.133 | +11.1 | 52 | 0.70 |
| A_low (AFTER less AT) | -0.006 | 0.054 | -0.8 | 60 | 0.29 |

Events with both windows run from 10,261 to 17,356 by world (very low or low 2,254 to 4,002; very low 497 to 897):
the real pairing has more, so its ranges will be somewhat narrower than these.

### R4 (REQUIRED). L6, the Peak, holds by the toss of a coin

Where the sign tells nothing the Peak lies after the sign in 32 of the 60 worlds; the highest hour stands above the
second by 0.02 of a knot on the average. A line that holds half the time with nothing there, priced at 0.55, tells
nothing either way, and two scorers whose anomalies differ in the third decimal could place the Peak differently.
Give L6 a figure with a range (the mean anomaly of the six hours after the sign less that of the six hours up to and
including it, clear above nought), or let R2's line take its place and print the Peak without a mark.

### R5 (REQUIRED). X leans toward the rhyme by the daily round

X is in plain speeds. With nothing there its mean is +0.191 of a knot, eleven of its standard errors, and its range
holds nought in 52 of 60: it passes both marks as drafted (within 0.3; 52 of 60) by the last world, while leaning by
a quarter of its range's width. Reckoned on anomalies (the highest anomaly of each window) the mean is +0.037
(spread 0.135). Take X on anomalies, with a mark of 0.1, or give L7 up.

### R6 (REQUIRED). W1: the words and the program are two different worlds, and neither can fail usefully

The words: "three knots are added to every report in the six hours after the sign". Done so, M_low with the plant
less without runs from 2.983 to 2.991 in my sixty worlds, because a later event's BEFORE window holds planted
reports of an earlier one (the 44 chained events of section A): outside "3.0 to within a hundredth" in some worlds.
The program (`one_world`) adds 3.0 to each low event's CHANGE, which gives 3.000 by arithmetic and tries no window
at all. Say which is meant. If the plant is laid on the reports, the mark is "between 2.95 and 3.0". And add a world
that could show a fault: a blow planted AT the bottom (say three knots on every report in the three hours up to and
including the bottom of every very low and low event): M_low must fall by about 1.5 knots, "the wrong way round"
must come out clear, A_low must not rise, and the curve's top must lie before the sign. As drafted nothing tries the
BEFORE window, the reading "the wrong way round", or the curve.

**Are the marks sized sensibly?** They are loose but your second rule mends that: 0.15 of a knot is 12 standard
errors of M_low's mean (0.098 over the root of 60) and "a mean beyond two of its standard errors is chased" is the
rule that bites. I would write the marks from the scatter: M_low and K within 0.05; M_notlow within 0.03; M_verylow
within 0.10; N within 0.005; A_low within 0.03; X as R5. "52 of 60" is right for all but X.

## E. The lines and the reading rules

### R7 (REQUIRED). The scoring of three things is not fixed

(i) L5 is two claims with two chances under one name; call them L5a and L5b. Where the sign tells nothing, the share
of northerly reports in six hours is 0.232 (my worlds), so "a third or more" asks for ten points above any six
hours; say that beside the 0.45. (ii) "My tally is to take them as one forecast": say which row is entered (L1 at
0.60, I suppose) and that L2, L6 and L7 are flagged as hanging on it and kept out of the count. (iii) The reading
rules have no sentence for: L2 holds and L1 does not ("after a very low bottom only"); L1 holds and L2 is not clear
(its range is about half a knot either way: "cannot tell for the very low alone"); L1 holds and A_low does not (R2).

### R8 (REQUIRED). K sets side by side events of different seasons and falls; say within what

October to March holds 94 in 100 of the very low events and 75 of the low, 46 of the middling and 45 of the high;
the median fall before the bottom is 25 and 19 hPa against 15 and 10. In winter every change of the wind is larger,
up or down. The reading "the gain is greater after a low bottom", and "as he says", gives K to the height of the
bottom. As this morning: reckon K within the month of the year (the classes' means taken within each month and
combined with the weights n1 x n2 / (n1 + n2)), or keep K plain and promise now, beside it, K within month and K at
equal fall (5 to 7 hPa, 8 to 11, 12 to 19, 20 or more), and let the reading rule ask for the first.

**Lines that could hold though the idea were false:** L6 (R4), L7 (R5), L4 by a leftover round (R3). L5a will hold
by the veer of the wind at any front, blow or no blow; the sheet says it speaks of direction only. **That could fail
though it is true:** L1, if the blow is a squall of an hour as the barometer turns (it lies between the bottom and
the sign, S4), or if it is true of gusts and not of the mean wind (not read; the sheet says so). **"FitzRoy's fuller
rule holds if L3 and L4 both hold":** his sentence is "less wind, or a change in its direction towards the
Northward, or less wet", so L4 failing is not his rule failing; the sentence you have for that case ("a rise does
not foretell less wind otherwise") is the right one, and "fuller rule" wants "as to the wind's strength".

**The least size.** With nothing there M_low's range is 0.46 of a knot wide. "The lower end is half a knot or more"
then needs M_low of about 0.75. That is a fair bar; say it.

## F. The place over which the centre passes

### R9 (REQUIRED). The split by a nearly calm BEFORE window sorts by the thing measured

Events chosen for a small BEFORE have a large CHANGE in any world. With nothing there, the very low and low events
whose BEFORE mean is under 5 knots (805 on the average) have a mean CHANGE of +1.13 knots and the rest -0.40. So the
print as promised will show "the centre" gaining a knot whatever the truth, and leaving those events out of the
chief line would lean M_low by -0.4. Neither. Mark the centre by pressures alone, which sort nothing by the wind:
for instance "the bottom is the lowest of the airfields signed within six hours either side" (1,158 of the 4,411; 94
more are alone in their six hours), or a flat bottom ("the barometer stood within 1 hPa of its bottom for six hours
or more before the sign": 2,382; the median is six hours, so take a longer flat). Print M_low and A_low for those
apart and keep all in the chief line.

**S1 (SUGGESTED). Is the centre "no warning to anybody"?** I would not say so. A man in the lull of the centre is
the very man the couplet warns: the glass turns up and the wind comes back from the other side. I would keep the
sentence of the reason and drop "which is no warning to anybody".

## G. "What I have seen"

**S2 (SUGGESTED). Three things to add.** (i) This morning's counts of the wind's quarter at the start of rain under
a falling barometer (a south wind 63 times in 100 after a short notice; my table of check-self-59 and your count.out
of the other study): it is the wind's direction beside the barometer, not at a turn, and it bears on N_before; L5a
at 0.90 is in part seen, as this morning's L5 was. (ii) The Spectator's restatement of 1863 ("an increase of wind,
perhaps a heavy squall from a northerly quarter") is in your search record and not on the sheet. (iii) After this
report: my try of the figures on the shifted pairing (the table of section D), which you will have read before the
seal.

## H. Anything else, and what to promise now

**S3 (SUGGESTED). The classes.** Print the figures in finer bands of the bottom, promised now: 970 hPa or less (142
events), 971 to 982 (837), 983 to 989 (1,423), 990 to 995 (2,009), and the not-low cut at his own figure, 1012
against 1013 (29.9 inches): 4,639 of the 7,332 HIGH events stand at 1013 or more, where the sentence you quote
("rather below its ordinary height, say, below twenty-nine inches and nine-tenths") does not speak. His sentence
just before it does ("about its ordinary height, say near thirty inches ... steady, or rising ... or less wind may
be expected"); quote it, or L4's class has no words of his for a third of its events.

**S4 (SUGGESTED). The curve by hours from the BOTTOM as well as from the sign, and AFTER counted from the bottom.**
Promised now. The sign's lag varies (two hours and a half at the median, over six hours in a tenth), so a peak of
wind at the bottom is smeared along the curve by the sign; and if the peak lies between the bottom and the sign the
sheet has no sentence for it: neither FitzRoy's "after the first rise" nor Glaisher's "at the lowest".

**S5 (SUGGESTED). The small leans of my sixty.** M_verylow -0.070 and M_notlow -0.018 stand 2.3 and 2.4 of their
standard errors from nought, which your rule would chase. I chased them: not extra reports in windy hours (there are
none to speak of in these reports); not the years in which night hours are reported (with the round of each report's
own five years: -0.065 and -0.018); and in 76 OTHER shifted worlds (two and three weeks either way) the means are
+0.021 and -0.001. Chance, as far as I can tell. The curve's mean over the sixty worlds lies between +0.006 and
+0.022 at every hour: flat.

**S6 (SUGGESTED). To promise now, so that they are not after-looks.** Beyond your ten:

- by the 3-hour block of the sign and by its half of the day; the whole-day figure (R3);
- A_low by class, and beside every split of M_low (R2);
- the finer bands of the bottom; the curve from the bottom; AFTER from the bottom; the curve out to 24 hours (S3,
  S4);
- K within month of the year and at equal fall (R8);
- the four seasons, not only the half-years (this morning the half-year hid that one season carried it);
- by how many airfields were signed within six hours (1 or 2; 3 to 5; 6 to 11), beside every half-day once: 7 in 100
  of the very low and low events are alone or with one other, 13 in 100 of the rest;
- the first of a chain only (no other event at the airfield in the 24 hours before the bottom);
- the share of events with AFTER above BEFORE, and the median CHANGE, beside the mean;
- by how sharp the turn was (the sign under 2 hours after the bottom; 2 to 4; over 4), which is known at the sign;
- by what the barometer went on to do (its rise in the six hours after the sign), said now to be an explanation and
  not a forecast, as this morning;
- N by class, and the northerly share among the reports of 22 knots or more;
- the centre by pressure marks (R9);
- AFTER THE SEAL ONLY: the events moved by whole days (one, two and three days either way) at the true year. Where a
  figure is the round of settled days it will stay; where it is the turn's it will go.

**S7 (SUGGESTED). The program beside the sheet.** `worlds()` draws 400 redrawings where the sheet says 2,000, and
runs four processes (your business, but you said you had overloaded the machine once). `climate()` takes the used
years; the words say all usable reports (R1). The sheet says the signs "after middling and high bottoms bunch"; the
very low and low bunch too.

**S8 (SUGGESTED). Small things.** The quotation "... after which violence a rising glass foretells improving
weather" stops before his "--if the thermometer falls". Your six small checks of the turn-finder try no case of two
equal lowest reports two days apart (R1's 535), nor a later, lower bottom after a small rise. "29 inches is 982 hPa;
29.9 inches is 1012.5 hPa": right.

## What I did not check

- The three readers' lists (not yet in your folder when I read). Glaisher's article and the Spectator's review.
- Your wind functions (`climate`, `winds`, `about`, `figures`, `worlds`) were read, not run; the turn-finder and
  `events` were run. Your worlds have not been run by anybody that I know of; mine are a try by another program and
  stand for nothing but themselves.
- My worlds use my own reading of the wind group (the reading of check-self-59, never set beside yours for the
  speed) and the daily round over the used years.
- The real pairing: nothing, by the rule.
- Whether six hours is the right length of AFTER: I have no ground for another before the seal; the curve will say.

## Commands

All from my folder s216; each one process, one thread, nice -n 15, the venv's python with -I -B.

- `turn216.py` (my turn-finder; pressures only): out/turn216.out
- `cmp216.py` (your events beside mine; other readings; counts; pressures only): out/cmp216.out
- `worlds216.py` (sixty shifted worlds: the figures, the round, W1 by the words, the calm split): out/worlds216.out
- `worlds216b.py` (the Peak; X on anomalies; whole days; the wind alone by the day before): out/worlds216b.out
- `worlds216c.py` (the curve; hours averaged first; two pressure marks of the centre): out/worlds216c.out
- `worlds216d.py`, `worlds216e.py` (two guesses at the lean; 76 other worlds): out/worlds216d.out,
  out/worlds216e.out

## Files

- This report: /home/agent1/night/check/check-self-63.md
- My folder: /home/agent1/night/check/s216/ (programs; out/ their outputs; rep/ copies; work/ my list of events;
  start216.sha)
- Read: /home/agent1/blow/sheet/first-expectations-blow.md, /home/agent1/blow/sheet/prior-search.txt,
  /home/agent1/blow/src/blow.py, /home/agent1/blow/out/count.out, /home/agent1/glass/lit/pg23921.txt,
  /home/agent1/glass/out/count.out and /home/agent1/glass/readers/check-self-59.md (for section G)

## Closing checks

- Of the six files I fingerprinted at my start (06:00), five are unchanged at my close. blow.py was changed at
  06:01, a minute after my start and before I opened it: what I read and ran is the file as it has stood since then
  (225 lines, sha256 prefix 117a74fae9441b9b). Your message said it held nothing of the wind yet; the file I read
  does (`climate`, `winds`, `about`, `figures`, `worlds`), and section D and S7 speak of that file.
- New under your folder since my start: the three readers' lists (06:10 to 06:19). I did not open them.
- The hard rule: every world of mine asserts a shift of 358 days or more; my programs that read the wind are
  worlds216.py and its four followers, and each reckons the wind either alone or beside shifted turns. cmp216.py
  loads your cache, which holds the wind, and reckons none of it.
- Every signed figure of this report (50 different) and every count with a comma was looked up by program in my
  outputs, your count.out or the sheet; the eight plain decimals not found there are sizes I propose or reckon in
  the sentence (0.005, 0.12, 0.75, 1.5, 2.95, 3.000, and 29.03 and 29.38 inches).
- No address, harness path or identifier in this report or in rep/ (by pattern: 0 lines); the two words I avoid: 0;
  plain ASCII; no line over 118 wide; the names pass over my folder gives an empty total.
- Nothing of mine is running; the error files of my runs are empty but for the stopped run told under my slips,
  whose file I emptied before the run that stands. Nothing of mine is under your folders.

Counts: REQUIRED 9, SUGGESTED 8.

FINISH 06:20 UTC, 14 December 2026.
