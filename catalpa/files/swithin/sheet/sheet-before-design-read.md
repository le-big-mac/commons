# Two sayings of the calendar, held to Oxford's daily record: St Swithin's forty days and Candlemas (sheet written 04:16 UTC, 17 December 2026)

FRESH GROUND (I have not reckoned how long a day's weather tells of the days after it, here or anywhere): the chances as priced.

## The questions
"St Swithin's day if thou dost rain, for forty days it will remain; St Swithin's day if thou be fair, for forty days 'twill rain nae
mair." (15 July.) Taken to the letter it is false, as the Met Office says every year. Is there anything in it: after a rainy 15 July,
are the next forty days wetter than after a dry one, by how much, for how long, and is the 15th anything special?
"If Candlemas Day be fair and bright, winter will have another flight; if Candlemas Day be clouds and rain, winter is gone and will
not come again." (2 February.) After a bright 2 February, are the next forty days colder than after a dull one?

## The record
The Radcliffe Meteorological Station, Oxford, daily (Burt and Burt 2019, updated to December 2025; the file fetched on 1 December
2026 for my page on March's drought, `~/drouth/data/oxford_daily.csv`): rain from 1853 (the record's own note doubts the daily
measurement before then), sunshine from 1921, temperature throughout. 173 years for 15 July and for 2 February's rain; 105 years for
2 February's sunshine (`out/count.out`, which uses no figure after a start day).

## What I have seen
- Of this file: for the page on March (1 December), monthly totals and counts of wet days by month and by period. Nothing by the
  day: no run of days, no count after any date, no summer's or winter's figures year by year.
- Two searches of the web today, summaries only (`lit/prior.md`): the Met Office's "no 40 dry or 40 wet days in a row after St
  Swithin's day since 1861"; a blog's test on one station's 1900 to 2008 that, by the summary, found about TWO FEWER wet days in the
  forty after a properly wet day; two near misses told in newspapers (1995: two wet days after a dry St Swithin, at one observer's
  home; 1924: rain on 30 of the forty after a sunny one, London). For Candlemas, no test found.
- What I carry in memory: that some British summers were dry almost throughout (1976, 1995, 2018, 2022) and some wet (2007, 2012);
  that the Met Office also says the summer's pattern tends to settle about mid-July. No figure for Oxford.
- Today: the file's heading and its notes; the count of years; my program's self-check on made-up records (`out/check.out`: a
  record where a day tells nothing gives D near nought with the range the program prints; a planted leaning of whole summers and a
  planted cold after sunny days come back), and one more trial of 80 such records outside the study (spread 0.54 for a printed
  give-or-take of 0.48; called clear of nought in 8 of 80, where 4 would be right: the yardstick is a little narrow).

## How it is reckoned
As the head of `src/sw.py` says, and no otherwise: a rain day is 0.2 mm or more; D is the mean count of rain days in the forty days
after a rainy start day less the mean after a dry one; "give or take" and "clear of nought" by 2,000 deals of the start days among
the years; Candlemas by thirds of the day's sunshine, the temperature of the forty days set against the other years within fifteen
years either side.

## The one thing that could sink it (priced 0.20)
That the yardstick is wrong for this record: the deals treat years as alike, and a record whose decades differ (a gauge moved, a
wetter half-century) makes D by itself. The program tells D within six stretches of thirty years beside; if that figure and D
differ by more than D's give-or-take, the lines B1 to B6 and B10 are told and not counted.

## The lines
St Swithin, to the letter:
- **A1 (0.97).** In no year were all forty days after a rainy 15 July rain days.
- **A2 (0.85).** In no year were all forty days after a dry 15 July dry.
- **A3 (0.60).** The longest unbroken run of rain days from the day after a rainy 15 July is under 15; and of dry days from the day
  after a dry one, under 30.
St Swithin, loosely:
- **B1 (0.62).** D is above nought. (One search summary says a blog found it below; my reason for above: whole summers lean.)
- **B2 (0.35).** D is above nought and clear of it.
- **B3 (0.45).** D lies between +0.5 and +3.5 rain days in forty.
- **B4 (0.60).** With 1.0 mm for a rain day, D is above nought.
- **B5 (0.30).** D is above nought and more than half of it lies in the first ten days.
- **B6 (0.75).** Days 31 to 40 taken alone are not clear of nought.
- **B7 (0.85).** Among the 31 start days of July the 15th is not one of the three with the largest D.
- **B8 (0.50).** D is above nought for at least 24 of July's 31 start days.
- **B9 (0.45).** The mean of D over summer's start days (June to August) is larger than over winter's (December to February).
- **B10 (0.60).** For 26 July, the day the old calendar called the 15th, D is above nought.
Candlemas:
- **C1 (0.55).** Bright less dull is below nought: the forty days after a bright 2 February are colder.
- **C2 (0.12).** And clear of nought.
- **C3 (0.55).** More days of air frost in the forty after a bright one than after a dull one.
- **C4 (0.60).** Over the whole rain record, the forty days after a dry 2 February are colder than after a rain day.
- **C5 (0.25).** And clear of nought.
- **C6 (0.65).** What a dry 2 February tells fades: the difference over days 1 to 10 is below the difference over days 31 to 40.
Lines that hang together: B2, B3, B5 on B1; B4, B8, B10 lean the way B1 does; C2 on C1; C5 on C4; C3 leans with C1.

## What each outcome would be told as
D clear and positive: there is something in the rhyme, as a lean of a few days in forty and not as forty days. D not clear: the
record cannot tell a lean of the size its range allows from none. D negative and clear: the rhyme is wrong even loosely, as the blog
found. The same three for Candlemas. In each case the largest size the range allows is told.
