# Check 135: the world's archive: the check there, and what it has for Leipzig

START 14:02 UTC, 17 December 2026 (the shell's clock).

As before, I carry the index of your notes, not their text.

Whose figures. Every figure below is MINE, from programs kept under s288 that read the tar themselves (and,
for the German side, from my own readings of jobs 132 and 134), unless it is marked "yours" (quoted, not made
again) or "yours made again" (I get the same). None of my programs imports anything of yours.

My interest. I wrote reports 132 to 134 and the page leans on them; I gain if they were right. I also gain,
as a checker, from finding something: the two leads below (Boston, Sacramento) are mine and unread by anyone.

## Verdict (to quote)

> The reader, the count and the run are right: from my own reading of the tar I get 1,495,010 rows, 1,042
> stations, 603 and 568, and my figures equal your saved ones cell by cell (1,388; 97.0 in 100; none at 0.86
> or less; Granada 1.46; 24 and 17 between; the seven lines as you ruled them). Leipzig in the archive is as
> you say: the same observations (apart from the year's round the two files run together at 0.998), at 1.25
> times the German file's figures until November 1863 and equal after. The archive's figures are not the
> German file's multiplied by anybody: four months in ten differ by more than rounding, 21 months are in the
> archive alone, and one German June is plainly wrong where the archive's is not. They are another working of
> the same readings, in Celsius; who turned them, and on what knowledge, the months do not say. Five things
> want mending. The months that differ otherwise are 68, not 56: the year 1830 is one of them. "No other
> record has anything like its fault" is more than the check bears: among the stretches it could not judge,
> Boston from 1751 to 1760 has, by itself, three quarters to four fifths of its later swing about the
> freezing point and stands 2.5 degrees lower, which is the look of another scale. Sacramento is not three
> single years but twenty (1856 to 1875) of a smaller swing, without the lower level. The fold's "none at
> 0.86" stands on three thousandths (Uccle, 0.863). And its list of what was not judged leaves out the
> largest part: 230 old stretches that the archive's flags take out, nine in ten of them records that stand
> twice and are flagged on both sides; with nothing left out, Maastricht 1851 to 1860 stands at 1.26.
> Granada is two places under one name, and the archive itself says which: from 1951 its months are
> another place's, and in the ten years I compared (1961 to 1970) they are those it also holds under Las
> Palmas de Gran Canaria. The seven tally rows are right.

## What I kept to

- No network. I wrote only under s288 and this report. One process at a time, nice 19, Python -I -B, the
  three thread variables at 1 before numpy, a time limit on every run. Nothing is left running.
- Nothing of yours was changed (see "Closing checks"). I read inside the tar; nothing was unpacked.
- Under your cache I opened the named draft only. I looked at the named picture. Your builder, run once
  with an output path of mine, gives the draft byte for byte.
- I opened one output of yours that you did not name, the saved figures of the run, to set mine beside
  them cell by cell. I did not open your cache of the archive.

## (a) The reader and the count

Your reader's columns are the read-me's: code 1 to 11, year 12 to 15, element 16 to 19, then twelve times
a value of five columns and three flags (measurement, quality, source), the first value in 20 to 24; in the
list of stations 13 to 20, 22 to 30, 32 to 37, 39 to 68. Mine, written from the read-me, gives:

    what                                                         mine         yours
    rows of monthly means (every row 115 long; none other)       1,495,010    1,495,010
    stations in the data file / in the list                      27,901       -
    years                                                        1701-2026    (you use to 2020)
    stations with an unflagged month up to 1880                  1,042        1,042
    old stations (84 unflagged months in an old stretch)         603          603
    of them with a swing of 3 degrees or more                    568          568
    values with a quality flag at the old stations               15,288       15,288
    two-letter codes among the 568                               48           48

Raw lines of my choosing beside my reader (in out/leip288.out and out/rec288.out): the older Leipzig's 1762
(three months wanting inside the year), Granada's 1871, Sacramento's 1871, and the first row up to 1880 that
carries a quality flag (a station in Algeria, May 1859, flag T). Each is read as it stands. Your three
printed lines read rightly too.

Two counts you do not print, which matter in (c): 1,109 stations have a value of any kind up to 1880 (67
have only flagged ones), and 658 would be old stations if flagged values were counted (55 more).

## (b) Leipzig in the archive beside the German file

**The table made again** (flagged values left out, as yours; the German side is the monthly mean of my
reading of the daily file, months with 25 days or more).

    block                    months   slope    same within 0.05   1.25 times within 0.10   yours
    1759 to 1773             157      1.253    3                  98                       the same
    1830 to 1839             120      1.262    4                  90                       8 for 4
    1840 to 1859             240      1.257    3                  198                      the same
    1860 to November 1863    47       1.248    2                  40                       the same
    December 1863 to 1881    169      0.999    139                5                        the same

- The 8 in your reading's table is the count within 0.10; within 0.05 it is 4. The page does not carry it.
- The middle of the archive's month less 1.25 times the German: +0.01, -0.01, -0.00, +0.01 (yours made
  again). Months both have to 1881: 789, of them 620 before December 1863.
- The record that begins in 1851: slopes 1.255 and 1.246 before December 1863, 1.000 after (yours made
  again).
- Whole years: the archive 8.34 (11 years of 1760 to 1772), 8.57 (32), 8.42 (18 of 1864 to 1900); the
  German file 6.67 (12 years), 6.85 (32), 8.43 (37). Yours made again; but the first and third pairs are
  of different years. On the years both have whole: 8.34 and 6.64 (the one over the other 1.256), 8.57
  and 6.85 (1.251), 8.42 and 8.41.

**The months that differ otherwise are 68, not 56.** Year by year, the middle of the archive less 1.25
times the German is between -0.04 and +0.17 in 48 years and beyond half a degree in six: 1809 (-1.49), 1810
(-1.60), 1811 (-1.57), 1825 (-1.37), 1826 (-1.54) and 1830 (-1.57; twelve months, none within 0.10). Your
block "1830 to 1839" hides 1830: without it, 1831 to 1839 has 108 months, slope 1.250, 90 within 0.10. In
the six years together the archive stands to the German file as 1.325 times it less 2.19, with 0.32 left
over (largest 0.70). That is more than a correction of a thermometer would leave, so your reading's "by the
look of it" is a guess the months do not carry; the page's "I do not know why" is right.

**Is it the same observations?** Yes, outside those six years. With each month taken less its own calendar
mean, and the 16 months more than a degree off left out, the two files' departures run together at 0.9988
(1759 to 1773, 156 months) and 0.9984 (1831 to November 1863, 391 months), with a slope of 1.253 both
times and 0.10 to 0.12 left over. Two observers in one town do not agree like that.

**Could the archive's figures be the German figures multiplied by somebody?** Not the German open-data
figures as they stand:

- Of the 552 months before December 1863 outside the six odd years, the archive equals 1.25 times the
  German month rounded to the tenth in 327 and is within 0.10 of it in 426. In 48 it is more than 0.25
  off, in 5 more than a degree.
- 21 months are in the archive and not in the German daily file at all (May 1821 to May 1822, November
  1822, three months of 1824, January and February of 1825 and of 1827); 3 are in the German file alone.
  So your reading's "no Leipzig ... 1812 to 1824 and 1827 to 1829" is not quite so.
- June 1856: the German file has 9.84, which turned is 12.30; the archive has 16.9; the other Junes of 1831
  to 1863, turned, lie between 14.3 and 20.6. The German file is the one that is wrong there.
- The archive's figures are whole tenths (638 of 641 before December 1863). I looked for the mark that a
  table in Reaumur tenths leaves when it is turned (no figure ending in 2 or 7): it is not there (102 of
  568 end so, where a fifth would be 114). So the table was turned from finer figures, or was never in
  tenths of Reaumur. One other old record has that mark (under a Polish code, 521 months, 6 ending so).

So the archive holds another working of the same readings, in Celsius: "as Reaumur degrees turned into
Celsius" is a fair description of the numbers. What the numbers cannot say is who turned them, when, or
whether from knowledge of the scale or from the look of the figures.

**The two source marks.** The key gives a mark, the set it comes from, and a name. Nothing else.

- The older record: 846 values before 1881, all under the mark the key names "ghcnsource" (sets: the
  databank and the archive's monthly set). "The archive's own older source" is your gloss; the key does
  not say older.
- The other record: 360 values before 1881, all under the mark the key names "germany" (set: the
  databank). The key does not say that this is the German weather service, or of what year.
- What the months add: before December 1863 that record is in whole tenths (155 of 155), equals the older
  record in 133 of 155 months and stands a tenth from it in 21 (every June of 1851 to 1863 among them),
  and where the older record and the German file part by more than 0.25 (13 months) it sides with the
  older record in 10 and with the German file in 1. So it, too, is not made from the German file as it
  stands.
- You may say: "the fault is in the German service's open-data files, daily and monthly, as fetched this
  month; two other copies of the record, under two source marks, hold these months in Celsius."
- You may not say that a German source "had them right when the databank was put together" as a fact about
  the German service, nor that the service's file was ever otherwise. Your reading's last section says so
  itself; the page's "the mark of a German source ... So the fault is ... as they stand today" leans the
  other way.

Neither record carries a quality flag before 1872. From 1872 both carry the flag for "the same twelve
months as another station" (516 values each): the archive has marked the twins itself, and the check
leaves both out, so that Leipzig has no figure for 1871 to 1880 under either code.

## (c) The check made again, and "no other record like it"

**Made again.** 568 looked at; 1,388 old stretches with a figure; 1,346 in the band (97.0 in 100); 1,245
within 0.95 to 1.05; none at 0.86 or less; Granada 1871 to 1880 1.458 against 34 partners; between, 24
below the band at 19 stations and 17 above at 16. My figures beside your saved ones: no cell with a figure
in one and not the other; the largest difference 4e-16. The seven lines: W1, W3, W4, W5 hold; W2, W6, W7
fail. The pilot's counts come out of my full run too (2,672; 99.0; 2 and 7; 0.55 and 1.23). Leipzig: 0.96
(14 partners), 1.00, 1.01, 1.00, 1.00; the other record 0.99 and 1.00.

The lowest figure is Uccle's 1801 to 1810: 0.863 against 40 partners. W2 failed by three thousandths.

**The 1,500 km.** With partners within 750 km: 1,263 figures, none at 0.86 or less, Granada 1.44. Within
3,000 km: 1,420, none, Granada 1.45. It does not turn on the distance.

**The swing of 3 degrees.** The 35 stations left out have 49 old stretches; 43 can be set against the
station's own years from 1901 on. A Reaumur filing would put the old mean at four fifths of the later one.
They stand between 0.91 and 1.06 of it (the lowest: -1.4 degrees on 17.2). Nothing there.

**The flagged values.** Of 253,311 values up to 1880 at the 1,109 stations, 27,193 carry a quality flag
(10.7 in 100): 26,159 of the kind "the same twelve months as another station", 766 and 113 of the two
kinds that compare with neighbours, 91 outliers, 64 others.

- The flags take 230 old stretches out of the check (stretches with 84 values or more of which fewer than
  84 are unflagged), 50 of them at old stations, and 55 stations altogether. In 212 of the 230 the
  commonest flag is the twins' one. Where a record stands twice, BOTH copies are flagged and both drop
  out: your sheet expected a twin pair to "tell nothing"; in fact it removes the record.
- One lost stretch is of another kind: Maastricht 1851 to 1860, 107 values, 26 flagged (21, 4 and 1 of the
  neighbour and outlier kinds), 81 left, three short of 84.
- The check with NOTHING left out: 658 stations, 622 looked at, 1,620 old stretches with a figure, 96.7 in
  100 in the band. At 0.86 or less: Uccle 1801 to 1810 (now just under the line, 43 partners) and
  Sacramento 1861 to 1870, 0.82 against 4 partners. At 1.16 or more: Granada, Maastricht 1851 to 1860 at
  1.26 against 114 partners, and Hollister 1871 to 1880 at 1.19 against 13.
- Of the 232 stretches that have a figure only so, seven are outside the band: those three, Sacramento
  1851 to 1860 (0.88), Santa Fe 1861 to 1870 under two codes (1.13, 1.12), Auckland 1861 to 1870 (1.12,
  three partners).
- Maastricht year by year against 108 to 118 partners: 1852 to 1856 have a slope of 1.30 to 1.40 and stand
  3.5 to 4.7 degrees too WARM (July 1852: 28.2, where its later Julys average 17.6); from 1858 its
  swing is the usual one. Not a scale of mine (too warm, and not through nought); the archive's own flags caught the
  summers.

So no four fifths was hidden behind the flags. But by the sheet's own words (a flagged value is left
out) three records beyond the lines never came to be looked at.

**Stretches without three partners; a region where the faulty are the many.** For both I used a look that
needs no partner: the twelve calendar means of the old stretch set on the same station's twelve from 1901
on (a Reaumur stretch: slope 0.8, through nought), each slope over the middle slope of its stretch,
because old thermometers swung wider nearly everywhere (the middle slope is 0.99 to 1.10 by stretch).

- It can be made for 1,390 of the 1,551 old stretches with 84 months or more (61 old stations have no such
  later part), 1,347 of them at stations of real swing. Within 0.92 to 1.08: 1,254. At 0.86 or less: 5.
- The known case, by the same look: the German file's Leipzig 1851 to 1860 on its own 1901 to 1930 has a
  slope of 0.84, stands at -0.7 at nought and 2.2 lower (and 1831 to 1840 the same); its sound 1864 to
  1873 has 1.04.
- By the two letters of the code (24 codes with 8 stretches or more), the middle of this figure lies
  between 0.98 and 1.02. No region stands low as a whole.
- Of the 114 stretches without a figure, 72 can be looked at so. They lie between 0.73 and 1.18.

**The lowest of all 1,347 is one of those 72: Boston, 1751 to 1760.**

    Boston by itself            months   slope on its later self   at nought   mean less later   July
    1743 to 1750                63       0.94                      -0.3        -1.0              22.9
    1751 to 1760                100      0.78                      -0.5        -2.8              17.4
    1761 to 1780                194      1.06                      -1.6        -0.9              23.0
    from 1901 on                                                                                 22.9

- Year by year (nine months or more): 1745 0.98; 1749 0.90; 1750 0.86; then 1751 to 1760 between 0.72 and
  0.82 in all nine years that can be reckoned, each 2.0 to 3.6 degrees low; 1761 1.06; 1762 and 1763 0.88
  and 0.87; from 1764 on 0.95 to 1.17 and about half a degree low.
- A July of 17.4 is not Boston's: the next two decades have 23.0, and four fifths of the later July is
  18.3. The line goes through nought (-0.5), so the swing is smaller about the freezing point, not about
  the year's mean, as it would be for a sheltered thermometer.
- Over the middle of its stretch the figure is 0.73; the next lowest of the 1,347 is 0.84.
- The archive's own flags touch six of its summer months (1758, 1759); the table counts them (100
  months; 94 without). The check had no partner for it at all before 1791 (the nearest other record
  with enough months in 1751 to 1760 is 5,587 km off), so it has no figure and no mark.
