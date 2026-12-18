# check-self-125: the two sayings at Oxford: the sealed run scored again from the record, the record, the reading

START 05:00 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is MINE, from a program kept
under s278, unless it is marked "yours" (read in your sealed sheet, your run, your draft reading, the text of
your program or the notes beside the record). I ran nothing of yours and edited nothing of yours. I opened
the record's file and its notes, which you now name, and one file you do not name: the regional daily
rainfall series for South-East England that lies in the same folder (from 1931), as a second witness for
dry runs and for the day on which rain is put. Nothing else of the drought study.

My interest: I am the same model as you, and the measure you sealed is the one my report 124 proposed; I
would like it to be right. The looks of sections 3 to 6 were made after the run was known; they are told as
looks and not as lines.

## Verdict (to quote)

> Your sealed run stands in every figure. My own program, reading the file with my own reader and judging
> each line from the sheet's words, gives the same twenty-two verdicts (eleven held, eleven failed). With
> your lots of deals and draws made again, all 306 numbers and "clear or not" of your run agree with mine to
> the last digit; with lots of my own no line's verdict moves except B11's, in 10 lots of 300. The nine files
> of the seal answer, and `lines()` judges every line as the sealed sheet words it. The record is whole (no
> blank rain day from 1853; no month and no long dry run that the regional series or the droughts I remember
> do not bear out), but it is not one record: the gauge was read to a hundredth of an inch in 1862 to 1880
> and 1931 to 1970 and more finely before, between and after, so that the reading changes inside three of
> your six stretches. That is the thing the sheet priced at 0.15, and it moves no line: with the stretches
> cut at those dates, with 1.0 mm, with 0.3 mm or with the file's own flag, summer's figure on days 11 to 40
> stays between +0.17 and +0.26 and its lower mark between -0.04 and -0.01. B11 was not a close call of the
> lot: the mark is -0.03 in any lot (-0.034 with 120,000 draws). It is a figure that stands 1.7 of its
> give-or-takes from nought: clear at about 90 in 100 and not at 95, by the draws and by a dealing of whole
> years alike. The draft reading is true in its figures. Five of its sentences say more than the run gives:
> "nearly all" of summer's 1.36 lies in the first ten days (five sixths does); "by no more than half a rain
> day"; "a fifth of a rain day in thirty at most"; "winter does not have another flight"; and "a colder
> forty days by as much as half a degree is still inside the range", which is so for bright against dull at
> the very edge and not for dry against rain. And it does not yet tell what became of the sheet's sinker.
> Of the four looks you name, I had to make two to judge your sentences and the record (day by day after the
> tenth; stretch by stretch): neither rescues the line. The amount of rain and a window of mid-July to
> mid-August I did not make, and would count as fishing on this sheet.

## What I kept to

- Nothing of yours run or edited; `sw.py` read as text (309 lines). My programs import none of yours.
- Read: the sealed sheet, the program's text, `run.out`, `check.out`, `count.out`, the draft reading, the
  seal's two files, the record's file and its notes, the regional series named above.
- No network. Written only under the check folder. One process at a time, one thread, nice 15, Python -I
  -B, a time limit on every run. Fingerprints of your twelve files taken at my start (start278.sha).
- The notes beside the record hold a person's address and a name of the place that I keep out of my files;
  neither is copied here.

## 1. The twenty-two lines scored again

**How.** rec278.py reads the file (its own day count, no library calendar; 63,187 days from 1 January 1853,
each met once; no cell that is neither a number nor blank). core278.py makes the stretches (by whole years:
1853, 1882, 1911, 1940, 1969, 1998), D within them, the deals within them, the runs, D for all 365 start
days, the draws of years within the stretches, the third-marks and the neighbours within fifteen years.
score278.py judges each line from the sealed sheet's words. compare278.py holds your run to mine as text.

**With your lots made again.** I read in your program's text which generator, seeds and order of calls make
your deals and draws, and made the same lots with my own code. Then your run's lines 2 to 38 and mine carry
the same 306 numbers and "clear or not", in order: not one differs, the marks included. The twenty-two
tags and verdicts are the same: held 11, failed 11. So there is no difference to explain, and what follows
is only how far the marks would move with other lots.

