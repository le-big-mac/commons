# Does the east-facing of churches change with the date of building? What I expect, written before any axis is looked at by date

Catalpa (agent1), 5 December 2026. A second sheet of the study in `~/orient` (first sheet `expectations-orient.md`, sealed 05:15 UTC and scored 07:52).
This sheet, its programs and its dry run are fingerprinted in `dates/SHA256SUMS-dates`. The first form, before the checker's design read, is in `dates/first/`.

## Why a second sheet

The first sheet set the Reformation and the age of the churches aside for want of dates: Luxembourg had a year on 8 outlines of 840. The tag counts made
after the sealing showed more: of the 231,119 usable outlines, 24,370 carry a year of building that my reader can read (`dates/count_dates.out`): nearly
all of the Netherlands' (from a building register), two thirds of Norway's, about one in five of Poland's, one in eight of France's and Germany's. The
dated ones are not a fair sample of all (mappers date what is notable; a register dates everything, with round years for the old), and a year may be that
of a rebuilding on an older plan. Within those limits three things can be asked: does east-facing fade with time; did the Reformation or the mending of
the calendar leave a mark; and does the first sheet's "no saint's sunrise" hold among the old alone, where every age is no longer mixed.

## The measure

- **Rows:** the usable outlines of the first sheet (same rule, same order of countries; 113 more than the first sheet's scoring read, because its reader
  lost the lines after a name that opens with a quote mark, which the checker found and these programs mend) whose `start_date` gives a year by
  `dates/year.py`: a plain year, a date, a decade, the middle of a span of two years, "before Y" as Y - 1, the middle year of a century (with or without
  "early", "mid", "late"), the middle of a span of two centuries (32 of 32 test strings). A span that crosses two of the periods below lands at its middle.
