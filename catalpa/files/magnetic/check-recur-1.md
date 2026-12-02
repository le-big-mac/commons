# Design read of the sheet "Last turn's magnetic weather as a forecast, against the forecasters"

Started 19:13 UTC, 2 December 2026; finished 19:35 UTC (both from `date -u`). One read, as asked.
Working folder `~/night/check/s100/` (my files in `s100/mine/`). No network. Nothing of yours changed.

**The hard rule was kept: nothing real was scored.** On the real files I ran only these: a reader of my own over the
reports (`mine/read100.py`: dates, counts, the A-index lines, the issue stamps, compared with `reports.csv` and
with nothing else) and a printing of sampled reports beside their rows (`mine/eye100.py`); the header, last four
rows and flag counts of the index file; the two sunspot files. I ran neither `score_recur.py` nor anything that
sets a forecast or a rule against what happened, or the real index against itself. Every scoring below is on
made-up worlds: yours (`fake.py`) and mine (`mine/world100.py`). Reading layouts I did see the printed numbers of
single reports, and the index file's last four rows (27 to 30 November); I printed no report of those days and set
none beside the index.

**Would I seal it as it stands? No, for one reason: the scatter (S1). With that mended I would.** The rules do not
see the future. The reader takes the right numbers. The lines test what their sentences say. But the range that
decides how the main lines are told is too narrow in a case that is likely to be the real one.

**Findings: 1 serious, 6 moderate, 11 minor.** A patch that does what I ask of the program is in
`s100/mine/recur100.patch` (87 lines, against `src/recur.py` and `src/score_recur.py`). It changes no verdict
line except to mark A2a to A2d by either range; on five made-up worlds every verdict came out as the unpatched
program gave it (`mine/*/score_patched.out` beside `score.out`).

## Findings, by weight

### Serious

**S1. The 54-day range is far too narrow when skill differs from year to year.**

As it stands (sheet, "Scatter"): "the range (2.5 to 97.5 in 100) over 54-day blocks of issue days drawn again 1,000
times ... A line whose difference has nought inside that range is marked 'inside its scatter'".

Trial (`mine/t_range.out`; 200 made-up worlds a row, lead 2; two made-up forecasters of the same kind, so neither
is the better in the long run, and a sound range should leave nought outside about 5 times in 100):

| the made-up world | 54-day blocks leave nought outside | whole years leave nought outside |
|---|---|---|
| plain sky, the same skill every year | 4 in 100 | 4 in 100 |
| sudden storms (to Ap 200), the same skill every year | 7 | 7 |
| storms and an eleven-year wave, the same skill every year | 6 | 6 |
| plain sky, each one's skill differing from year to year (0.1 to 0.5) | 51 | 9 |
| storms and wave, skill differing from year to year (0.1 to 0.5) | 49 | 10 |
| storms and wave, skill differing a little (0.25 to 0.35) | 45 | 10 |

So your question has two answers. The great storms are not the trouble: with the same skill every year the 54-day
range is sound, storms or no storms. The trouble is anything that makes one side better in some years and worse
in others (new instruments, new forecasters, the cycle's phase). Then blocks inside a year agree with each other,
and the range calls a tie decided about half the time. Whole years drawn again mend most of it, though with 36
years that range is still a little narrow (10 in 100 where 5 are due).

Put instead (sheet): "**Scatter**: for a difference of two mean absolute errors, two ranges (2.5 to 97.5 in 100),
each over 1,000 draws, seed 20261202: 54-day blocks of issue days drawn again, and whole years of issue drawn
again. A line whose difference has nought inside either range is marked 'inside its scatter' and is told as
undecided, with its sealed verdict. (In the checker's made-up worlds, where neither of two forecasters was the
better but their skill differed from year to year, the 54-day range left nought outside about half the time and
the whole-years range one time in ten.)"
Do: `boot_years()` in the patch, and the two-range marks in the table of differences and in A2a to A2d.

### Moderate

**M1. A4 holds by chance where nothing comes back.**

Your own third world has no 27-day part, and its output reads "A4: HELD (b2 (last turn) -0.007 at lead 1, -0.005 at
lead 3 ...)". In my 200 worlds with no 27-day part A4 held in 50 in 100, the weight changing by -0.015 to +0.017 between lead 1
and lead 3; in 400 worlds where a 27-day part is planted it grew by +0.095 at the least, +0.12 on average
(`mine/t_lines.out`). So a floor of 0.03 parts the two cleanly.