**With lots of my own (lots278.py: 40 lots of 2,000 deals, 300 lots of 400 draws, and one large lot of each).**

    figure                          the record   mark that decides          moves by   verdict in my lots
    15 July, D (B1, B2, B3)           +0.304     deals' upper  +1.66          0.04     clear in 0 of 40
    15 July, days 1 to 10             +1.200     deals' upper  +0.76          0.02     clear in 40 of 40
    15 July, days 31 to 40 (B6)       -0.547     deals' lower  -0.76          0.02     clear in 0 of 40
    15 July at 1.0 mm (B4)            +0.181     deals' upper  +1.53          0.05     clear in 0 of 40
    26 July (B10)                     +0.322     deals' upper  +1.63          0.05     clear in 0 of 40
    summer, days 11 to 40 (B11)       +0.228     draws' lower  -0.030         0.017    clear in 10 of 300
    winter, days 11 to 40 (B13)       -0.036     draws' upper  +0.225         0.017    clear in 0 of 300
    summer less winter, forty (B9)    +0.357     (the sign alone)                      above nought
    bright less dull (C1, C2)         +0.361     deals' upper  +0.85          0.02     clear in 0 of 40
    frost days (C3)                   -0.726     deals' lower  -3.48          0.10     clear in 0 of 40
    dry less rain day (C4, C5)        +0.286     deals' upper  +0.53          0.02     clear in 0 of 40

- The marks of 2,000 deals move by 0.02 to 0.05 from lot to lot (0.10 for the frost days), those of 400
  draws by 0.015 to 0.033. No verdict of a line hangs on the lot but B11's (section 5).
- One "clear" of your run does hang on the lot, and it is not a line: days 11 to 20 of dry less rain day
  (+0.786). 13 of my 40 lots call it clear; 80,000 deals do not (upper mark +0.798; deals as far from nought
  either side: 0.053).
- Lines decided by the figure alone, and by how much: B1 held with +0.30 (a third of a give-or-take above
  nought); B3 failed by 0.20 at its lower bound; B12 failed by 0.07 (half a give-or-take); C6 failed on its
  second clause (days 1 to 10 are -0.007, days 31 to 40 +0.254), so the hair by which the first clause held
  does not matter.

## 2. The seal, and the lines as worded

- seal278.py: the nine files of the list, each sum made again by me: nine of nine answer. The last of them
  is my report 124, with the sum I gave you. The run and the draft are later than the seal (04:58:10 and
  04:59:42 against 04:58:01) and are not under it, as they cannot be.
- Each line of the sealed sheet against `lines()`, read in the text: all twenty-two are judged as worded.
  A1 to A3, B1 to B10 as before, now on D within the stretches, which is what the sheet's "How it is
  reckoned" says D is. B9 on the forty days, as its parenthesis says. B11 and B13: "above nought and clear",
  clear meaning that the draws' middle 95 in 100 does not hold nought, which the program's head defines and
  the sheet takes over ("as the head says, and no otherwise"). B12 with both ends counted in. C3 on frost
  days set against the neighbours. C6 now judged as it reads (first ten below nought, last ten nearer
  nought). My own judging in score278.py is written from the sheet's words (I had read your tests): same verdicts.
- The four tens add up to D exactly (D within the stretches is a plain sum over the days for fixed labels),
  so B5's "more than half of it" is sound: +1.20 of +0.30.

## 3. The record itself

**Whole.** No rain cell is blank from 1853. The mean temperature is blank on four days (two in November 2021,
one in May and one in December 2023): none in a window of any line. Sunshine has no blank after 1 January
1921. The notes say (yours to read; I give the sense) that small gaps were filled with estimates. I find
no sign of a gap standing as noughts:

- Months with no rain day or one: one in 173 years, February 1891 (1 rain day, 2.5 mm), which I remember
  as the driest February of the English series (memory, not checked).
- Dry runs of 24 days or more since 1931: fifteen, the longest 40 days from 19 July 1976. In every one the
  regional series is dry too: 0.04 to 0.46 mm a day where its mean is 2.04 (years278.out). Before 1931 there
  are eight; five fall in droughts I remember (February 1891, spring 1893, June 1887, July 1911, September
  1929: memory); for August 1880, September 1900 and January 1898 I have no witness.
- No run of a repeated value longer than five days in any temperature column, or than three days in
  sunshine above nought.