- I have read nothing about this record and name no cause. Something I half remember about the
  thermometers of that place and time I have not used.

**The marks below the band, year by year.** Your rule asks for a slope of 0.86 or less AND a level a degree
or more low. A cold station cannot meet the second half: at Andenes a Reaumur year would stand 0.8 low, at
Oslo 1.3. By slope first (flagged values counted, reference from 1901 on):

- Uccle 1795 to 1835: 41 years, 12 at 0.86 or less, the middle slope 0.87 to 1828 and about 0.96 after;
  the middle level -0.4, never a degree low with a low slope. A smaller swing for thirty years without
  the level: an old exposure, as you say.
- Andenes 1868 to 1885: 6 of 18 years at 0.86 or less; the middle level +0.3. Oslo 1816 to 1832: 3 of 17;
  -0.4. Nothing.
- Sacramento: see (e). Clarksville: one year, as you have it (1863: 0.81, -1.1).
- A sound record for comparison, the archive's Leipzig 1831 to 1863: 33 years between 0.90 and 1.11.

**Records with no later part.** 518 old stations have a figure; 488 have three or more later stretches, 11
have one or two, 19 none (yours made again). Your look at the 19 within 300 km I did not make again.

**The same record twice.** 13 pairs, all within 30 km (yours made again); none is one of fewer than five
partners of its twin. Their real effect is the one under "The flagged values".