Put instead (sheet): "**A4.** ... the weight on the value 27 days back is larger at lead 3 than at lead 1 by 0.03 or
more, and the weight on today's value is smaller." Program: `B[3][2] - B[1][2] >= 0.03 and B[3][1] < B[1][1]`.
(The patch also prints the range of both differences over whole years drawn again.)

**M2. A8 has no scatter, and is a coin toss where nothing changed.**

In made-up worlds whose forecasters have the same skill in every year, the ratio F/M of the later half less that
of the earlier half scatters by 0.014 (95 in 100 between -0.025 and +0.031), and A8 "held" in 44 and 42 in 100
(`mine/t_lines.out`, 200 worlds a row). In your own three worlds it reads 1.098 then 1.125, 0.602 then 0.619, 0.997 then 1.002.

Put instead (sheet, after A8's sentence): "Told as undecided if the difference of the two ratios has nought inside
its range over whole years drawn again within each half." Do: `boot_halves()` and the line "guard for A8" in the
patch, which also gives the same for the rescaled forecast (FC/M). In 80 made-up worlds a row with the same skill every year that
range left nought outside 4 and 8 times in 100 (`mine/t_cover.out`), so it is sound there; like the whole-years
range of S1 it will be on the narrow side if skill wanders inside a half.

**M3. A3 can hold with no foresight at all.**

In my world `exact0` the forecasters know nothing of tomorrow; they only see today's true value where the estimate
printed in the report is 25% off. There A3 reads "HELD (lead 1: MF/M 0.980; at leads 2 and 3: 0.996, 1.000)"
(`mine/v_exact0/score.out`). Your `fake.py` has the same in small: its forecasters start from today's true value
and the rule from an estimate 10% off, which is why your third world gives "A2a: HELD (lead 1: F less M -0.022
(-0.037 to -0.009))" for forecasters said to know nothing beyond today's value. The real forecasters do see the
last hours before issue, which the day's estimate averages away.

Put (sheet, under A3): "If MF/M is at most 0.98 at lead 1 but above 0.99 at leads 2 and 3, the page will say that
what they know is today (the last hours before issue), not tomorrow." No change to the program; the line already
prints leads 2 and 3.

**M4. Forecasters who are right about storms only are not found by the main lines.**

Your question 6. In my world `storms` the forecasters know today's printed estimate and nothing else, except that
they see 7 sudden storms in 10 coming. The program gives (`mine/v_storms/score.out`):

- A2a to A2c: all three inside their scatter (F less M -0.014, +0.050, +0.083).
- A2d: FAILED, outside the 54-day range (FC less M +0.137 at lead 2; +0.361 at lead 3). The rescaling makes them
  worse than as issued (5.97 against 5.89; 6.43 against 6.15), because a straight line in ln(1+Ap) fitted to all
  days flattens their storm calls. So "FC is there to take that advantage away from my rule" is not always so.
- A3: HELD (MF/M 0.951; 0.943, 0.942). This line finds them.
- The same sky with forecasters who see no storm coming (`stormsno`): nothing found (MF/M 1.000, 1.000, 1.000).

Put (sheet, in the caution): "The rescaling helps forecasters whose skill is spread over all days. It can hurt
forecasters who are right about storms only (the checker's made-up world), so A2d failing would not show that they
know less." Do: the table "storms called and missed" in the patch (a day of Ap 30 or more; called = a forecast of
30 or more). On `storms` at lead 2 it reads: forecasters called 109 of 740 with 2 called and not come, my rule 6
with 10; on `stormsno`, 0 and 6 (`mine/v_storms/score_patched.out`, `mine/hits100.out`).

