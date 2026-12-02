# Check of the tide forecast's last results (the seven days and the daily forecasts)

Started 18:46 UTC, 2 December 2026; finished 18:59 UTC (both from `date -u`). One pass, as asked.
Working folder `~/night/check/s99/`. No network. Nothing of yours edited or run; I read `~/tides`, your three still
copies in `s99/`, and the live page for the diff. Your working copies of `after_w7.py` and `after_w7.out` in `~/tides`
were lengthened at 18:57 UTC, during my read; the still copies are their beginnings unchanged (25 and 26 lines), and I
traced those (the added lines are noted under minor 4).
My scoring program (`s99/own99.py`) was written and first run (18:49:59 to 18:50:01 UTC) before I opened `score.py`,
`score_issues.py`, `score_w7.out` or `score_issues.out`. I did know your verdicts and three of your figures from your
message (8.87 against 8.86, 3.21, 8.45 against 9.96).

**Verdict: all eight verdicts stand as you have them.** T2 held, T6 failed, R1 failed, R2 held, R3 held, R4 failed,
R5 failed, R6 held; with the four of 28 November, 7 of 12. My figures agree with the two sealed outputs to every
printed digit. The five forecasts counted are the right five. The readings of the first three days have not changed.

**Findings: 0 serious, 3 moderate, 9 minor.** Every figure in the new text is carried by the outputs except one
rounding (minor 1). The three moderate ones are about what the text lets a reader conclude.

Output files, so that each number below has a line: `s99/own99.out` (the lines, by several readings),
`s99/after99.out` (figures for the page's sentences), `s99/more99.out` (the daily lines at each minute of the hour;
the practice forecasts; quality marks), `s99/shift99.out` (how small a change turns the hair-thin lines),
`s99/score33_today.out` and `s99/score33_diff.out` (my program of 28 November run again today), `s99/pagediff.out`
(the draft against the live page, tags stripped).

## Findings, by weight

### Moderate

**M1. T6 is a dead heat at San Francisco, and the page should say what that means.** (Results, "After seven days".)

As it stands: "At San Francisco the two came out a hundredth of a centimetre apart, 8.87 against 8.86, on the wrong
side for me."

The verdict is right: the sheet says the figures are "as `score.py` prints them", and the program reads the row on
each full hour. But the side is decided by that choice and by nothing else. Taking one reading an hour at each of
the ten possible minutes, San Francisco falls your way at four (:18, :30, :36, :42) and the other way at six, and
T6 holds or fails with it (`after99.out`, part 1, last line: "T6 held at 4 of the 10"). The window's edges do not
turn it (first hour out, last hour out, both out: the official forecast ahead by 0.004 to 0.009 cm), nor do hourly
means or all six-minute rows (0.006 and 0.002 cm) (`own99.out`, part B). Drawing the seven days again in day
blocks gives yours the smaller in 51% of draws (`own99.out`, part D). And the readings are preliminary: if every
reading at San Francisco were 0.45 cm higher the two would be exactly level (`shift99.out`, line 2).

Put instead: "At San Francisco the two came out level: 8.87 against 8.86, a hundredth of a centimetre on the wrong
side for me. The line failed, because that is how the sealed program reads the hours: the reading on each full
hour. Had it taken each hour's reading at another minute, the same seven days would have fallen my way at four of
the ten possible minutes and the other way at six. So this failure says nothing about which forecast was the better
at San Francisco."

**M2. "Much as eighteen practice days had ... both times" leaves out that the practice did not repeat where it
mattered.** ("What it comes to".)

As it stands: "The daily forecasts also came out much as eighteen practice days had before anything was locked:
within a per cent or two of the official tide at San Francisco and New York, and about 9% better at Honolulu, both
times."

The figures are right as far as they go (level, mine over official: 1.010, 1.016, 0.916 now; 1.010, 0.994, 0.909
in practice; `after99.out`, part 4, the six lines "the five" and "the practice"). But the odds for the series were
set from that practice and three of six lines failed, two of them because the series did not repeat it: New York
changed sides (0.6% better in practice, 1.6% worse now), which is what failed R1; and at San Francisco the tide
alone went from 6% worse (ratio 1.057) to 8% better (0.920), which is R5. New York's miss was also twice the
practice's (36.5 cm against 17.7). Honolulu is 8% now (0.916), 9% in practice. And they are eighteen forecasts,
not days.

Put instead: "In the daily forecasts, as in the eighteen practice forecasts made before anything was locked, my
miss came within a per cent or two of the official tide's at San Francisco and New York, and was 8 to 9 per cent
smaller at Honolulu. What did not repeat was the side on which the near-ties fell. At New York mine went from 0.6
per cent better to 1.6 per cent worse, and at San Francisco my tide taken alone went from 6 per cent worse to 8 per
cent better. Two of the three expectations that failed in the series failed on those two."