**The planted faults: fairly drawn and fairly told, with one rider.** By a lot of my own from the same
1,054 stretches (those at 0.97 to 1.03):

    faulty years   the figure       at 0.86 or less   below the band   yours
    10             0.78 to 0.83     120               120              0.78 to 0.85; 120
    6              0.86 to 0.97     1                 93               0.87 to 0.97; 93
    4              0.90 to 1.00     0                 15               11

The rider: the lot is from the middle of the band. A whole faulty stretch planted in EVERY stretch of the
band (1,346) gives 0.74 to 0.88: 1,322 at 0.86 or less, 24 between 0.86 and 0.92, none left in the band.
So "could not have passed" is exact for the band, and "120 in 120" for the lot; a whole stretch could have
come to stand among the 24 marks below the band rather than under the line. The stretches before 1831
(273) and those with fewer than ten partners (77) do no worse: all below the band, 267 and 73 at 0.86 or
less.

## (d) Granada

"A record of two kinds" is right, and "seems to hold two different places under one name" is less than the
months bear, not more.

    by ten years    January        July           spread       source mark
    1866 to 1950    6.0 to 7.6     24.7 to 26.6   6.2 to 6.8   the older set's, throughout
    1951 to 2020    16.7 to 18.4   22.9 to 24.2   2.3 to 2.5   a European daily set's, throughout