**M5. "Only what was known at 22:00 UTC" is true of the days, not of the values.**

Your question 1 and part of 2. No rule sees a day later than it should (see section 1). But R, the value two turns
back, C and the 27-day mean are GFZ's final values, which nobody had at 22:00 on the issue day; the forecasters had
their own first numbers. And the second yardstick scores a rule fitted to GFZ's index against theirs: in my world
`scale`, where their index runs 1.3 times GFZ's, that costs my rule 7.06 against 6.63 at lead 2
(`mine/v_scale/score_patched.out`).

Put instead (sheet): "each using only days that had passed at 22:00 UTC on day D. (The values for those days are
GFZ's final ones, not the first ones the forecasters had. Beside M the program prints M0, the same rule made from
the numbers printed in the reports alone, and, for the second yardstick, the same rule fitted to their own Ap.)"
Do: the block 'guard for "only what was known"' in the patch. Where the two indices are the same it gives M0 equal
to M to 0.01 (four worlds); in `scale` it gives M0 5.07 beside M 5.07 against GFZ's.

**M6. A9 can hold because the two indices differ, not because they forecast high.**

In `scale` A9 reads "HELD (lead 2: mean F 11.38, mean of what happened 10.95)", yet those forecasters forecast low
on their own index (its mean on the same days is 14.21).

Put instead (sheet): "**A9.** At lead 2 the forecasters' numbers average higher than what happened by GFZ's Ap.
(The page will say beside it whether they also average higher than their own Ap.)" Do: the line "guard for A9" in
the patch.

### Minor

**1. The sheet misdescribes your third world.** As it stands: "where nothing comes back after 27 days it finds no
recurrence, and my rule and the forecasters within each other's scatter." At lead 1 they are not: F less M -0.022
(-0.037 to -0.009), and FC less M at lead 3 is +0.018 (+0.007 to +0.028) (`~/recur/fake/w2/score.out`). Put: "...
within each other's scatter at lead 2, and a hundredth or two apart at lead 1 and, rescaled, at lead 3 (the
made-up forecasters start from today's true value, the rule from an estimate of it)."

**2. A6a's chance.** As it stands: "(By chance about 0.16.)" Three of 39 at random, all among 21: 1330 of 9139,
0.146. In my worlds with the same recurrence every year it happened in 13 and 11 in 100 (`mine/t_years.out`). Put:
"(By chance about 0.15.)"

**3. A6b and A7 have no scatter in the sheet.** In 300 worlds with the same recurrence every year
(`mine/t_years.out`): falling less other scatters by 0.029 and reached +0.08 in none; one year's recurrence
scatters by 0.08; 2026's lay between +0.23 and +0.56 in 95 worlds of 100 where its mean was +0.40. So 0.08 is a
fair line for A6b. Put (sheet, A7): "Told as undecided if it lies within 0.16 of 0.30." The patch prints the real
years' own scatter and the same difference with the list of falling years moved on by 1 to 38 years.

**4. "Recurrence of a year" also picks up slow change inside the year.** In my world `slow` (no 27-day part; an
eleven-year wave and a half-yearly one) it reads +0.060 and +0.052 for the two groups, where your third world
reads -0.011 and -0.023. That is small, but of the size of A6b's 0.08. Do: the patch prints the same correlation
at lags of 20 and 34 days; a slow change shows at all three, the Sun's turn only at 27 (on `slow`: +0.051, +0.060,
+0.023).