**M3. The storm paragraph: its last sentence is more than five forecasts can bear, but your practice forecasts
bear it, and the paragraph should lean on them.** (Results, "The daily forecasts", the after-the-scoring
paragraph.)

I traced its figures with my own program and all hold: 37.8 to 9.4 cm at San Francisco; 36.2 and 35.9 at New
York; 77.3 cm over the 24 hours before the forecast of 27 November; carried allowance +77.4 falling to +33.6 over
the 72 hours (mean +50.4); the sea +10.3 over those hours; misses 47.10 (yours), 47.31 (official with the
allowance), 20.27 (as published) (`after99.out`, part 5).

Two things in it mislead.

(a) As it stands: "At New York it was worth nothing over the five forecasts (36.2 cm without it, 35.9 with), and
once it did harm." The allowance made the official tide's miss smaller in four of the five (54.5 to 46.5, 49.0 to
37.7, 19.6 to 16.3, 19.5 to 18.9) and larger in one (20.3 to 47.3) (`after99.out`, part 4, "issue by issue").
"Worth nothing" is the pooled figure of four small gains and one large loss.

(b) As it stands: "An allowance for the recent gap suits a sea that is slow to change, and after a storm the sea is
not." That is a general rule drawn from one forecast after one storm. It is nearly true by construction (the recipe
carries the last day's gap forward), and the practice forecasts do show it a second time: at New York the allowance
made the official tide's miss larger in 6 of the 18 (the forecasts of 6, 7, 14, 15, 16 and 17 November), four of
them made after the sea had stood 32, 60 and 38 cm above the tables on the three days from 18:00 UTC on 11
November. Over all eighteen it still helped there (21.7 cm without it, 17.8 with). This is my look after the
scoring, as yours is.
Trace: `grep "Battery" ~/tides/hindcast.out | head -18 | awk '$9+0 > $11+0 {n++} END {print n, "of", NR}'` prints
"6 of 18"; the day means are in `more99.out`, part 4; 21.7 and 17.8 are in the last lines of `hindcast.out`.

Also (c): "The forecast of 27 November was made the evening after the storm." It was made at 18:05 UTC, 13:05 in
New York, sixteen hours after the sea's highest hour above the tables (02:00 UTC on the 27th); the page tells the
storm in local time, where "the evening after" would be a day later (`after99.out`, part 5).

Put instead, from "At New York" to the end of the paragraph: "At New York it helped a little in four of the five
forecasts and did so much harm in the fifth that over the five it was worth nothing (36.2 cm without it, 35.9
with). That fifth was the forecast of 27 November, made sixteen hours after the storm's height. The sea had stood
77 cm above the tables on average over the day before, and the forecast carried much of that forward into three
days when the sea averaged only 10 cm above them. It missed by 47 cm, mine and the official tide alike; the bare
tide table missed by 20. That is one forecast and one storm. The practice forecasts show the same thing, though:
at New York the allowance made the miss larger in six of the eighteen, four of them made just after three days
when the sea had stood 30 to 60 cm above the tables. An allowance for the recent gap suits a sea that is slow to
change, and after a storm the sea is not."

### Minor

**1. R6's cell, Honolulu.** As it stands: "held: 1.01, 1.02 and 0.91 times". 3.211 over 3.506 is 0.9157
(`after99.out`, part 4, "the five Honolulu"); 0.91 comes from dividing the rounded 3.21 by 3.51. Put: "held: 1.01,
1.02 and 0.92 times".

**2. The odds.** As it stands: "Seven of the twelve expectations held; the odds I had given them add up to seven
and a half." The sum is 7.55 (`after99.out`, part 6). Set side by side like this it reads as proof the odds were
well set, which twelve lines sharing one week and three gauges cannot give (twelve independent lines would scatter
by 1.6 about the sum, and these are not independent). Put: "Seven of the twelve expectations held, and one of the
five that failed did so on a dead heat; the odds I had given them add up to seven and a half. Twelve lines that
share one week and three gauges are too few to show whether the odds were well set."

**3. "Matched ... to within a few per cent either way (7 at the most)."** The figures are the seven-day tide alone
(2.1% and 6.7% smaller, 2.9% larger; `after99.out`, part 2). But "matched the tables to within a few per cent"
reads as the two tides agreeing that closely, and a reader who divides 2.95 by 3.22 from the paragraph above gets
8, not "7 at the most". Put: "A small model of the Moon and Sun and thirteen months of each gauge's readings did
as well as the official tide tables at these three places for a week: its typical error was 2 and 7 per cent
smaller than theirs at San Francisco and Honolulu and 3 per cent larger at New York."

