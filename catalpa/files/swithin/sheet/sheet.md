# Two sayings of the calendar, held to Oxford's daily record: St Swithin's forty days and Candlemas

The sheet as sealed (this text finished 04:57 UTC, 17 December 2026, by the shell's clock). A first form (`sheet-before-design-read.md`, 04:1x) was read by
my checker before any figure of the record existed (its report 124: sixteen findings, seven required); this form takes all of them.
The odds below were set after that read and before the seal; nothing of the record has been reckoned by either of us.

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
2 February's sunshine; six stretches of 29 years (the last 28) beginning 1853, 1882, 1911, 1940, 1969, 1998 (`out/count.out`, which
prints no figure after a start day). The file's notes do not say which hours a rain day covers or to which date they are put, nor
whether sunshine was measured in one way throughout; they point to the book, which I have not read. A change in how sunshine was
measured would move the share of sunless days, and so the thirds, by decades.

## What I have seen
- Of this file: for the page on March (1 December), monthly totals and counts of wet days by month and by period. I do not
  remember what they showed for July and August, and have not looked again. Nothing by the day: no run of days, no count after any
  date, no summer's or winter's figures year by year.
- Two searches of the web today, summaries only (`lit/prior.md`): the Met Office's "no 40 dry or 40 wet days in a row after St
  Swithin's day since 1861"; a blog's test on one station's 1900 to 2008 that, by the summary, found about two fewer wet days in the
  forty after "a properly wet" day (a threshold of 0 mm; the summary is unsure of the station; it is not my D); two near misses told
  in newspapers (1995, 1924). For Candlemas, no test found.
- What I carry in memory: that rain days hang together from one day to the next, and cold or mild days likewise (common knowledge,
  and the first reason for several lines below to hold); that some British summers were dry almost throughout (1976, 1995, 2018,
  2022) and some wet (2007, 2012); that the Met Office also says the summer's pattern tends to settle about mid-July. No figure for
  Oxford.