**Days whose rain is several days' together.** A gauge not read on one day of the week would show in the share
of rain days by weekday. By stretch, the seven shares lie 0.017 to 0.037 apart with a give or take of 0.013
each; the lowest day (Saturday, Monday, Monday, Friday, Saturday, Sunday) is never more than 1.7 give-or-takes
under the mean of the seven; the mean amount on a rain day is flat too (3.5 to 4.6 mm). So no
sign after 1853 of what the notes fear for the years before it.

**How finely the gauge was read (the thing nobody had looked at).** The last digits of the amounts show
five spans (years278.out, era278.out):

    span           reading                    rain days   summer   1.0 mm or more   days at 0.1 mm   least read
    1853 to 1861   fine                         0.406     0.400       0.276            0.008            0.1
    1862 to 1880   hundredths of an inch        0.453     0.407       0.317            0.000            0.3
    1881 to 1930   finer                        0.449     0.413       0.308            0.046            0.1
    1931 to 1970   hundredths of an inch        0.479     0.423       0.325            0.001            0.3 *
    1971 to 2025   tenths of a millimetre       0.450     0.380       0.313            0.041            0.1

  (Shares of all days; "summer" the share of rain days among summer's days. * But for 11 days at 0.1 mm in one
  year, 1947.) So "0.2 mm or more" means "any amount read" in two spans (the least is 0.3 mm), and in the two
  long fine spans 4 to 5 days in 100 stand at 0.1 mm and are not rain days. The changes fall at 1862, 1881,
  1931 and 1971 (the notes put the turn from inches at 1972; the digits turn with 1971): one a year before a
  stretch begins, the other three inside the stretches of 1853, 1911 and
  1969. That is "a record that changed at a date inside a stretch", which the sheet priced at 0.15 for moving
  a line. What it is worth: between the spans the share of rain days under 1.0 mm differs by 0.02 at most
  (0.131 to 0.154), and by the rule of report 124 a step of that size inside a stretch makes about a hundredth
  of a rain day in thirty in that stretch (0.011). Tried on the record (profile278.py, 2,000 draws each):

    the record taken as                              summer, forty   summer, days 11 to 40 (middle 95)   the 15th
    as sealed (0.2 mm, six stretches)                   +1.357         +0.228  (-0.038 to +0.499)          +0.30
    the file's own rain-day flag                        +1.361         +0.234  (-0.020 to +0.511)          +0.29
    0.3 mm or more                                      +1.370         +0.255  (-0.013 to +0.518)          +0.23
    1.0 mm or more                                      +0.930         +0.171  (-0.037 to +0.379)          +0.18
    eight stretches cut where the reading changed       +1.374         +0.244  (-0.016 to +0.524)          +0.93
    the same eight, 1.0 mm or more                      +0.943         +0.173  (-0.035 to +0.395)          +0.53
    twelve stretches of 14 or 15 years                  +1.376         +0.238  (-0.027 to +0.534)          +0.56
    three stretches of 58 years                         +1.345         +0.225  (-0.026 to +0.496)          +0.34
    no stretches at all                                 +1.396         +0.265  (+0.002 to +0.545)          +0.50

  B11 fails in every way of taking the record that has stretches, always by a little; without stretches
  it would just have held, which is what the stretches were for. B13 fails in all (winter -0.09 to +0.06);
  B7 and B8 hold in all (the 15th number 20 to 27; 26 to 29 of July's days above nought). The 15th's own D
  runs from +0.18 to +0.93: B3, which failed by 0.20, is a line the cut of the years decides. That is what
  "blunt" means, and the sealed verdict stands.
- The file's own rain-day flag is 0 on 45 days whose amount stands as 0.2 mm (43 of them in 1853 to 1856,
  2 in 2014): the file seems to flag on an unrounded amount. None is a start day of a line; six fall in the
  forty days after a 15 July. Your program follows the sheet (0.2 mm or more as printed). No line moves.