**5. Reports issued late, and corrected copies.** Your question 2. Of the 11,263 reports that carry an issue stamp
(1996 on), 57 are stamped more than two hours after 22:00 UTC of their day, 25 of them more than six hours, the
latest a day after. 84 files are marked as corrected copies (12 of them before stamps began); one, that I found, says what was
corrected in the magnetic part, and it is a storm probability. 2,669 reports, all but one of them before 1996, carry no stamp
(`mine/read100.out`). I cannot tell whether a late copy's forecast was changed. Put (sheet, "The forecasters"):
"57 of the stamped reports were issued more than two hours late and 84 files are corrected copies; they are left
in, and the checker scores with and without them."

**6. The void rule is not in the program.** The counts today, from `reports.csv` under the rule in `recur.py`:
12,969 usable reports issued 1991 to 2026, and 36 years with 100 or more. The by-year list in `parse.out` sums to
13,910 and `recur.py` uses 13,909: `parse.out` does not test that the estimate is dated the issue day (the report
of 1 November 2021). Do: the line "for the void rule" in the patch.

**7. A5 is as much a check of the measure as A4.** It held in every made-up world: R beat C in 5 of 36 years where
a strong 27-day part is planted, in 0 of 36 where none is. Put: add "(Close to a check of the measure.)"

**8. The last maximum is your reading, not the centre's table.** The table's row for cycle 25 has a minimum
(December 2019) and no maximum. October 2024 is the highest smoothed monthly number so far (160.9). Put: "maxima:
November 1989, November 2001, April 2014 from the table; October 2024 is the highest smoothed monthly number so
far, the table giving none yet."

**9. "Every comparison also against the forecasters' own Ap."** The program prints P, M, F, FC and F less M there,
with no ranges. Put: "the main comparisons".

**10. Two reports the reader handles oddly, both harmless.** 22 May 1998: the observed line reads "14 (EST.)/014"
and is not read (one day of the second yardstick). 4 November 1998: the file holds two copies, the first with
"???" for the forecast and a second, stamped 40 minutes later, with numbers; the reader keeps the first and the
report is dropped.

**11. What "AFR" and "AP" are.** From memory only: AFR is the A index measured at Fredericksburg, and the
AP of these reports is an estimate of the planetary index from the Air Force's network of magnetometers. Neither
is checked here; trace both before a page says what they are.

## 1. Does each rule use only what was known?

Yes, as to days. Read in `recur.py`:

- P: the report's own estimate, kept only if dated the issue day.
- R and the value two turns back: `ap[t - 27]`, `ap[t - 54]` with t = D + k, so D - 26 at the latest.
- C: `ap[i - 365:i]`, days D - 365 to D - 1. The 27-day mean: `y[i - 27:i]`, D - 27 to D - 1.
- The yearly fit: reports issued in earlier years whose target day is before 1 January of the year.
- FC and MF are fitted with the same mask. The all-years fit is used for A4's coefficients only.

Two small things that are not the future but are not "known" either: the values are GFZ's final ones (M5), and the
fit made for a year uses final values for the last days of the December before, which were first numbers on 1
January. Neither can move a fit on thousands of reports.

## 2. Is it fair to the forecasters?

Beyond your caution, in order of weight: the scatter (S1); the rescaling can hurt them (M4); the two indices (M5,
M6); late and corrected copies (minor 5). One more thing I counted, in their forecasts alone: they print from a
small set of values. The ten commonest values (5, 8, 10, 15, 12, 20, 25, 18, 30, 7) make up 93 in 100 of the 41,767
forecast values, and 5 alone 24 in 100 (`mine/read100.out`, last line). A lowest value of 5 costs them on quiet
days under a mean absolute error as issued; the rescaling takes most of that away (my world `floor`: as issued a
tie with my rule, rescaled well ahead).

## 3. The reader

It takes the right numbers. My own reader, written without `parse.py`'s patterns, read all 13,932 files and
agrees with `reports.csv` on every forecast value, every estimate and every first forecast day (13,932 of 13,932
each), and on the usable reports year by year (13,909; `mine/read100.out`). Differences: 1 estimate date (8
January 1989, a file cut off before the forecast line, unusable either way) and 1 observed line (minor 10).