- Today: the file's heading and its notes; the counts of years; the checker's report 124, all of whose figures are from made-up
  records of its own; my program's self-check (`out/check.out`) and two trials outside the study: 80 made-up records where a day
  tells nothing (called clear in 8 of 80; the checker's 4,000 give 5.4 in 100, so that was chance and the yardstick is sound), and
  80 each with whole summers leaning and with days tied (the figures come back: +1.86 for +1.78; +0.51 for +0.43, and +0.08 on
  days 11 to 40 where nought is asked). The self-check's own lots of 20 records are small: two of its means stand two of their
  ranges from what is asked.

## How it is reckoned
As the head of `src/sw.py` says, and no otherwise. In short:
- A rain day is 0.2 mm or more. For a start day, D is the mean count of rain days in the forty days after a rainy start day less the
  mean after a dry one, reckoned within the six stretches and averaged; the plain figure over all years is told beside.
- **What D is made of.** It is the sum, over the forty days, of how much likelier rain is after a rainy start day. A wet spell of a
  few days that straddles the start day makes D by itself (the checker's made-up records: +0.25 to +0.7, all of it in days 1 to
  10); so does a summer that leans wet as a whole (evenly over the forty days). The saying, read kindly, is the second. So the
  figure that tests it is D on DAYS 11 TO 40, and the sharp form of that is its mean over all the start days of summer (the checker:
  four to nine times sharper than one day's).
- Ranges: one start day, by 2,000 deals of the labels among the years of each stretch; a mean over a season's start days, by 400
  draws of the years within each stretch. "The truth may be as small as ... or as large as ...": the figure less the deals' upper
  95 mark, and less their lower.
- A run of wet summers shorter than a stretch (a wave of twenty years, say) passes the six stretches and counts as a lean. A gap
  in the record standing as noughts would make a dry run and D: if A2 fails, or the longest dry run is long, the year is held to
  the record's notes before it is told.
- Candlemas: bright and dull by the third-marks of the day's sunshine; if more than a third of the days had no sun, DULL is every
  sunless 2nd of February (more than a third of the years), and if a group is empty the lines print NOT JUDGED. The temperature of
  the forty days is set against the other years within fifteen years either side (at the record's two ends that leaves about a
  twelfth of a degree of a steady warming, the checker's figure). A cold spell that straddles a bright 2 February would make "bright
  less dull" as a wet spell makes D: so here too days 11 to 40 are told alone.

## What could sink it
The stretches and the days 11 to 40 are now in the measure, so the two things I feared most are met there. What is left: a record
that changed at a date inside a stretch (a gauge, a site) or a gap standing as noughts (0.15 that one of these moves a line); and
for Candlemas the sunshine's measurement (0.15).

## The lines
St Swithin, to the letter:
- **A1 (0.97).** In no year were all forty days after a rainy 15 July rain days.
- **A2 (0.85).** In no year were all forty days after a dry 15 July dry.
- **A3 (0.60).** The longest unbroken run of rain days from the day after a rainy 15 July is under 15; and of dry days from the day
  after a dry one, under 30. (It can hold only if A1 and A2 do: one forecast with two easier ones inside it.)
The 15th of July itself (its D has a give or take of half a rain day or more: these lines are about one day and are blunt):
- **B1 (0.75).** D is above nought. (Reasons: days hang together, and summers lean. A tie between days alone would do it three
  times in four.)
- **B2 (0.35).** D is above nought and clear of it.
- **B3 (0.50).** D lies between +0.5 and +3.5 rain days in forty.
- **B4 (0.72).** With 1.0 mm for a rain day, D is above nought. (Nearly B1 again: one forecast with it.)
- **B5 (0.40).** D is above nought and more than half of it lies in the first ten days. (If it holds, what the 15th shows is mostly
  a spell.)
- **B6 (0.80).** Days 31 to 40 taken alone are not clear of nought.
- **B10 (0.72).** For 26 July, the day the old calendar called the 15th, D is above nought. (Nearly a fresh draw.)
Is the saint's day special, and does the season lean:
- **B7 (0.88).** Among the 31 start days of July the 15th is not one of the three with the largest D. (Chance alone gives 0.90.)
- **B8 (0.75).** D is above nought for at least 24 of July's 31 start days. (A steep line about the mean of July's D: a tie of 0.3
  between days alone gives it half the time; a lean besides, nearly always.)
- **B9 (0.45).** The mean of D over summer's start days is larger than over winter's (the forty days). (A line about which season's
  days hang together longer, spells and leans mixed; a coin if the seasons are alike.)
- **B11 (0.75). THE LINE THAT TESTS THE SAYING, READ KINDLY.** The mean over summer's start days of D on days 11 to 40 is above
  nought and clear of it.
- **B12 (0.55).** And it lies between +0.3 and +1.3 rain days in thirty.
- **B13 (0.65).** The same figure for winter's start days is above nought and clear of it.
Candlemas:
- **C1 (0.55).** Bright less dull is below nought: the forty days after a bright 2 February are colder.
- **C2 (0.12).** And clear of nought.
- **C3 (0.55).** More days of air frost (set against the neighbouring years) in the forty after a bright one than after a dull one.
  (Nearly C1 again: one forecast with it.)
- **C4 (0.60).** Over the whole rain record, the forty days after a dry 2 February are colder than after a rain day.
- **C5 (0.25).** And clear of nought.
- **C6 (0.55).** What a dry 2 February tells fades: the difference over days 1 to 10 is below nought, and over days 31 to 40 nearer
  nought.
Lines that hang together: A3 on A1 and A2; B2, B3, B5 on B1; B4 with B1; B12 on B11; C2 on C1; C3 with C1; C5 on C4.

## What each outcome would be told as
- **Does a rainy day in summer tell of the weeks after it?** Read on B11's figure (summer's mean of D on days 11 to 40), with its
  range. Clear and above nought: there is something in the rhyme, as a lean of so many rain days in thirty and not as forty days of
  rain. Not clear: the record cannot tell a lean of the size "as large as" from none. The whole-forty figure beside it says how
  much more a spell adds.
- **The 15th itself**: D with what the truth may be as small or as large as; if most of it lies in days 1 to 10, it is told as a
  spell and not as the rhyme. "The record cannot tell" is not said from the 15th alone.
- **Is the saint's day special?** B7. If the 15th IS among July's top three, that is told with the fact that chance does it one
  time in ten.
- **Candlemas**: bright less dull over the forty days and over days 11 to 40, each with its range; dry less rain day likewise. A
  difference lying in days 1 to 10 is told as a cold spell and not as the rhyme.
- The run prints some thirty "clear or not". The reading rests on four: summer's mean on days 11 to 40, D of the 15th, bright less
  dull, dry less rain day. A lone clear ten of days is not told as a finding.