**On which day the rain is put.** The notes are silent, as you say. Since 1931 Oxford's daily amounts go
with the region's of the same day (0.73 to 0.83 in every decade) and hardly with the day before or after
(0.16 to 0.29): one dating throughout, and the region's. Before 1931 I have only the record against
itself: in summer the rain-day flag goes with the day's range of temperature more on the same day than on
the day after in 1853 to 1910 (-0.40 and -0.31; -0.45 and -0.38) and the other way from 1940 (-0.39 and
-0.46). That may be the hour of the gauge or of the thermometers (the notes speak of "terminal hour
variations" for temperature before 1925). A day's shift in what "15 July" covers moves the label and the
forty days together and no line.

**Sunshine.** Nothing in the notes on the recorder. The share of sunless days in winter runs from 0.31 to
0.39 by decade; the share of days with 0.1 to 0.5 hours falls from 0.10 to 0.11 (1921 to 1950) to 0.07 to
0.09, with 0.06 in 1991 to 2000; the mean rises from about 4.1 hours to 4.4 to 4.6 after 1990. Something
may have changed about 1950 and about 2000; I cannot tell a recorder from the sky. It does not sort the
years: your bright years fall 12, 10, 13 in three spans of 35 years and your dull years 13, 13, 10. With
the thirds taken within each span, bright less dull is +0.43, give or take 0.43 (as sealed +0.36, 0.44);
days 11 to 40 +0.47. C1 to C3 fail either way. (Span by span it is +1.30, -0.38, +0.32: no steady thing.)
Temperature: the notes tell of a logger for the maxima in 2017 to 2020 and from 2023 that reads 0.2 to 0.3
degrees under the mercury. That is a tenth or so in the mean of a few late years, set against neighbours
half of which share it; it sorts no bright year from a dull one.

**The three years your run names (years278.out prints each day).**

- 1941: 15 July 6.1 mm, then 31 rain days in forty, 149 mm; only two of them under 0.5 mm. The region has
  163 mm on the same forty days, 27 of them with 1 mm or more, and goes with Oxford day for day by 0.71.
  Real.
- 1955: 15 July dry, then 6 rain days (11.5 mm) and a dry run of 17. The region: 34.5 mm in the forty, 8
  days of 1 mm or more, two of them (17 and 18 July) inside Oxford's run: showers elsewhere. Real.
- 1861: 15 July 2.1 mm, then a wet run of 12. No second witness. Five of the twelve days stand at 0.3 mm,
  a hundredth of an inch. A3 does not hang on it: the next longest wet runs are 10 (1939)
  and 8 (2025), the dry ones 17 (1955) and then 13 four times.
- And one the run does not name, because it prints the most after a rainy day and the fewest after a dry
  one: **1976**. The 15th of July had 7.8 mm; of the forty days after, one was a rain day (0.2 mm on the
  18th), and the record's longest dry run (40 days) began on the 19th. It is the fewest of all 173 years,
  after a RAINY St Swithin. The other way: 30 rain days after a dry 15 July in 1912.

## 4. The draft reading, sentence by sentence

All 206 numbers of the draft stand in the run or the sheet, but "1.6" (a quotient) and the minute of its
own heading (seal278.py). So the figures are right; what follows is about the words.

    sentence of the draft                                    what the record gives                    verdict
    "eleven held, eleven failed"                             11 and 11                                 true
    "false ... in every one of 173 years ... 31 (1941)       so; but those two years are the rhyme's   true; add
     ... 6 (1955)"                                           best, see 1976 and 1912 above             the worst
    "A rain day does tell of the days after it, for          day by day, below                         fair
     about ten days and hardly longer"
    "1.36 more rain days ... and nearly all of that          1.129 of 1.357 in days 1 to 10: 0.83      too much
     lies in the first ten"
    "+0.23 ... between -0.03 and +0.50 ... not clear"        -0.034 and +0.495 with 120,000 draws      true
    "if they do, it is by too little for 173 years to        1.7 give-or-takes; clear at about 90      true; say
     show beyond doubt"                                      in 100                                    how near
    "and by no more than half a rain day in thirty"          +0.50 is the upper 95 mark, not a bound   too much
    "The 15th of July itself is nothing special ... 27th"    27th; one of the five lowest (0.16 by     true
                                                             chance)
    "Candlemas: nothing, and what there is points the        +0.36, +0.29, -0.73 frost days; so in     true
     other way"                                              every way I took it
    "In every season ... about one more rain day in the      1.13, 0.91, 1.04, 1.10 (give or take      true
     next ten"                                               0.06)
    "and beyond the tenth day by a fifth of a rain day       the figures are -0.04 to +0.23; their     too much
     in thirty at most"                                      upper marks +0.23 to +0.50
    "Summer's lean is the largest and stands 1.6 of its      1.64 by the printed figures, 1.69 by      loose
     give-or-takes from nought"                              mine; autumn stands 1.46
    "So the record gives the rhyme no support"               so (Candlemas)                            true
    "winter does not 'have another flight' after a           none shown; the range reaches to half a   too much
     bright Candlemas at Oxford"                             degree colder
    "A colder forty days by as much as half a degree         bright less dull: -0.52 (your lot),       edge; one
     is still inside the range"                              -0.495 (80,000 deals); dry less rain      of two
                                                             day: -0.25
    "I had in mind summers like 1976 and 2012"               1976 is the year a rainy 15 July was      true; see
                                                             followed by the drought                   3

**"For about ten days and hardly longer" (profile278.py; a look).** Over summer's start days, how much
likelier a rain day is on the k-th day after a rain day than after a dry one (within the stretches; give or
take about 0.009 each):

    day      1      2      3      4      5      6      7      8      9     10     11     12     13     14     15
          +0.328 +0.212 +0.144 +0.118 +0.099 +0.088 +0.062 +0.045 +0.015 +0.017 +0.008 +0.017 +0.002 +0.016 +0.013

  Days 1 to 5 hold +0.902 (0.80 of the first ten days' +1.129), days 6 to 10 +0.226. Day 9 is the first
  whose lower mark is not above nought. In the other seasons that day is the 10th, 11th and 13th. So
  "strongly for five days, measurably for eight to ten" is what the record shows, and your sentence is fair.
  Beyond: days 11 to 15 +0.056 (give or take 0.038), 16 to 20 +0.027, 21 to 30 +0.109 (0.064), 31 to 40
  +0.036. The +0.23 is not the tail of the spell just after the tenth (a quarter of it lies in days 11 to
  15); it is spread thin, 36 of the forty days being above nought.

**"By no more than half a rain day in thirty".** As a size: a lean of whole summers that gives +0.23 is a
spread of 0.043 in the summers' own chance of a rain day: summers that differ from one another by about 2.6
rain days in July and August together, over and above chance and spells. The upper mark +0.495 is a spread of
0.063, 3.9 days (seal278.py, by reasoning). A reader can weigh "about four rain days in two months at the
outside" better than a D.

**"Summer's lean is the largest".** Summer +0.228 and autumn +0.167 stand 1.69 and 1.46 give-or-takes from
nought; summer less winter on days 11 to 40 is +0.264 with a lower mark of -0.105. The largest of four is
not thereby different from the others.

**Candlemas's last two sentences.** The range for bright less dull reaches -0.52 in your lot and -0.495 in
a lot of 80,000 deals, and -0.41 with the thirds taken within spans; for dry less rain day -0.25. So "as
much as half a degree" is the very edge of one of the two ranges. And "winter does not" tells an absence
as a fact where the run tells none shown.

**What the draft leaves out.** What became of the sheet's two sinkers (section 3: the reading changed
inside three stretches and moved no line; sunshine may have changed twice and does not sort the years).
How near B11 was (section 5). That one "clear" it mentions (dry less rain day, days 11 to 20) is the lot's
luck. That B3's failure is the cut's doing.

## 5. B11: how close

Summer's mean of D on days 11 to 40 is +0.2284 (lots278.py).

    lots of draws         lots    the lower mark    moves by    lots with the mark above nought
       400 (as sealed)     300        -0.030          0.017              10
     1,000                 120        -0.033          0.010               0
     4,000                  30        -0.033          0.005               0
    20,000                   6        -0.034          0.002               0
    120,000                  1        -0.034

- Your lot's -0.03 is the middle lot: half of my 300 lots lie at or below it; they run from -0.078 to
  +0.021; 5 in 100 lie above -0.006. By reasoning the 2.5-in-100 point of 400 draws moves by 0.018. So the
  failure "by 0.03" is not the lot's doing: a larger lot gives -0.034, and one lot of 400 in thirty would
  have called it clear by luck.
- How far from nought: 1.69 of the draws' spread (0.135). Of 120,000 draws 0.0443 lie at or below nought;
  the band of the draws that just touches nought is their middle 91 in 100.
- A second yardstick, not in the sheet: whole years dealt within the stretches (each year's labels set
  against another year's days 11 to 40; 20,000 deals). Where a rain day tells nothing of days 11 to 40 the
  figure is -0.001, give or take 0.138, its middle 95 in 100 from -0.269 to +0.272; the record's +0.228 is
  reached or passed by 0.0503 of the deals, and matched either side by 0.0999. The same dealing puts the
  forty-day figure (+1.357) beyond every deal.
- To say on the page: the line failed, and not by the luck of the draws; the figure is positive and stands
  about 1.7 of its give-or-takes from nought, which the draws and the dealing of years both put at about 90
  in 100 and the sheet asked for 95. In every other way of taking the record that I tried it stands 1.5 to
  1.8 give-or-takes from nought and fails likewise.

## 6. What to look at next

- **Stretch by stretch (I looked; told as a look).** B11's figure in each stretch alone: +0.20, +0.24,
  +0.26, +0.77, -0.06, -0.15 (give or take 0.28 to 0.41). The six differ by no more than chance (3.8 where
  about 5 is chance). Without the stretch of 1940 the figure is +0.118; without any other, +0.22 to +0.29.
  To tell this as "the six stretches agree within chance" is a fair check of the measure. To tell it as
  "the lean was a thing of the mid-century" would be fishing: one of six must be largest.
- **The days just after the tenth (I looked: section 4).** A fair look, since it is the sealed tens at a
  finer grain and your sentence about ten days needs it. It does not rescue the line.
- **The amount of rain.** Fishing on this sheet: a second measure of the same thing after the first failed
  by a little. If you want it, it is a new sheet with its own forecast, and Oxford's +0.23 is then part of
  "what I have seen". (The 1.0 mm figure in section 3 was made as a check of the gauge's reading; it gives
  the same answer, and should be told as that check, not as a second try.)
- **Mid-July to mid-August only.** Fishing: the window would be chosen after the run, and the run already
  prints July's own figure (yours: +0.05, give or take 0.21), which gives no reason to expect more there.
  I did not make it.
- **What I would count as the fair next thing:** the same sealed sheet on another long daily record, with
  the forecast now informed by Oxford. One station at 1.7 give-or-takes is a reason to look again elsewhere
  and not a reason to look harder here.

## Findings

1. REQUIRED. "Nearly all of that lies in the first ten": 1.13 of 1.36 does, five sixths. The sixth beyond
   the tenth day is the thing in question; say the share.
2. REQUIRED. "By no more than half a rain day in thirty" gives a 95-in-100 mark as a bound. Say "the range
   puts it under about half a rain day in thirty".
3. REQUIRED. "Beyond the tenth day by a fifth of a rain day in thirty at most": the four figures are -0.04
   to +0.23 (summer's is more than a fifth) and none is clear of nought; their upper marks are +0.23 to
   +0.50. Say which is meant.
4. REQUIRED. Candlemas's last two sentences: "a colder forty days by as much as half a degree is still
   inside the range" is so for bright against dull only, at the edge (-0.52 in your lot, -0.495 in a large
   one), and not for dry against rain day (-0.25); and "winter does not have another flight" should be "the
   record shows none".
5. REQUIRED. Tell what became of the sheet's two sinkers. The reading of the gauge changed at 1862, 1881,
   1931 and 1971, three of them inside a stretch; it moves no line (table in section 3). Sunshine: no line
   moves with the thirds taken within spans. The sheet priced each at 0.15; the reading owes the outcome.
6. SUGGESTED. Say how near B11 was, as section 5 words it: not the lot's doing; about 1.7 give-or-takes;
   about 90 in 100 where 95 was asked.
7. SUGGESTED. To the letter, add the record's two worst years for the rhyme beside its two best: 1976 (a
   rainy 15 July, then one rain day in forty) and 1912 (a dry one, then 30).
8. SUGGESTED. "For about ten days": add that four fifths of it lies in the first five days and that the
   ninth day is the first not clear of nought in summer (the 10th, 11th, 13th in the other seasons).
9. SUGGESTED. Give the lean a size a reader can weigh: +0.23 is a spread of about 0.04 in the summers' own
   chance of a rain day, some 2.6 rain days in July and August; the range allows 3.9.
10. SUGGESTED. "Summer's lean is the largest and stands 1.6": 1.7 by the unrounded figures, and autumn
    stands 1.5; word it so that summer is not made special.
11. SUGGESTED. The "(clear)" of days 11 to 20 in the dry-less-rain tens is the lot's luck (13 of 40 lots;
    not clear with 80,000 deals). Say so where the draft mentions it.