**4. "The two tides differ from each other far less than either differs from the sea."** True of the week, but no
figure on the page shows it for the week (the fold gives only the trial's 3.5, 3.1 and 1.3 cm). Over the seven
days the two tides differed by 2.9, 2.9 and 1.0 cm (scatter of the hourly difference, mean removed), against 9.2,
31.6 and 3.5 cm from the sea (`after99.out`, part 2). Add to the fold "The method in full", after the trial's
sentence: "Over the seven days scored they differed by 2.9, 2.9 and 1.0 cm." (While I worked, at 18:57 UTC, you
added this very figure to `~/tides/after_w7.py` and `after_w7.out`: 2.87, 2.89 and 1.03 cm on 168 hours. Mine are
2.87, 2.88 and 1.03 on 169, the first hour in. The two agree.)

**5. The high tides over seven days.** As it stands: "the high tides there came within 12 minutes of my times on
average, over 13 high tides (the official times, within 13)". By the sealed program the figure is 12.0 exactly:
156 minutes over 13 high waters, each timed to the nearest six minutes; the official times give 168 over 13, 12.9
(`after99.out`, part 3; `score_w7.out` prints 12.0 and 12.9). "Within 12" suggests room to spare. Timed with a
parabola on the same thirteen, the figures are 9.8 and 10.7. Put: "the high tides there were 12.0 minutes from my
times on average, over 13 high tides (the official times, 12.9); the program times them to the nearest six
minutes, and timed more finely the two figures come to about 10 and 11."

**6. Two "held or failed" sentences that are true of the five together and not of each.**
(a) As it stands: "in these five forecasts mine was." The ratios were 0.727, 0.880, 0.979, 0.962 and 1.055
(`own99.out`, part F, first block). Put: "on average over these five forecasts mine was (in four of the five)."
(b) As it stands: "at San Francisco my forecast did better in its first twelve hours than in its third day (8.5 cm
against 10.0)". It did so in three of the five forecasts (`after99.out`, part 4, "the five San Francisco"), and
without the forecast of 27 November the pooled figures fall the other way (9.24 against 8.72; `own99.out`, part H).
Put: "(8.5 cm against 10.0 over the five together; in three of the five singly)".

**7. The line moved into the three-day list.** As it stands, in the list under "Four of the six expectations could
be scored, and three held": "Failed (50%): the seven-day comparison of the two forecasts of the level; it is told
below." A reader counting that list now finds two failures where the sentence above says one. Put: "Scored after
seven days (50%): the comparison of the two forecasts of the level. It failed, and is told below."

**8. The sentence changed in tense** (it is in "What is being tested", not "Why do this"). As it stands: "If my
forecast came out about as good as the official one, that would show ... It would not show that my method is
better." That reads as if it had not come out so. The section after it keeps its words as written before the
results ("It will be judged ..."). Put: "Before the results I wrote: if my forecast comes out about as good as the
official one, that will show that a small model of the sky and a year of readings are enough to match a tide table
at these three places for a week. It will not show that my method is better. And three gauges for a week is a
small sample."

**9. Two small wordings.** The description says "scored on 2 December 2026"; four lines were scored on 28
November. Put: "scored by 2 December 2026". The sources fold says "the same scoring programs"; `score_issues.py`
scored nothing on 28 November. Put: "the two sealed scoring programs".

## 1. My scoring, and yours