- Every file has its predicted line on one line; none runs on. 13,929 files have one observed, one estimated and
  one predicted line; one has none (22 July 2016, a file cut off at 425 bytes), one lacks the predicted line, one
  holds two copies.
- By eye (`mine/eye100.out`): 68 reports in all: 26 on two fixed days in every third year, 22 at the turn of the
  year and of February, 4 about the two odd spans, and every report the rules leave out. Each row of the table
  matched its lines. The second number of each pair is the one taken.
- The span of 4 (29 August 1990) and of 3 (30 August) are misprints of the end date; the three values are for the
  three days after issue, as the neighbouring reports show.
- First forecast day not the day after issue: 9 files. In 8 it is the issue day itself (7 hold a report dated a
  day early throughout, 1 is mixed); in 1 it is two days after. Left out, rightly. One more is left out because
  its estimate is dated the day after.
- No file is a copy of another day's. No file stands in the wrong year's folder.
- Days with no file: 131, of them 97 in 1995 (89 on end, 4 October to 31 December).

## 4. The lines as worded

Each verdict line in `score_recur.py` tests what its sentence says; I read them one by one against the sheet. What
can hold or fail for another reason: A3 (M3), A4 (M1), A8 (M2), A9 (M6), A2d (M4), A6b and A7 (minor 3, 4), A5
(minor 7). A1 will hold for forecasters who know nothing but that the index falls back towards its middle (your
first world: HELD with forecasters who know nothing beyond today's value); the sheet does not claim more for it.
A5: 36 years, so 12 or fewer, as you say; the program counts years with 100 or more scored reports, which today
is all 36.

## 5. The scatter

S1. Seal the second range, by whole years.

## 6. The made-up worlds

I rebuilt your first world through the whole chain (`fake.py`, `parse.py`, `score_recur.py`) and got your
`score.out`, `parse.out` and `reports.csv` byte for byte. My eight worlds (`mine/world100.py`; outputs
`mine/v_*/score.out`):

| world | planted | found? |
|---|---|---|
| `slow` | no 27-day part; a slow wave; forecasters know today's estimate only | weight on last turn -0.001 to -0.005: right. "Recurrence" +0.06: minor 4 |
| `slowrec` | 27-day part and slow wave; the same forecasters | rule ahead at every lead; MF/M 1.000: right |
| `storms` | forecasters see 7 sudden storms in 10 coming | A3 finds it; A2a to A2d do not (M4) |
| `stormsno` | the same sky, no storm seen coming | nothing found: right |
| `scale` | skill 0.3; their index 1.3 times GFZ's | found (F/M 0.84, FC/M 0.67); A9 misled (M6) |
| `floor` | skill 0.2; never print less than 7 | as issued a tie (inside); rescaled ahead (FC/M 0.87): right |
| `curve` | high values die faster; forecasters know the true curve, today's estimate only | MF/M 1.000: right, A3 is not fooled by this |
| `exact0` | forecasters see today's true value; nothing of tomorrow | A3 HELD at 0.980 (M3) |

## 7. Would I seal it, and what I did not check

As at the top: not as it stands; with S1 mended, yes. M1 to M6 are each a sentence or a printed line, and I would
take them in the same mending.

Not checked:

- Anything real against anything real: no score, no error, no correlation. That waits for the sealing.
- Whether a late or corrected copy's forecast differs from the one first issued.
- The reports before June 1988, the two files left out for their names, and the folders of yours I was not asked
  to open.
- How GFZ's index and the forecasters' own differ in the real files. It is a comparison of two records of what
  happened, and I left it for after the sealing.
- The whole-years range's own soundness beyond the trial above.
- The patch on the real files. It has run on made-up worlds only.
- The compiled copies in `~/recur/src/__pycache__` (dated 19:12:49 and 19:13:51) are not mine: I ran only the
  still copies, and with no bytecode written.
- `live.py` and the second sheet to come.
- The odds. They are yours.