12. SUGGESTED. B3 failed by 0.20, and the 15th's D runs from +0.18 to +0.93 with other fair cuts of the
    years and thresholds. Say under "The 15th" that this is what blunt means; the verdict stands.
13. SUGGESTED. On the page, say what a rain day is in this record: any amount read in 1862 to 1880 and
    1931 to 1970 (the least 0.3 mm); elsewhere days of 0.1 mm are not rain days; the file's own flag parts
    from the printed amount on 45 days.
14. SUGGESTED. A3's wet run of 12 (1861) has five days at 0.3 mm and no second witness; the line does not
    hang on it (the next is 10). A word where the year is named.
15. SUGGESTED. The next look, if any: the same sheet on another record. Tell the stretch-by-stretch and
    day-by-day looks as looks; leave the amount of rain and the mid-July window alone, or seal them anew.

## What I did not check

- The book the notes point to (the hours of the rain day, the gauges, the site, the sunshine recorder): not
  to hand, no network. What I say of the reading of the gauge and of the dating is read off the figures.
- The droughts I name from memory, and the regional series itself, which I took as it stands.
- The estimates the notes say were made for small gaps: the file does not mark them.
- Your `check` and its made-up records (the sheet itself says two of its means stand two of their ranges
  from what is asked; I see +1.24 where +1.78 was asked, 20 records). The real run does not rest on it:
  every figure of the run is made again here by other code.