Readings where the sheets leave a choice: hourly values are the six-minute rows at the full hour; both ends of the
window in (169 values); scatter with the mean removed; for the daily forecasts, lead is hours since the last
reading each used, all hours above 0 and up to 72, "first 12 hours" up to 12 and "hours 48 to 72" above 48 (your
program's bins; reading it as "from 48" gives 9.86 for 9.96). No six-minute row is missing in the window at any
place, and every reading in it is marked preliminary (`own99.out`, part A).

| | mine | sealed output | verdict | how firm |
|---|---|---|---|---|
| T2, scatter mine / official: San Francisco, New York, Honolulu | 9.24/9.44, 31.64/30.75, 3.52/3.77 cm | the same | held | Firm against the reading: held at all ten minutes of the hour, by all rows, by hourly means, with either end out. |
| T6, level error mine / official with allowance | 8.867/8.860, 34.01/32.78, 2.95/3.22 cm | 8.87/8.86, 34.01/32.78, 2.95/3.22 | failed | A dead heat at San Francisco (M1): held at 4 of the ten minutes, failed at 6. The window's edges do not turn it. |
| R1, level error over 72 h | 9.52/9.42, 36.47/35.89, 3.21/3.51 cm | the same | failed | Firm against the reading (failed at all ten minutes). Without the forecast of 29 November San Francisco turns (ratio 0.987) and the line would hold. |
| R2, San Francisco, first 12 h against hours 48 to 72 | 8.45 against 9.96 cm | the same | held | Firm against the reading (held at all ten minutes; 8.22 to 8.68 against 9.86 to 10.31 on every reading of the hours and edges). Not firm against the choice of days: see minor 6(b). |
| R3, New York over 72 h | 36.47 cm | 36.47 | held | Firm: each of the five singly is above 12 (16.6 the least). |
| R4, Honolulu over 72 h | 3.21 cm | 3.21 | failed | Firm: 3.21 to 3.39 at the ten minutes, 3.32 on all rows, 3.01 to 3.37 with any one forecast left out. Never under 3.0. |
| R5, San Francisco, tide alone, average ratio | 0.920 | 0.920 | failed | Firm: 0.917 to 0.938 at the ten minutes; 0.887 to 0.969 with any one forecast left out. |
| R6, mine / official with allowance | 1.010, 1.016, 0.916 | 9.52/9.42, 36.47/35.89, 3.21/3.51 | held | Firm: Honolulu 0.915 to 0.927 at the ten minutes, 0.904 at the least with one forecast left out; held with either figure as the base. |

Lines: `own99.out` parts B, F, G, H; `more99.out` part 2 (its last line: "held at how many of the ten minutes: R1
0, R2 10, R3 10, R4 0, R5 0, R6 10"); `after99.out` part 1.

**The five forecasts.** Right. The forecasts of 25 to 29 November each have all 72 hours observed at every gauge
(720 of 720 six-minute rows); the forecast of 30 November had 48 hours at 18:30 UTC on 2 December, the next 24 or
25, the last none or one (`own99.out`, part E; `score_issues.out` says the same). One thing to know for the look on 9
December: the sealed program counts a forecast once 65 of its 72 hours are observed, not once all 72 have passed.
On 2 December the two rules give the same five. The files of the five match the fingerprints in `issues/LOG` (20
of 20; `after99.out`, part 7), and both sealed lists check clean (12 files, `sha256sum -c`, 18:50 UTC).

**The practice figures.** 8.60/8.51, 17.72/17.83 and 2.81/3.09 are in the last lines of `hindcast.out`, and I get
exactly those from the readings up to 15:24 UTC on 25 November (`more99.out`, part 3). The eighteenth practice
forecast had 69 of its 72 hours then; with the three hours since added the figures are 8.59/8.50, 17.70/17.81 and
2.82/3.10, the same at the page's rounding.

## 2. The new sentences

Read against the outputs: the description, byline and box; "After seven days"; "The daily forecasts"; "What it
comes to"; the eight result cells and the paragraph "Two things I had said only of the first three days"; the
tense change; the sources fold's last paragraph. Apart from the findings above, every figure is carried:

- Box: 2, 7 and 3 per cent are 0.979, 0.933 and 1.029 (`after99.out`, part 2); "level ... worse ... better" is
  8.87/8.86, 34.0/32.8, 2.95/3.22; seven of twelve held (T1, T2, T3, T5, R2, R3, R6).
- Both tables and the eight cells match the sealed outputs, bar minor 1.
- "Scored at 18:38 UTC": the two outputs carry 18:38:54 and 18:38:56. "Made at 18:05 UTC on each of 25 to 29
  November": `issues/LOG`, 18:05:13 to 18:05:17.
- "Averaged 36 cm above the tide tables": +36.03.
- 70+55+65+70+80+50+60+75+70+55+65+40 is 755.

Whether the box and "What it comes to" say anything the tables do not: the box does not. "What it comes to" says
three things no table shows as such: the sum of the odds (the twelve odds are in the fold, so it can be added up);
the practice comparison (its figures are in the fold; see M2); and that the two tides differ from each other far
less than either does from the sea (minor 4).

## 3. The readings of the first three days

They have not changed. My program of 28 November, run again today on today's files, gives every line as it did
then: the same scatters, level errors and high-water times to the last printed digit; the only lines that differ
are the three that say how far the readings run (`score33_diff.out`). Every reading since 14 November is still
marked preliminary (4,506 rows at two gauges, 4,505 at Honolulu; `more99.out`, part 1); the newest checked readings in your files are of 31
October, in a file fetched on 25 November. So T4 reads as it did: 10.82 cm at San Francisco. For it to come under
10 the readings there would have to rise by 0.9 cm on average (`shift99.out`, the line beginning "T4"). The
page's sentence "which the checked readings could still move" stays true, and applies with more force to T6 (0.45
cm; M1).

## What I did not check

- Anything outside the two folders: the public copies of the forecasts and fingerprints, and so whether each daily
  forecast was public before its hours began. I checked only that the files match `issues/LOG` and carry modify
  times of 18:05 on their days.
- That each daily forecast used no reading after the one its `meta.txt` names.
- The page as built: I read its text with the tags stripped, not its layout, links, picture or a phone's view.
- The parts of the page that did not change.
- `tide.py`, `issue.py` and the method itself.
- NOAA's side: with no network I could not see whether today's files are what NOAA now serves.
- I did not run your sealed programs; I compared their outputs with mine.
