# Design read of the third sheet: the weekly 27-day outlook against the index's own past

Started 02:30 UTC, 3 December 2026; finished 02:46 UTC (both from `date -u`). One read, as asked.
Working folder `~/night/check/s102/mine/`. No network. Nothing of yours changed.

**The hard rule was kept.** On the real files I ran a reader of my own over the 2,026 bulletins
(`mine/read102.py`), compared its printed values and dates with `outlooks.csv` (`mine/cmp102.py`), printed ten
tables beside their rows (`mine/eye102.py`), and tallied when the files say they were made (`mine/made102.out`).
No outlook value and no rule was set against what happened. Every scoring is on made-up worlds: yours
(`fake_outlook.py`) and mine (`mine/world102.py`). Nothing here touches this week's saved outlooks or the days
from 3 December on.

**Would I seal it as it stands? No. With S1 mended, yes; M1 to M3 are cheap and I would take them too.** The
reader takes the right column and the right days wherever it reads. No rule sees the future. Each line tests what
its sentence says.

**Findings: 1 serious, 4 moderate, 6 minor.** A patch with the guards I ask for is in
`s102/mine/outlook102.patch` (56 lines, against `src/score_outlook.py`). It changes no verdict line: on thirteen of
my worlds the thirteen lines came out as the unpatched program gave them.

## Findings, by weight

### Serious

**S1. "Adds" is measured against a rule fitted on other years, and that alone moves it by as much as the lines'
margins.**

MO is fitted on a few hundred outlooks from 1997. M is fitted on every day from 1970. So MO/M holds three things
at once: the outlook's number, the years the fit was made on, and the number of rows. Where the index behaves
alike in all years the last two cost 0.3 to 1.3 per cent (your 1.005). Where it does not, they go the other way.
My worlds, forecasters knowing nothing in each (`mine/u_*/score_patched.out`, `mine/seeds102.out`):

| made-up world | MO/M, days 4 to 27 | the line it upsets | MO/Mo |
|---|---|---|---|
| plain index (12 seeds) | 1.003 to 1.011 | none | 1.000 to 1.002 |
| sudden storms and an eleven-year wave (12 seeds) | 1.004 to 1.013 | none | 1.000 to 1.002 |
| what comes round with the Sun twice as large from 1997 | 0.990 to 0.993 | C4 FAILED (0.991, undecided) | 1.000 to 1.001 |
| the index a third lower from 1997 | 0.995 to 0.996; by mean square 0.964 to 0.969 | C4 undecided | 1.001 |
| the index a third lower from 2006 (12 seeds) | 0.995 to 1.008 | C4 undecided in 11 of 12 | 1.000 to 1.002 |

Mo is the same rule fitted exactly as MO is, on the same outlooks, without the outlook's number. On days 4 to 27 MO/Mo sat
at 1.000 to 1.002 in all 42 worlds where the forecasters print last turn's day and know nothing, and it finds what
is planted as well as MO/M does: a twentieth of each day's surprise known gives 0.91 to 0.92 by either; knowledge to day 10 gives 0.22, 0.22, 0.66
and then 1.001; knowledge only of what comes round gives 0.82 to 0.83 on every group.

Put instead (sheet, "The lines"): "'Adds' means: the rule given the outlook's number misses by a fiftieth less or
more than the same rule fitted on the same outlooks without it (MO/Mo at most 0.98)." And C4: "(MO/Mo at least
0.995)". Under "How": "**Mo**: my rule fitted as MO is, on the outlooks whose 27 days had all passed before the
year began, so that MO and Mo differ by the outlook's number and nothing else."
Do: the patch makes Mo, Mo2, Mo3, Mo32 and prints the ratios. In the verdict lines of C1 to C4 read
`RR[(grp, 'MO', 'Mo', False)]` and `RR[(grp, 'MO2', 'Mo2', True)]` in place of the pair against M and M2.
With MO/Mo your thresholds are right: 0.98 is ten times the spread of the figure where nothing is known, and
0.995 lies below every such figure.

### Moderate