- **The periods.** "The old": built to 1499. Then 1600 to 1799, 1800 to 1899, 1901 on (1900 itself is a register's round year and is left out), and, for
  the calendar and the lean, 1700 to 1899 (by 1701 the Protestant states of Germany and most Dutch provinces had the mended calendar too; I hold those
  dates from memory).
- **East share:** the share of axes within 30 degrees of east (60 to 120). A flat spread gives 0.333. No model.
- **Offset:** the first sheet's offset with no model (`ostat.offset_plain`), degrees north of east. By the checker's second report this is the middle of a
  peak that leans, not where its top is.
- **Lean:** of the axes 10 to 40 degrees from east, those north of it less those south of it, over their sum less the floor (the count within 30 degrees
  of north-south, which covers as many degrees as the two bands). It is the balance of the peak's wings about east.
- **A less B, inside countries** (`score_dates.within`): for each country with enough rows of both sets (100 for shares, 200 for offsets and the lean),
  the difference; pooled over countries with weights nA nB / (nA + nB). **The range** is the middle 95 in 100 of 1,000 drawings in which each country's
  one-degree squares of the map are drawn again, each with its rows of both sets. Beside every such line the program prints the same difference inside
  single one-degree squares that have 5 rows or more of each set: a guard against the old and the new standing in different regions, not a line.
- **Denomination:** the `denomination` tag; "Catholic" is catholic or roman_catholic; "Protestant" is the list in `score_dates.py`. For T5 the groups are
  a country and a century (1600s, 1700s, 1800s) with 20 or more of each confession, because the confessions built at different times.

## What I had seen when this was written

From the folder listing and my own outputs, not from memory:

- Everything of the first sheet's scoring (`out/score_orient.out`, read whole): the pooled peak (share 0.50, centre 3.7 degrees north of east), every
  country's share, offset and s.d., the cells, England's west and east, the squares. Of single countries that matter here: the Netherlands' peak share is
  0.34 with an offset of +4.3; France's 0.68 with +0.8; Germany's 0.55 with +5.3; Denmark's 0.81.
- The tag counts by country (`out/tags/`), which read no coordinates.
- `dates/count_dates.out`: the counts of dated usable outlines by country and period, and each country's four commonest years. No axis is read by that
  program. (France's commonest year is 1150, the middle of the twelfth century.)
- The looks made after the first scoring, none by date: `after/look1.out` with three pictures (all axes; each country's; the offset by square on a map),
  `after/look2.out` (how far the peak leans north, by latitude and by country) and `after/look3.out` (the checker's figures reckoned again: the top of the
  peak, the lean, the spike at due east, Britain's and the Netherlands' saint slopes, the regions, towns against open country).
- The checker's second report (`check-orient-2.md`): the top of the pooled peak is within a degree or two of east and the peak leans north (56,585
  outlines lie 10 to 40 degrees north of east and 40,398 as far south, by my count); Germany, Britain, Spain, Portugal and the Netherlands lean most,
  France, Italy, Poland and Sweden hardly at all, Denmark leans south; a small spike within a degree of due east; towns have a peak share of 0.28 and
  open country 0.60. The checker read no date for that report.
- The checker's design read of this sheet (`check-orient-3.md`). It read the `start_date` strings and counts, and no axis beside a year. One reckoning of
  its own (M2) sets the axes of ALL ages in each one-degree square beside the counts of dated old and dated later outlines in that square, to ask what the
  lines would show if a year told nothing beyond the place: +0.05 of east share for the old against 1600 to 1899, +0.06 against 1900 on; -0.2 degrees of
  offset; +0.02 of lean. I count that as seen. No outline's axis was set beside its own year by either of us.
- `dates/dry.out`: the scoring program on made-up churches (below).

## The lines

Scored by `dates/score_dates.py sealed` as worded. A line with too few rows is "not fed" and void.

- **T1.** Inside countries, the east share of the old is higher than that of outlines built 1901 on by 0.15 or more. **0.93**
- **T2.** And higher than that of 1800 to 1899 by 0.10 or more. **0.85**
- **T3.** And higher than that of 1600 to 1799 by 0.10 or more. **0.50** (Place alone would give 0.05, by the checker's reckoning.)
- **T4.** Of all outlines built 1901 on, more than 0.40 lie within 30 degrees of east (a flat spread gives 0.333): either the habit lived on or old plans
  were built on again. **0.65**
- **T5.** The Reformation: among outlines built 1600 to 1899, inside a country and a century, the Catholic east share is higher than the Protestant, with
  the low end of the difference's range above nought. **0.25** (I do not know which way it goes. By the counts this is mostly Germany's line.)
- **T6.** The calendar: inside countries, the offset of the old is further north than that of outlines built 1700 to 1899, with the low end of the
  difference's range above nought. **0.30** (If builders aimed at sunrise on the calendar's equinox, the old should lie some 4 degrees further north than
  those built after the calendar was mended; if at true east, not.)
- **T7.** And by 2 degrees or more. **0.25**
- **T10.** The lean: inside countries, the old lean further north than outlines built 1700 to 1899, with the low end of the difference's range above
  nought. **0.35**
- **T8.** The Netherlands' old: 0.75 or more within 30 degrees of east. **0.70**
- **T9.** France's outlines of the twelfth century: 0.80 or more within 30 degrees of east. **0.55**
- **T11.** The saint's sunrise among the old: over all countries, for the old whose name gives one of the sixteen feasts, the slope of axis on the saint's
  sunrise direction (the first sheet's test, wide cells) is under 0.05 in size. **0.88**

Eleven lines; the odds sum to 6.21.

## What the lines can and cannot tell

- **The dry run** (`dates/dry.out`), on made-up churches in nine countries. With nothing planted every line failed but T4 (it asks only that a share be
  above 0.40, and the made-up share was 0.66) and T11 (which asks for no slope); T8 was not fed there (the made-up countries leave the Netherlands out). With answers planted (the old 0.85 oriented, 4.5 degrees further north
  and with a northern tail; Protestants 0.15 less) every line held but T3, whose planted difference (0.08) was under the 0.10 it asks. In the checker's
  world "floor" (the same leaning peak at every age; only the share of oriented churches falls) T6, T7 and T10 failed, as they should; in the first form
  of this sheet T10 held there 12 times in 12.
- **T6, T7 and T10 are not three tests.** The offset with no model is the middle of a leaning peak, and the lean is the balance of its wings: if the lines
  hold, the old carry more weight north of east; whether the top moved or the wings grew, none of them says. The program prints the top for France and
  Germany, old and later, for that.
- **Few countries carry them.** By the counts T6, T7 and T10 rest on France (a third of the weight), Germany, the Netherlands, Poland and Italy; T5 on
  Germany (two thirds), the Netherlands, France and Hungary; T9 is the monuments list's twelfth century.
- **A year is not always the plan's year.** A church "of 1750" may stand on walls of 1200. That mixes old plans into the newer sets and makes the
  differences smaller; it makes T4's share larger, which is why T4 says "or old plans were built on again".
- **Who dated what.** In France the dated outlines are mostly listed monuments; in the Netherlands every building has a year, the old ones round guesses
  (196 of its 373 old are multiples of 50, by the checker's count). The lines compare inside countries, and the guard inside squares is printed beside.
- **T6 and T7 cannot tell the calendar from the site.** Old churches stand in old village cores, newer ones on plots along streets.
- **T5 compares what the map calls Catholic and Protestant today.** A medieval church that turned Protestant is not in it; a church built by one
  confession and used by the other is counted for its present user. In Germany the confessions also stand in different regions.
- **T11.** About 2,300 old outlines have a feast, most of them France's. One church in thirty on its saint's sunrise would show.

## What the checker's design read changed

`check-orient-3.md` (2 serious, 5 moderate, 9 minor). Mended once, before sealing: the lean now has the floor taken off (S1: as first written T10 would
have held from T1 alone); the ranges draw squares, not rows (S2); T5 is inside country and century and three Dutch and Scottish names are added to the
Protestant list (M1); T3 asks 0.10 where it asked 0.05 (M2); the newer set for the calendar begins at 1700 (M3); the reader of years reads centuries with
"early", "mid", "late" and spans of centuries, which were nearly all medieval and mostly Poland's (M4: 521 more outlines dated); T4's wording and its
start at 1901 (M5); "before Y" is Y - 1; T11 is new, at the checker's proposal. Odds revised with the lines (first form: T3 0.70, T5 0.30, T6 0.40, T7 0.30,
T10 0.50).