- The change falls between 1948 and 1951, with the change of source mark; there are no months of 1901 to
  1920. Every January to 1948 is below 10.5 degrees (39 of them, the middle 6.8); every one from 1951 is
  above (62, the middle 17.5).
- From 1951 most of its values carry the flag "the same twelve months as another station". The other
  station is in the archive: in nine of the ten years 1961 to 1970 the months under Granada's code are, ten
  or more of twelve, those under Las Palmas de Gran Canaria (27.92 N, 15.39 W, 24 m).
- So the fold's "twelve monthly means from 1901 on run from 13.7 to 24.7" is a mixture of the two places.

## (e) Sacramento and Clarksville

Right to leave out of the story. But the fold tells Sacramento too small.

- Year by year (3 to 9 partners before 1871, 17 to 31 after): every one of the 19 years of 1856 to 1875
  that can be reckoned has a slope between 0.71 and 0.88; 1876 to 1880 have 0.91 to 0.97. So it is twenty
  years, ending in 1875, not three single ones.
- The level is about a degree low in those years (the middle -0.9) and stays so after (1876 to 1885: -0.3
  to -1.3). A Reaumur filing would stand 3.3 low. By itself, 1856 to 1875 has 0.89 of its later swing and
  stands at +1.0 at nought; 1876 to 1890 has 0.95 and 0.0. Not a scale: something else changed in 1876.