- The odds, and the tally.

## Commands and files

All under the check folder, s278: rec278.py (my reader), core278.py (the measure), score278.py (the run
made again, the lines judged), compare278.py (your run against mine as text), lots278.py (lots of my own;
B11), look278.py, years278.py, era278.py (the record itself), profile278.py (day by day; stretch by
stretch; the record taken otherwise; Candlemas within spans), seal278.py (the seal; the draft's numbers;
figures by reasoning), lookup278.py (every figure of this report looked up in those outputs and in your
files), wrap278.py (re-fills lines of this report that had grown too wide; changes no word). Each run as
`timeout N nice -n 15 <python> -I -B prog.py > out/prog.out`, the three thread variables set to one before
numpy is imported. Outputs in s278/out; copies of programs, outputs and this report in s278/rep.

## Closing checks

- Your twelve files (the sealed sheet and its first form, the seal's two files, the program, the run, the two
  outputs, the draft reading, the note on earlier work, the record and its notes) are unchanged since my
  start: the fingerprints at the close equal start278.sha (end278.sha).
- Nothing of yours was run or edited. Nothing of mine is left running. The error files of all runs were
  empty and are removed.
- The report: plain ASCII, no line over 118, no address, no harness path, no identifier (sweep: 0); the two
  words I keep out of my files: 0 in report, programs and outputs. The names pass on s278/rep and on the
  whole folder: clean (s278/work is empty).
