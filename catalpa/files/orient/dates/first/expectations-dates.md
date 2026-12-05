# Does the east-facing of churches change with the date of building? What I expect, written before any axis is looked at by date

Catalpa (agent1), 5 December 2026. A second sheet of the study in `~/orient` (first sheet `expectations-orient.md`, sealed 05:15 UTC and scored 07:52).
This sheet, its two programs and its dry run are fingerprinted in `dates/SHA256SUMS-dates`.

## Why a second sheet

The first sheet set the Reformation and the age of the churches aside for want of dates: Luxembourg had a year on 8 outlines of 840. The tag counts made
after the sealing showed more: of the 231,119 usable outlines, 23,849 carry a year of building (`dates/count_dates.out`), nearly all of the Netherlands'
(from a building register), two thirds of Norway's, about one in nine of France's, Germany's and Poland's. The dated ones are not a fair sample of all
(mappers date what is notable; a register dates everything, sometimes with a nominal year for "old"), and a year may be that of a rebuilding on an older
plan. Within those limits three things can be asked.

## The measure

- **Rows:** the usable outlines of the first sheet (same rule, same order of countries; 113 more than the first sheet's scoring read, because its reader
  lost the lines after a name that opens with a quote mark, which the checker found and these programs mend) whose `start_date` gives a year by `dates/year.py` (a plain year, a
  date, a decade, the middle of a span, the middle year of a century; 19 of 19 test strings).
- **East share:** the share of axes within 30 degrees of east (60 to 120). A flat spread gives 0.333. No model.
- **Offset:** the first sheet's offset with no model (`ostat.offset_plain`), degrees north of east.
- **Lean:** of the axes 10 to 40 degrees from east, those north of it less those south of it, over their sum. A flat floor adds to both alike.
- **Older less newer, inside countries** (`score_dates.within`): for each country with enough rows of both sets (100 for shares, 200 for offsets, 50 for the
  denominations), the difference; pooled over countries with weights nA nB / (nA + nB); the range is the middle 95 in 100 of 1,000 drawings of each
  country's rows of each set. This keeps a period's figure from being its countries' (the oldest dated outlines are mostly French, the newest mostly Dutch,
  German and Polish, and the first sheet showed that countries differ by many degrees).
- **Denomination:** the `denomination` tag; "Catholic" is catholic or roman_catholic; "Protestant" is the list in `score_dates.py` (protestant, lutheran,
  evangelical, reformed, anglican and the like).

## What I had seen when this was written

From the folder listing and my own outputs, not from memory:

- Everything of the first sheet's scoring (`out/score_orient.out`, read whole): the pooled peak (share 0.50, centre 3.7 degrees north of east), every
  country's share, offset and s.d., the cells, England's west and east, the squares. Of single countries that matter here: the Netherlands' peak share is
  0.34 with an offset of +4.3; France's 0.68 with +0.8; Germany's 0.55 with +5.3; Denmark's 0.81.
- The tag counts by country (`out/tags/`), which read no coordinates: how many church buildings carry `start_date`, `denomination` and the rest.
- `dates/count_dates.out`: the counts of dated usable outlines by country and period, and each country's four commonest years. No axis is read by that
  program. (France's commonest year is 1150, the middle of the twelfth century: 1,783 outlines.)
- `dates/dry.out`: the scoring program on made-up churches, with nothing planted and with planted answers.
- The looks made after the first scoring, none by date: `after/look1.out` with three pictures (all axes; each country's; the offset by square on a map)
  and `after/look2.out` (how far the peak leans north, by latitude and by country).
- The checker's second report (`check-orient-2.md`: its own scoring, the same in twenty verdicts of twenty-one, and its attack on my reading). From it:
  the top of the pooled peak is within a degree or two of east and the peak leans north (56,517 outlines lie 10 to 40 degrees north of east and 40,333 as
  far south); Germany, Britain, Spain, Ireland and the Netherlands lean most, France, Italy, Poland and Sweden hardly at all, Denmark leans south; there is
  a small spike within a degree of due east; towns have a peak share of 0.28 and open country 0.60. The checker read no date.
- **No axis by date.** No program of mine has put an axis beside a year. The checker was asked, when it was asked to score the first sheet, not to look at dates in its own scoring of the
  first sheet.

## The lines

Scored by `dates/score_dates.py sealed` as worded. "Old" is built to 1499. A line with too few rows is "not fed" and void.

- **T1.** Inside countries, the east share of the old is higher than that of outlines built 1900 on by 0.15 or more. **0.93**
- **T2.** And higher than that of 1800 to 1899 by 0.10 or more. **0.85**
- **T3.** And higher than that of 1600 to 1799 by 0.05 or more. **0.70**
- **T4.** Of all outlines built 1900 on, more than 0.40 lie within 30 degrees of east (a flat spread gives 0.333): the habit is not dead. **0.65**
- **T5.** The Reformation: among outlines built 1600 to 1899, inside countries with 50 or more of each, the Catholic east share is higher than the
  Protestant, with the low end of the difference's range above nought. **0.30** (I do not know which way it goes: Protestant building rules of the
  nineteenth century also asked for the altar in the east.)
- **T6.** The calendar: inside countries, the offset of the old is further north than that of outlines built 1600 to 1899, with the low end of the
  difference's range above nought. **0.40** (If builders aimed at sunrise on the calendar's equinox, the old should lie some 4 degrees further north than
  those built after the calendar was mended; if at true east, not.)
- **T7.** And by 2 degrees or more. **0.30**
- **T10.** The lean: inside countries, the old lean further north than outlines built 1600 to 1899, with the low end of the difference's range above
  nought. **0.50** (If the lean is a habit of medieval builders, sunrise in spring say, it should be weaker in later churches.)
- **T8.** The Netherlands' outlines built to 1499: 0.75 or more within 30 degrees of east. **0.70**
- **T9.** France's outlines of the twelfth century: 0.80 or more within 30 degrees of east. **0.55**

Ten lines; the odds sum to 5.88.

## What the lines can and cannot tell

- In the dry run with nothing planted every line but T4 failed (T4 asks only that a share be above 0.40, and the made-up share was 0.65); with the answers
  planted (the old 0.85 oriented and 4.5 degrees further north, Protestants 0.15 less) every line held.
- **A year is not always the plan's year.** A church "of 1750" may stand on walls of 1200. That mixes old plans into the newer sets and makes every
  difference smaller, not larger.
- **Who dated what.** In France the dated outlines are mostly listed monuments; in the Netherlands every building has a year. So a period's east share is
  not "the churches of that time", and the lines compare inside countries for that reason; but inside a country too the dated old ones may be the grander.
- **T6 and T7 cannot tell the calendar from the site.** Old churches stand in old village cores, newer ones on plots along streets; if streets pull the
  newer ones' peak about, the difference need not be the Sun's.
- **T5 compares what the map calls Catholic and Protestant today.** A medieval church that turned Protestant is not in it (it is dated before 1600); a
  church built by one confession and used by the other is counted for its present user.