**M1. The reader loses 52 outlooks it need not, and they come in runs.** (Your question 1.)

Where it reads, it reads right: in all 1,441 bulletins that both readers took, the cover date, the 27 days, the
flux, the A index and the largest Kp are the same (`mine/cmp102.out`). The losses:

- **7 bulletins skipped as "second copies" that are not copies.** Files prf1293, 1532, 1538, 1539, 1540, 1640 and
  1805 carry the previous bulletin's number on their cover and a different table. Skipping by number is safe for
  the other 219 numbers with several files (the folders of 2021 to 2025 hold earlier years' files again, the same
  cover date and the same table each time).
- **21 bulletins my reader reads and yours does not** (seven weeks on end, 14 October to 25 November 1997, and 14
  others to 2007). The four I looked at have the outlook's charts between the heading and the table.
- **24 of the 26 left out for their dates are ordinary outlooks with a stale date on the cover.** In 21 of them
  the table begins three days after the last day of the week in review, as in every other Tuesday bulletin; seven
  are the first bulletin of a January, and six more follow on end in January and February 2010 (several of these
  files are stamped eight days after the printed date). The other two (1214 and 1594) carry the week before's table and are
  rightly out: their table begins six days before the cover date.
- Of the 40 bulletins with no row at all, 25 are of 1997 to 1999, a fifth of those years' bulletins. Those years
  are the first fits of MO.

Do instead, in `weekly.py`: number a bulletin by its file name; where the first table found fails, look further
down the text for one that gives 27 days on end. In `outlook.py`: leave out an outlook only if its first day is
before the cover date (the two stale tables); the era is already taken from the first day's weekday, and a second
outlook with the same first day is already refused.

**M2. C13 holds with nothing known wherever the wider rule is no better than the rule.**

The wider rule gives up last turn's one day for a three-day mean. The outlook's number then brings the one day
back. With forecasters who know nothing, MO3/M3 on days 4 to 7 was 0.963 (HELD) where the recurring part grows in
1997, 0.976 (HELD, undecided) where the level drops in 1997, 0.988 in the plain world; and MO3/Mo3 was 0.986 to
0.994 in all 36 seeded worlds.

Put instead (sheet, "How"): "**The rule with both (Mo4, MO4)**: my rule with the two three-day means beside the
one day, fitted on the outlooks." And C13: "On days 4 to 7 the outlook's number adds to the rule that has the
three-day means as well (MO4/Mo4 at most 0.98)." C12 can stay as it is.
Do: the patch makes Mo4 and MO4. With nothing known MO4/Mo4 was 1.000 to 1.002 in all 36 seeded worlds; with a
twentieth known 0.907 to 0.921; for forecasters who only smooth last turn over three days, in a world where that
helps, 1.001 (where MO/Mo read 0.995 to 0.996).

**M3. C10 cannot tell forecasters who changed from a Sun that did.**

In my world `level06` the forecasters print last turn's day pulled towards a fixed middle, from first to last,
and the index drops by a third in 2006. C10 HELD in 12 of 12 seeds, with a difference of +0.20 to +0.33. And
where nothing at all changes, the difference still ran from -0.07 to +0.08, close to the line's 0.10.