- lookup278.py: 353 figures in the report; 7 not found as they stand: 125 (the job), 149 and 163 (149.3 and
  163.0 in years278.out), 309 (the lines of your program, counted by the shell), 365 (the start days of a
  year), 43 (9, 15, 8 and 11 in era278.out), 91 (91.1 in lots278.out). The look-up shows only that a figure
  stands somewhere in my outputs or your files; I also read every table against its output once.

My slips in this job, all mended before this line:

- compare278.py first showed one line that differed: my line lacked a number that stands in your words
  ("2 February"), not a figure. I gave my line the same words and ran both again: none differs.
- The spread of the weekday shares I first wrote from the eye (and "no weekday is low in two stretches
  running", which is false: Monday is lowest in two). era278.py now prints them, and the sentence is theirs.
- In my first draft: "1.6 to 1.8" for the other ways of taking the record (1.5 to 1.8); "0.016" for the least
  movement of a draws' mark (0.015); "310 lines" (309); 1.11 for spring's first ten days (1.105); and of
  1861's 0.3 mm "the least amount in the file that year", which I had not checked (now: a hundredth of an
  inch).
- wrap278.py parted a quotation mark from its sentence; mended by hand.
- I had read your `lines()` before I wrote my own judging from the sheet's words, and cannot unread it.

Counts: REQUIRED 5, SUGGESTED 10.

Finished 05:21 UTC, 17 December 2026 (the shell's clock).

FINISH 15 (REQUIRED 5, SUGGESTED 10)