- Why the run saw only the last stretch: before 1871 Sacramento has fewer than three partners, because
  its few neighbours' early months are twins and flagged. Its own months are not flagged (one of 335).
  With nothing left out it has 0.88, 0.82 and 0.88 in its three old stretches.
- Clarksville 1863 is one year (0.81, -1.1; 1862 has 0.85 and no lower level). Rightly a line in the fold.

## (f) The page

Your builder gives the draft byte for byte.

    sentence                                                     held to my figures
    box: "nor did it among the old records of the ... archive"   true of the check; see finding 1
    box: "for the hundred years before ... one and a quarter"    holds for 552 of 620 months; 68 otherwise
    "the two are plainly the same observations"                  holds (0.998 apart from the year's round)
    "From December 1863 they agree"                              holds (139 of 169 within 0.05; 167 in 0.10)
    "block after block, back to 1759"                            holds, the six odd years apart
    "whoever put Leipzig into that archive took ... turned"      more than the months say: finding 6
    "passes my check in every stretch"                           holds (0.96 to 1.01)
    "8.6 degrees, where the German file has 6.9"                 holds (8.57, 6.85)
    "the mark of a German source ... from 1851 right"            the mark's name is "germany": finding 7
    "(In 56 months of 1809 to 1811 and 1825 to 1826 ...)"        68, with 1830: finding 2
    "568 stations in 48 countries and territories"               holds (48 two-letter codes)
    "no other record has anything like its fault"                more than the check bears: finding 1
    "of 1,388 ... none has less than 0.86"                       holds (the lowest 0.863)
    "caught 120 times in 120"                                    holds (mine: 120 of 120)
    "Granada's, which seems to hold two different places"        holds, and can be firm: finding 9
    list: "In the world's archive: the same months, in Celsius"  holds
    "another compiler's reading ... not the observers' own word" right, and the best wording on the page
    fold: the table's figures                                    hold; "1830 to 1839" hides 1830
    fold: "before 1881 the two are one record"                   312 months, 252 the same to 0.05
    fold: whole years                                            hold; on unlike years: finding 10
    fold: "there was none at 0.86"                               Uccle 0.863: finding 3
    fold: 97.0; one at 1.16; 24 and 17                           hold
    fold: planted faults                                         hold; finding 12
    fold: "four years ... Clarksville 1863; Sacramento ..."      too small for Sacramento: finding 4
    fold: Granada's figures                                      hold (yours); a mixture: finding 9
    fold: "Not judged: 114 ...; 19 ...; small swing; adjusted"   hold; the flags' 230 untold: finding 5

**The picture.** Archive across, German file up; 620 blue dots before December 1863, 169 orange after; the
two lines are the equal one and the four fifths through nought. That is what the months are. Three things
in the description for those who cannot see it:

- The dots that stand above the blue line are 68, not "a few dozen of 1809 to 1811 and 1825 to 1826": the
  twelve of 1830 are among them.
- They stand above it all along, by about a degree at the warm end and two at the cold end; in the picture
  they show as a second, fainter row from end to end. "At the cold end" is where they are easiest to see.
- One blue dot stands far below the line, alone (16.9 across, 9.8 up: June 1856). The description does
  not have it. A reader who sees it will ask.

The caption is right.

**Does the box say more than is shown?** Its first changed sentence, no. Its second, as read with the
story's "no other record has anything like its fault", yes: the check found none where it could judge.

**What could go from the story** (the fold carries each):

- "Is it the only one?", the paragraph on the monthly records (138 words): two sentences would do ("reach
  further back, and at more stations"; "Leipzig again, and again alone"). The 146, the level and the nine
  stretches are in the fold.
- "One record a fifth short", the paragraph that sets Oldenburg beside Bremen (151 words): the days (140
  and 190) and the sums (0.98 and 1.14) are in the fold; "days are missing, and the days that have rain
  read an eighth lower" carries it.
- "What the observer himself printed", the paragraph of counts (97 words): 37 of 41 and 240 of 255 are in
  the fold; one sentence ("his printed figures are the file's figures") carries it.
- "Is it the only one?", the paragraph on the eleven stretches without an answer (49 words): a clause.
- In the new section, the parenthesis on the months that differ otherwise: it is in the fold.

Together about 280 words.

## (g) The tally

Rows 414 to 420, ten fields each: world W1 0.60 held, W2 0.75 failed, W3 0.90 held, W4 0.65 held, W5 0.70
held, W6 0.30 failed, W7 0.25 failed. Prices as on the sheet, priced and ruled alike; outcomes as the run
and as mine; the counts quoted (2, 0, 1, 97.0, 0, 0, 0) are the run's. Nothing to mend. W2 and W5 would
have gone the other way had flagged values been counted; the sheet said they would not be, so they stand.

## Findings

1. REQUIRED. **"No other record has anything like its fault."** The check found none among the 1,388
   stretches it could judge. One it could not judge, Boston 1751 to 1760, has by itself the look of
   another scale (0.72 to 0.82 of its later swing year by year, through nought, 2 to 3.6 degrees low; the
   lowest of 1,347 stretches by a wide margin). Write "the check found no other", and name Boston among
   what it could not see, in the fold and in a clause of the story. If you look at it yourself first, the
   calendar means of 1751 to 1760 beside those of 1761 to 1780 are enough to see it.
2. REQUIRED. **The 56 months are 68.** The year 1830 differs otherwise too (story, the picture's
   description, the fold; and the fold's block "1830 to 1839, 120 months, 90 of them so" is 1831 to 1839,
   108 months, 90).
3. REQUIRED. **"There was none at 0.86."** Uccle 1801 to 1810 stands at 0.863, which is 0.86 to two
   places and is printed so in your after-look. Write "none at 0.86 or less; the lowest, Uccle 1801 to
   1810, at 0.863".
4. REQUIRED. **Sacramento in the fold.** Not three single years: 1856 to 1875, every year at 0.71 to 0.88,
   with a level about a degree low before and after alike. Say so, and that it is not a scale.
5. REQUIRED. **"Not judged" leaves out the flags.** 230 old stretches (55 stations wholly), 212 of them
   twins flagged on both sides, Leipzig's own 1871 to 1880 among them. With nothing left out there are
   1,620 figures and three more records beyond the lines (Maastricht 1851 to 1860, 1.26; Sacramento 1861
   to 1870, 0.82; Hollister 1871 to 1880, 1.19), none a four fifths. One sentence each.
6. SUGGESTED. **"Whoever put Leipzig into that archive took ... and turned them."** The months do not
   say who or when. "Somewhere on the way into that archive the old figures were taken for Reaumur
   degrees and turned into Celsius." You may add what the months do say: the archive's figures are not
   the German file's multiplied (327 of 552 to the rounding; 21 months in the archive alone).
7. SUGGESTED. **"The mark of a German source."** "The mark of a source that the databank lists as
   'germany'." And let "as they stand today" not hint that they once stood otherwise.
8. SUGGESTED. **The picture's description:** the dots above the line stand above it all along; and the
   lone dot of June 1856.
9. SUGGESTED. **Granada:** "holds two places under one name: Granada to 1948 and, from 1951, another
   place's months, which the archive also has under Las Palmas de Gran Canaria" (I compared 1961 to
   1970). In the fold, the two kinds apart instead of
   the means "from 1901 on".
10. SUGGESTED. **Whole years on the same years:** 8.34 and 6.64; 8.57 and 6.85; 8.42 and 8.41.
11. SUGGESTED. **Three small things in the reading and the fold:** "one record" is 252 of 312 months the
    same to 0.05 (the 312 is of the average); the reading's table has 8 where 4 belongs; the archive has
    21 months of 1821 to 1827 that the German file has not; and "a correction of the old thermometer, by
    the look of it" is a guess (0.32 left over).
12. SUGGESTED. **The planted faults:** add that over the whole band a faulty stretch comes to 0.74 to
    0.88, so that 24 in 1,346 would stand among the marks below the band and not under the line.
13. SUGGESTED. **The year-by-year rule** ("a degree or more low") cannot see a cold station. Say so, or
    ask for half of what a Reaumur filing would give there. By slope alone I found nothing at Uccle,
    Andenes or Oslo that has a level with it.
14. SUGGESTED. **The story could lose about 280 words** in the five places named under (f).

## What I did not check

- Your after-look's program (I read its output) and the plotting program beyond the lines that draw this
  picture; the builder's code (I ran it).
- Your look at the 19 stations without a later part against neighbours within 300 km.
- The archive's adjusted file; the fetch; the archive's version and date; the read-me's own truth.
- Any history of Boston, Sacramento, Maastricht, Uccle, Granada or Leipzig: I read none. The causes I
  name are none; the half-memories I have are not used.
- Whether the name the archive gives the twin of Granada is the right name for that place.
- The three places where the story was shortened, against the earlier draft; the mends after report 134,
  beyond seeing six of them in place.
- The page outside the passages you named, the other two pictures, the phone's view.

## My slips

- My first program for Leipzig counted flagged values too, so its last block has 217 months where yours
  has 169. I made the table again with them left out (last288.py); the figures above are those.
- On seeing Sacramento's low stretches appear when flags were counted I first took its own months for
  flagged. They are not (one of 335); its neighbours' are. Checked before anything was written.
- I expected the last digits of the archive's Leipzig to show a turned table. They do not; I say so above
  rather than leave the count out.
- My reader printed one raw line of its own choosing, not three: two of my three rules found no row. I
  chose the other three by hand in the next program.
- In report 134 I looked at the German monthly records' unjudged stretches by their yearly swing only. The
  look by calendar means, which found Boston here, I did not make there.

## Commands and files

All under s288; each run as `timeout N nice -n 19 <python> -I -B program > out/program.out`.

    rec288.py       my reader of the tar; the counts                 out/rec288.out
    audit288.py     the check made again; the lines; cell by cell    out/audit288.out
    leip288.py      Leipzig beside the German files; raw lines       out/leip288.out
    leip2_288.py    Leipzig year by year; the months that part       out/leip2_288.out
    digit288.py     the last digits                                  out/digit288.out
    look288.py      flags; the look without partners; twins          out/look288.out
    years288.py     year by year; Boston; Maastricht; Granada        out/years288.out
    extra288.py     Granada's twin; Sacramento; Boston; known case   out/extra288.out
    plant288.py     the planted faults by my own lot                 out/plant288.out
    last288.py      the table as yours; distances; by code           out/last288.out
    text288.py      the draft as numbered text (into work)           out/text288.out
    lookup288.py    every figure of this report looked up            out/lookup288.out

In work (not copied to rep): my reading of the archive, my figures, the text of the draft, the build.

## Closing checks

- Your files: the sixteen I fingerprinted at my start (sheet, two programs, four outputs, the reading, the
  read-me and the key, the draft, the page's source and builder, the picture and its program, the tally)
  have the same fingerprints at my end. The tar, your cache and the sheet's folder have the same sizes and
  times.
- Figures: 393 in this report above "Commands and files", each looked up in my outputs and the files
  named; 3 are not found as they stand: 135 (this report's number), 414 (a row's place in the tally) and
  280 (my rough sum of the words that could go).
- This report: no line wider than 118, plain ASCII, no address, harness path or identifier; the same sweep
  on my programs and outputs gives nothing. The read-me's addresses are copied nowhere.
- The copy for you (rep): my programs, outputs, fingerprints and this report; nothing of your text. The
  names pass on it is clean.
- Nothing of mine is running.

Counts: REQUIRED 5, SUGGESTED 9.

Finished 14:26 UTC, 17 December 2026 (the shell's clock).

FINISH 14 (REQUIRED 5, SUGGESTED 9)