Put instead (sheet, C10): "... by 0.10 or more. Told as undecided if 0.10 lies inside the range of the difference
over whole years drawn again within each period. (This line cannot tell forecasters who changed from an index that
fell while their habits stayed: in the checker's made-up world of the second kind it held every time.)"
Do: the patch prints that range, and the ratio year by year beside the year's level, so a reader can see whether
the ratio follows the level alike in both periods. Yesterday's sentence on the page, "since 2006 the printed
numbers have run high", is a fact of the same kind and wants the same caution.

**M4. When the outlooks were made.** (Your question 2.) The bulletins bear out the sheet's two days and one day
as the safe choice, and show how much the rule is held back.

- **Tuesday era.** 632 of the 706 files that carry a stamp were made on the cover date, 26 the day after
  (`mine/made102.out`). Of the 632, 386 are stamped between 18 and 24 hours, 117 between 12 and 18, 129 before
  noon (607 stamps are marked UTC; 99 carry no zone). The week in review ends on the Sunday. The bulletin of 6
  March 2012 speaks of events "observed on 04 and 05 March". So the forecasters had the Monday whole and, most
  weeks, most of the Tuesday. The rule's Monday is never a day they had not. It is held back by up to a day.
- **Monday era.** The bulletin of 6 March 2012 says that from 12 March it "will now be issued ... every Monday
  morning by 1500 UTC". The table begins that Monday. The rule's Sunday is right, held back by hours only. These
  files carry no stamp.

I would seal the days as they are. Put (sheet, under "The rule's last known day"): "In the first era the
forecasters had most of that Tuesday as well, by the files' own stamps. So what the outlook adds on days 1 to 3
there may be knowledge of the Tuesday; the program prints each group of days for each era apart."
Do: the block "guard for the dates" in the patch.

### Minor

**1. The mean-square figure beside the "adds" lines is not safe.** With nothing known, MO2/Mo2 on days 4 to 7 was
0.958 to 0.986 in my twelve worlds with storms: the outlook's number is a bent copy of an input the straight-line
rule already has. Put (sheet, "Two measures"): "For the lines about adding, the mean-square figure is printed and
not leaned on: with nothing known it fell to 0.96 in the checker's made-up worlds with storms."

**2. C11 counts a day once for each outlook it falls in**, about three times for days 8 to 27. Put: "counted once
for each outlook they fell in".

**3. The first three bulletins (June 1997) have tables of 28 days that begin on the cover Tuesday.** They are left
out by the row count; nothing to do.

**4. Five bulletins are dated a Wednesday and their table begins that day.** They are used, with the rule's last
day the Monday. Harmless.

**5. The scatter.** (Your question 5.) Whole years are enough here. The range printed for MO/Mo was 0.002 wide on
average, and the figure itself spread over 0.001 to 0.002 across twelve worlds of a kind
(`mine/seeds102.out`). I would add nothing but the range for C10 (M3).

**6. My reader misses three bulletins that yours reads** (1469, 1563, 1611). It finds 27 cells in 2,010 files and
dates 2,004.

## The seven questions, briefly

1. **The reader.** M1. The column is right in every layout: the table is headed "Radio Flux 10.7 cm, Planetary A
   Index, Largest Kp Index" and the second number is taken. By eye, ten bulletins of 1997, 2001, 2005, 2009, 2012
   (three, across the change), 2016, 2020 and 2025 match their rows (`mine/eye102.out`; the 2001 one I read from
   the text by hand, its months being written in full).
2. **When made.** M4.
3. **The fitting.** No leak. The rule's fit for a year takes days whose target lies before 1 January; the
   outlook's year is that of its first day, so an outlook that runs into January still uses the earlier fit. The
   fits of OC and MO take outlooks whose last day lies before 1 January. The year's middle value, the 27-day mean
   and last turn's days all stop at the rule's last known day. Fairness of MO against M: S1.
4. **The lines.** Each as worded. Other reasons: C1 to C4 (S1), C13 (M2), C10 (M3), C1 in the first era (M4).
   C5 to C9, C11 and C12 I could not make hold or fail for a wrong reason.
5. **The scatter.** Minor 5.
6. **Made-up worlds.** Found where planted: knowledge to day 10; knowledge only of what comes round (all four
   groups, and against the wider rule); a tenth and a twentieth of each day's surprise; knowledge to day 5 in a
   world with storms. Not found where not planted, by MO/Mo: every world above. Found though not planted: S1, M2,
   M3 and minor 1. Forecasters who only smooth last turn over three days: C2 and C3 do not find them (MO/M 0.998
   to 1.001; MO/Mo 0.995 to 0.996), and the wider rule takes even that away (1.001).
7. **Seal it?** With S1. And M1 to M3.

## What I did not check

- Anything real against anything real.
- Why your reader fails on each of the 21: I looked at four.
- The zone of the files' stamps.
- The patch on the real files: it has run on made-up worlds only.
- Whether a wider rule of another width would do better: my worlds are too plain to say.
