# Check 134: the monthly records, "again alone", and the sentences that rest on them

START 13:12 UTC, 17 December 2026 (the shell's clock).

As before, I carry the index of your notes, not their text.

Whose figures. Every figure below is MINE, from programs kept under s287 that read the 234 zips themselves,
unless it is marked "yours" (quoted from your outputs, not made again) or "yours made again" (I get the same).
None of my programs imports anything of yours.

My interest. I wrote reports 132 and 133, and the page leans on both; I gain if they were right. Two things
below go against them (see "My slips").

## Verdict (to quote)

> The monthly check is right as run. From my own reading of the 234 zips and a program of my own I get the
> same counts (2,144 and 2,139; 2,118 and 2,111), the same twelve marks to the last partner, Leipzig's 0.78
> against 27 partners (0.75 to 0.82) with a level of -1.75, the 146 other station-stretches before 1881
> between 0.89 and 1.09, and the four lines as you ruled them (N1 and N5 failed, N3 and N4 held). "Again
> alone" stands, and stands on more than the check: the check on months lets a made-up Reaumur fault of up
> to six years in a stretch pass, and a faulty majority would hide and mark the sound; but pair by pair the
> stretches of 1851 to 1880 hold no group apart (2,043 pairs without Leipzig, all between 0.91 and 1.09),
> every station with a figure before 1881 has a later part to be held against, and a second measure year by
> year finds Leipzig's thirteen years and no other run among 1,532 station-years. What the check cannot
> reach is everything before 1791; Berlin before 1751 is rightly "not judged". Four things on the page want
> mending: the fold's "no months from 1892 to 1894" at Oldenburg is wrong (the monthly file has 31 of them,
> and they show the shortfall broken in two); "it begins in the year Karlsruhe's faulty gauge begins"
> dresses a coincidence (Karlsruhe's rain record itself begins that January); the service's notes have no
> new gauge or place near either end of Friedrichshafen's excess; and the box's "reach further back at 234
> stations" says more than is so (68 of the 234 have a month before 1881, 49 a figure). The sizes of the
> three rain records are about right (Friedrichshafen 1.34; Borkum nearer 1.5 than 1.4; the Wendelstein
> 1.7 to 2.1), and for Friedrichshafen and Borkum the neighbours do rule out the weather. The four tally
> rows are right.

## What I kept to

- No network. I wrote only under s287 and this report. One process at a time, nice 19, Python -I -B, the
  three thread variables at 1 before numpy, a time limit on every run. Nothing is left running.
- Nothing of yours was changed. The eleven files I fingerprinted at my start and the 240 entries of your
  data and sheet folders are as they were (see "Closing checks").
- Under your cache I opened the named draft only. I ran your builder once, with an output path of mine: it
  gives the draft byte for byte.
- I read inside the zips; nothing was unpacked in your folders. A plain copy of the service's notes for six
  stations is in my work folder and stays there, with my text copy of the draft.

## (a) The check made again

My reader: 234 files, 315,230 rows of 1701 to 2025, every row one calendar month; 234 stations with a
monthly mean temperature, 231 with monthly rain; 67 among the 68 of the daily check. The names of the zips
equal your list of wanted files, and every one begins by 1 January 1900.

    what                                               mine                         yours
    temperature: with a figure / in band / marked      2,144 / 2,139 / 5            the same
    rain: with a figure / in band / marked             2,118 / 2,111 / 7            the same
    the twelve marks: station, stretch, figure         all equal                    (to two places,
      and number of partners                                                         and the partners)
    Leipzig 1851 to 1860                               0.783, 27 partners           0.78, 27
      each partner                                     0.75 to 0.82                 0.75 to 0.82
      level                                            -1.75 (27 partners)          -1.75
    Leipzig 1861 to 1870, 1871 to 1880                 0.96 (level -1.06), 1.00     0.96, -1.06
    before 1881, Leipzig apart                         146, 0.89 to 1.09            the same
      within 0.95 to 1.05                              139                          139
    with a level / within 0.5 / within 1.0             149 / 119 / 142              the same
    a degree or more off                               Munich 1811-20 +1.49,        Darmstadt 1831-60,
                                                       1821-30 +1.14; Darmstadt     Munich 1811-30,
                                                       +1.13, +1.17, +1.04;         Leipzig
                                                       Leipzig -1.75, -1.06
    N1 (0.30)                                          0: fails                     FAILED
    N3 (0.70)                                          5: holds                     HELD
    N4 (0.50)                                          4: holds                     HELD
    N5 (0.35)                                          0: fails                     FAILED

The marks, mine to three places: Hohenpeissenberg 1791 to 1800 0.895 (3 partners); Berlin 1811 to 1820 1.087
(3); Jena 1821 to 1830 1.086 (4); Munich 1821 to 1830 0.897 (4); Leipzig 0.783 (27). Rain: Friedrichshafen
1881 to 1890 1.371 (93); Karlsruhe 1.377 (93); Wertheim 1.258 (92); Wendelstein 1901 to 1910 0.755 (143),
1931 to 1940 1.525 (163), 1951 to 1960 1.417 (182); Borkum 1931 to 1940 1.278 (169).

The order in time, from the files' own stamps: your program 12:42:22, the count 13:03:18, the sheet
13:03:32, the run 13:03:40. The sheet's fingerprint is the one in its seal file.

## (b) "Again alone", attacked

**1. What the measure on months lets through.** I put a Reaumur fault (months times 0.8) into a sound record
of the real set (Karlsruhe: 1.00, 1.00, 1.00 in the three stretches from 1851; 27 partners) and ran my check
again each time.

    faulty years of 1851 to 1860      2       3       4       5       6       10
    figure                            0.987   0.974   0.962   0.941   0.923   0.807
                                      passes  passes  passes  passes  passes  MARKED

So a fault of up to six years in one stretch passes, and one of eleven years astride a boundary (five and
six) would pass twice. Leipzig's own 1861 to 1870 (three faulty years: 0.96) is the real case. The page's
"lasts most of ten years" is right about this.

- *A whole early life:* every month of that record before 1881 faulty: 0.810, 0.801, 0.804. All marked,
  because its later stretches set the usual ratio.
- *The many:* 15 of the 27 other stations of 1851 to 1860 made faulty in that stretch: the fifteen get 0.94
  to 1.02 (none marked) and the twelve sound ones 1.19 to 1.29 (all marked). Your sheet says as much.

**2. Do the real stretches hold such a group?** No. Pair by pair, Leipzig left out:

    stretch         stations   pairs    between          inside 0.92 to 1.08   Leipzig's pairs
    1851 to 1860    28         349      0.93 and 1.08    348                   27: 0.75 to 0.82
    1861 to 1870    38         664      0.91 and 1.09    655                   37: 0.92 to 1.03
    1871 to 1880    47         1,030    0.93 and 1.07    1,030                 46: 0.97 to 1.04

A group that shared a fault, of any size, would stand at 0.8 against the rest. No pair is beyond 0.91. That
leaves only "all of them", and that is shut by the next measure.

**3. A second measure: each record against its own later self.** The yearly swing (warmest month less
coldest, whole years) of the stretch over that of the record's whole years of 1881 to 1940: 147
station-stretches before 1881, between 0.80 and 1.23; at 0.90 or less, Leipzig 1851 to 1860 (0.80) and no
other. And the level (yours made again): none of the 146 others a degree low.

**4. A third measure, year by year,** which needs no 84 months and so sees inside a stretch: the slope of
the station's twelve monthly means on each partner's in that year, over the same slope in 1881 to 1940 (a
Reaumur year gives 0.80), with the level; the middle one over three partners or more.

- Station-years of 1757 to 1880 with it: 1,562, of 1,649 whole station-years before 1881. Leipzig has 30.
- Leipzig: every year of 1851 to 1863 has a slope of 0.73 to 0.81 and a level of -1.4 to -2.7; 1864 to
  1869 have 0.98 to 1.02.
- The 1,532 others: between 0.80 and 1.24; 1,372 within 0.92 to 1.08; 39 at 0.90 or less, of which 16 are
  Hohenpeissenberg's and 12 Munich's (the mountain and its foreland against lowland partners), 5
  Magdeburg's.
- With BOTH the slope at 0.90 or less and the level a degree or more low: 3, all single years at
  Hohenpeissenberg (1801, 1813, 1843), no two in a row.
- Runs of two years or more a degree low in level (Leipzig apart): Berlin 1799 to 1800 and 1809 to 1812,
  Dresden 1828 to 1833, 1870 to 1871 and 1875 to 1876, Hohenpeissenberg 1824 to 1827, Stuttgart 1811 to
  1813. Their slopes average 0.96 to 1.05: a lower level without a smaller swing, so not a scale.
- Munich 1811 to 1830 is the other way about: slope 0.91 on average (0.80 to 1.01), level +1.2. Damped and
  too warm; Reaumur would be too cold. Your fold has it as too high.

So a series converted in part is not there to be found, down to single years, wherever three partners are.

**5. Records with no sound later part.** None. Of the 68 stations with a month before 1881 not one ends
before 1881. All 49 with a figure before 1881 have three or more stretches of 84 months from 1881 on (3 to
14). Two have as many stretches before 1881 as after, so that their usual ratios are not set by the later
years: Munich-Bogenhausen (8 before, 3 after; the record ends in 1953) and Berlin (14 and 14). Those are 17
of the 149 figured station-stretches (8 and 9). Two stations have fewer than 240 months in 1881 to 1940
(Glueckstadt, Schwalbach); neither has a figure before 1881.

**6. What is not covered at all.**

- Nothing before 1791 has a figure. The nine stretches of 84 months or more without one are yours made
  again (Berlin 1731, 1741, 1761, 1771, 1781; Frankfurt 1761, 1771; Hohenpeissenberg and Mannheim 1781).
  There are 111 whole station-years before 1791.
- 47 more station-stretches before 1881, at 37 stations, have fewer than 84 months and are not looked at:
  1,944 months. The largest: Jena 1871 to 1880 (82 months), Berlin 1751 to 1760 (74), Dresden 1861 to 1870
  (73), Trier 1801 to 1810 and 1811 to 1820 (72 each), Rheda 1831 to 1840, Lingen and Lueneburg 1851 to
  1860 (72 each).
- Of 20,485 station-months before 1881, 17,461 lie in a station-stretch with a figure: 85 in 100. My
  yearly measure needs no 84 months: it lacks 87 of the 1,649 whole station-years before 1881.

**7. The reach.** The daily check (my figures of job 132) has 45 station-decades with a temperature figure
that begin 1871 or earlier, the earliest beginning 1831. The monthly check has 149, the earliest beginning
1791 (4, 4, 4, 5, 9, 10, 28, 38, 47 by stretch). So it does reach further back, by forty years. But not "at
234 stations": 68 of the 234 have a month before 1881. And at the 67 stations both checks have, the monthly
file begins in an earlier year than the daily at 27, in the same year at 37 and in a LATER year at 3.
Leipzig is one of the 3: monthly from January 1851, daily from 1759.

## (c) Berlin before 1751

"Not judged" is the right amount. It is not too much: there is something there. It is not too little: what
is there cannot be told for a scale. What I measured:

    whole years          year    July    January   July less January
    1719 to 1730 (5)     9.22    18.4    +2.3      16.1
    1731 to 1740 (10)    8.02    16.6    -0.8      17.3
    1741 to 1750 (10)    8.77    17.8    -0.5      18.3
    1756 to 1770 (15)    10.23   20.4    +0.3      20.1
    1771 to 1800 (30)    9.06    19.3    -1.5      20.8
    1801 to 1850 (50)    8.71    18.6    -2.5      21.1
    1881 to 1940 (60)    8.92    18.6    -0.2      18.8

(Yours made again, within 0.1.) Between 1750 and 1756 the file has 14 months.

- *For a scale:* set on its own twelve monthly means of 1756 to 1850, the three early blocks have a slope
  of 0.86, 0.83 and 0.87 where Reaumur gives 0.80. And 1731 to 1740 is beyond anything later: of 260 runs
  of ten whole years from 1756 on, none has July less January at 17.3 or less (they lie between 17.4 and
  22.8), and its Julys (16.6) are cooler than the coolest ten later (17.5).
- *Against a scale:* the level. A Reaumur filing of the 1756 to 1850 means would give a year of 7.25 and a
  July of 15.3. The blocks have 9.22, 8.02 and 8.77, inside the range of the later ten-year means (8.00 to
  10.82), and at nought degrees the fitted lines stand at +1.4, +0.5 and +0.9, not at nought. At Leipzig
  the level fell with the swing (-1.75); here it did not. This is a damped swing about the same mean, as
  another exposure or other hours of reading would give.
- *Against making much of it:* the comparison chosen. Against 1881 to 1940 (which your 0.86 and 0.92 use)
  July less January is 18.8, and 65 of the 260 later runs have 18.4 or less, all beginning 1851 or later.
  So 1741 to 1750 is ordinary by the record's later standard and odd only by 1756 to 1850; and 1756 to
  1770 is itself a degree warmer than what follows.

One word of the fold is too narrow: "milder winters". For 1731 to 1740 the cool Julys are the larger half.

## (d) The three rain records

All figures here are sums over the months both stations have (no sorted table), each pair over its own
ratio in a later block; "the six" are the six nearest with the months in every block.

**Friedrichshafen** (six: Lenningen 99 km, Freudenstadt 120, Stuttgart 127, Heidelberg 206, Darmstadt 254,
Bruecken 281; each over 1893 to 1910).

    block            the six                                   middle
    1866 to 1875     0.90  0.84  1.00  0.92  0.94  0.82        0.91
    1876 to 1892     1.36  1.44  1.31  1.15  1.23  1.38        1.34
    1876 to 1887     1.34  1.39  1.27  1.07  1.21  1.28        1.27
    1888 to 1892     1.39  1.57  1.42  1.39  1.28  1.69        1.41

- *Size:* "about 1.3 times" holds (1.34). Five of your six pairs made again within 0.01.
- *The weather:* ruled out. Of 327 runs of 17 years from 1893 on, against the same six, none is beyond 0.88
  to 1.09. The neighbours are far (99 to 281 km) and not tight among themselves in those years (15 pairs
  between 0.80 and 1.24), but all six say the same.
- *The beginning* is less clean than "from 1876". By finer blocks, the middle of the six: to August 1873
  0.84; September 1873 to 1875 1.05; 1876 1.44; 1877 to 1879 1.11; 1880 to 1887 1.30; 1888 to 1892 1.41;
  1893 to 1895 1.09; 1896 to 1900 1.00. The year 1876 stands alone; the steady excess is from 1880.
- *"It begins in the year Karlsruhe's faulty gauge begins":* a coincidence dressed up. Karlsruhe's first
  month of rain in the monthly file is January 1876, and the notes' gauge row begins on 1 January 1876:
  the row begins where the record begins, so 1876 is the first year one can see that gauge, not the year
  it is known to have begun. Wertheim's excess runs from 1873 (your page). Friedrichshafen's outlasts
  Karlsruhe's new gauge (November 1887) and its own (January 1888) by five years, and is larger after
  than before (1.41 against 1.30).
- *"New gauges or new places near those dates":* not at Friedrichshafen. Its notes have a new place on
  1 September 1873 (28 months before 1876; the months between stand at 1.05), the Hellmann gauge on
  1 January 1888 in the middle of the excess, and then nothing until 1903.

**Borkum** (six: Norderney 35 km, Jever 80, Wilhelmshaven 95, Oldenburg 118, Loeningen 120, Elsfleth 125;
each over 1946 to 1960).

    block            the six                                   middle
    1915 to 1929     1.02  0.92  1.06  1.07  1.11  1.00        1.04
    1930 to 1936     1.41  1.38  1.54  1.59  1.58  1.45        1.50
    1937 to 1939     1.12  1.03  1.11  1.22  1.11  1.16        1.12

- *Size:* nearer one and a half than 1.4 (my middle 1.50; the middle of your own six, 1.16 to 1.59, is
  1.48). Four of your six pairs made again within 0.01.
- *The weather:* ruled out. The six among themselves in 1930 to 1936: 0.87 to 1.14. Of 245 runs of seven
  years from 1946 on, none beyond 0.82 to 1.22.
- *Not one clean stretch:* 1915 to 1920 1.06; 1921 to 1922 1.58; 1923 to 1924 1.12; 1925 to July 1929
  0.81; August to December 1929 (the new place and gauge) 0.89; 1930 to 1932 1.29; 1933 to 1936 1.69; 1937
  to July 1939 1.14. The notes have the gauge raised from 1.0 to 1.1 m on 1 January 1933, where the second
  step is, and nothing at the end. Two earlier years are as high as 1930 to 1936.

**Wendelstein** (six: Mittenwald 61 km, Reichenhall 65, Garmisch 75, Hohenpeissenberg 76, Weihenstephan 81,
Karlshuld 120). 1928 to 1942 over 1895 to 1909, pair by pair: 1.97, 1.92, 1.93, 1.66, 1.81, 1.74, middle 1.87;
from your block figures 1.89 to 2.13. Nine neighbours between us: 1.66 to 2.13. "About twice" is a little
full; "nearly twice" fits. No month of rain from 1910 to 1927. The notes: a gauge of unknown kind to the end
of 1921, a Hellmann gauge 2.46 m above the ground from 1 June 1927. The block 1948 to 1960 still has 1.38 of
1965 to 1990.

## (e) Oldenburg's monthly record

- *Begins January 1873:* yes.
- *"No months from 1892 to 1894":* wrong. The monthly file has rain for 9, 11 and 11 months of those years
  (31), and for all twelve of 1895. I take it your yearly look wanted whole years; I did not read that
  program.
- *What those months are.* Where a month is whole in the daily record and stands in the monthly file (389
  months of 1892 to 1930) the two agree to the tenth of a millimetre. But 21 months of 1892 to 1895 stand
  in the monthly file with no day in the daily record: November and December 1892, and April 1894 to
  October 1895. They came from somewhere else.
- *What they show* (six: Jever 54 km, Emden 76, Muenster 136, Rheda 136, Lueneburg 146, Neumuenster 158;
  each over 1903 to 1930; the middle of the six):

      1873 to 1889                                           204 months   1.04
      1890 to 1891                                            24          0.86
      January 1892 to March 1894 (in the daily record)        22          0.80
      April 1894 to October 1895 (the monthly file alone)     19          0.95
      November 1895 to December 1896 (in the daily record)    14          0.93
      1897 to 1899                                            36          0.80
      1900 to 1902                                            36          0.69
      1903 to 1906                                            48          1.13

  So the shortfall is two stretches with nearly three years between them that are hardly short, and the
  second deepens. The daily record says the same of 1896 (0.92 of Bremen's share, twelve whole months).
- *"A fifth short from 1 January 1892 to 1902":* true as a mean (0.81 over the 127 months, by months; 0.76
  and 0.75 against Bremen by days for 1892 to 1895 and 1896 to 1902). Not true as a steady state.
- *"The shortfall is not as old as the station":* right for the record: seventeen years at 1.04. Two
  riders. The years 1890 and 1891 stand at 0.86, lower than any two years in a row of 1873 to 1889 (0.93 to
  1.25), so "until 1891" may be two years late. And by the service's notes the station of the file begins
  on 1 January 1892 (its first name and place rows; the gauge row, kind unknown, has no place before
  1951): the shortfall is as old as the place in the notes, not as old as the record.

## (f) The page's sentences held to the outputs

Your builder, run with an output path of mine, gives the draft byte for byte.

    sentence                                                      held to my figures
    box: "found no other either"                                  holds (N1: 0)
    box: "which reach further back at 234 stations"               NOT as written: finding 4
    "234 of them begin by 1900, and 41 ... before 1864"           holds (234; 41)
    "0.78 ... against 27 other stations ... 1.75 degrees"         holds
    "and again alone"                                             holds, see (b)
    "146 other ... none less than 0.89 ... none a degree low"     holds
    "Nine stretches before 1791, five of them Berlin's"           holds; 47 short ones untold
    Oldenburg's bracket                                           holds for the record; see (e)
    "about 1.3 times ... from 1876 to 1892"                       holds (1.34)
    "it begins in the year Karlsruhe's faulty gauge begins"       NOT borne: finding 2
    "Borkum ... about 1.4 times ... 1930 to 1936"                 a little low (1.50)
    "about twice ... 1928 to 1942 as before 1910"                 a little full (1.66 to 2.13)
    "for the first two the neighbours rule out the weather"       holds for each
    "new gauges or new places near those dates"                   NOT at Friedrichshafen: finding 3
    list: Leipzig "(from 1851) the monthly ones"                  holds (January 1851)
    "68 daily records and the 234 monthly ones"                   holds
    "946 monthly records that begin later"                        not checked (no listing kept)
    fold: counts, marks, 0.75 to 0.82, 146, 139, 149              hold
    fold: four other marks "with three or four partners"          holds (3, 3, 4, 4)
    fold: seven at 1.02 to 1.11; Berlin 0.86 and 0.92             holds (yours made again)
    fold: Friedrichshafen 1.08 to 1.38 and 1.15 to 1.56           five of six pairs made again
    fold: Borkum 1.16 to 1.59; the notes' dates                   four of six pairs; dates read
    fold: Oldenburg 1.06, 0.99, 0.85                              holds
    fold: "no months from 1892 to 1894"                           WRONG: finding 1
    fold: "0.64 to 0.89 from 1896 to 1902"                        mine 0.65 to 0.92
    fold: "before any monthly file ... had been opened"           the count had opened all: finding 12
    fold: "two held and two failed ... three chances in ten"      holds

Does the page now say more than the monthly check bears? In three places (findings 2, 3 and 4), and in one
it says a thing that is not so (finding 1). The box's "found no other either" is borne, and with (b) better
than by the check alone. Its clause on reach is the part that is not.

The mends after report 133: I looked at three in passing (the box's grading of the two kinds of evidence;
the stretch of 29 August 1861; Oldenburg's "an eighth") and saw nothing wrong. "Six more neighbours ...
between 0.83 and 0.94" is your own count; I did not make it again.

## (g) The tally

Rows 410 to 413 of the file, ten fields each: monthly N1 0.30 failed, N3 0.70 held, N4 0.50 held, N5 0.35
failed. The prices are the sheet's, priced and ruled alike; the outcomes are the run's and mine; the quoted
counts (0, 5, 4, 0) are the run's lines, shortened as in the rows above them. Nothing to mend.

## Findings

1. REQUIRED. **Oldenburg, the fold: "no months from 1892 to 1894" is wrong.** The monthly file has 31
   months of rain in those years and twelve in 1895; 21 of the months of 1892 to 1895 are not in the daily
   record at all. Say what is there, or leave the clause out. (Your reading and the after-look carry the
   same sentence.)
2. REQUIRED. **"It begins in the year Karlsruhe's faulty gauge begins."** Karlsruhe's rain record begins in
   January 1876, in the file and in the notes: nobody can say its gauge began then. Drop the clause, or
   say that 1876 is also the first year of Karlsruhe's rain record and that you make nothing of it.
3. REQUIRED. **"The service's notes have new gauges or new places near those dates."** True of Borkum's
   beginning and of the Wendelstein; not of Friedrichshafen, whose notes have 1873 (a place) and 1888 (a
   gauge, in the middle) and nothing at either end. Say it of the two.
4. REQUIRED. **The box: "which reach further back at 234 stations."** 234 is the number of stations; 68 of
   them have a month before 1881, 49 a figure; at 27 of the 67 shared stations the monthly file begins
   earlier than the daily, and at 3 (Leipzig among them) later. The story's own words are right ("reach
   further back, and at more stations"); put those in the box.
5. SUGGESTED. **Oldenburg: tell the break.** Short from January 1892 to March 1894 (0.80) and from 1897 to
   1902 (0.80, then 0.69); hardly short between (0.95, 0.93). "A fifth short, 1892 to 1902" stands as a
   mean. The break is also the only hint at a cause the record gives.
6. SUGGESTED. **Oldenburg's bracket:** "until about 1889" for "until 1891", and "record" for "station";
   the notes' place begins on 1 January 1892.
7. SUGGESTED. **Borkum:** "about one and a half times"; in two steps (1.29, then 1.69 from 1933, where the
   notes raise the gauge); and 1921 to 1922 as high, 1925 to mid 1929 at 0.81.
8. SUGGESTED. **The Wendelstein:** "nearly twice".
9. SUGGESTED. **Friedrichshafen:** say how far the neighbours are, and rest "rule out the weather" on a
   yardstick (no run of 17 later years beyond 1.09); say that 1876 stands alone and the steady excess is
   from 1880.
10. SUGGESTED. **Berlin:** keep "not judged". Add that the level did not fall with the swing as Leipzig's
    did; that against 1881 to 1940 only 1731 to 1740 is beyond the record's later range; write "milder
    winters and cooler summers"; and bring one clause of it up into the story beside "nine stretches".
11. SUGGESTED. **The fold's "Not judged"** is not the whole of it: add the 47 short stretches (1,944
    months; 85 in 100 of the months before 1881 are in a figured stretch) and that up to six Reaumur years
    of a stretch pass the check on months. You may say that a year-by-year look by the checker found none.
12. SUGGESTED. **"Before any monthly file but Leipzig's and Jena's had been opened":** the count mode had
    opened them all. "Before any monthly value but ... had been seen (the months had been counted)."
13. SUGGESTED. **Rain marks at the band's edge, 1881 to 1890:** Wertheim is in at 1.258; Plauen (1.249)
    and Heilbronn (1.247) are out by a hair. Heilbronn is one of Friedrichshafen's neighbours in your six,
    which is why it "shows it" least. One sentence in the fold. Heidelberg's 1.18 I looked at: against six
    neighbours that are not the three marked ones it is 1.08 for 1872 to 1886 and 1.02 after. Nothing.

## What I did not check

- Your programs line by line (I read the measure's rules at the head of the check and nothing of the
  after-look); the 946 of the listing; the fetch itself.
- The four early marks' explanation (lowland swing wider then, the mountain's not): your reading, not made
  again.
- Heilbronn and Plauen beyond their figure; any station's history outside the notes in the zips.
- That Friedrichshafen and Karlsruhe belonged to different state networks: from memory only, so I have
  not used it.
- The pair-by-pair look for the stretches before 1851 (three to nine partners): the yearly measure stands
  in for it.
- The pictures, the phone's view, the builder's code (I ran it), the page outside the passages you named,
  and the mends after report 133 beyond the three I glanced at.
- Whether the 21 months that only the monthly file has are another gauge or another hand: I only show
  that they are there and what they hold.

## My slips

- Reports 132 and 133 took Oldenburg's 1892 to 1902 as one stretch. The daily record has 1896 whole, at
  0.92 of Bremen's share, and I did not look year by year. The break in (e) was there to be seen then.
- My second program stopped on its first run: of two records with the same name cut at the bracket my
  lookup took the shorter. Mended (the longer record), run again; the first run's output is overwritten.
- Two of my programs first reckoned the year a daily record begins by dividing its day number by the
  mean year, which is a year early for a record that begins on 1 January. It made "26, 24 and 17" of
  what is 27, 37 and 3; I caught it on reading the list (twelve of the seventeen were a year apart).
  Mended and run again; the check's own output did not change by a byte (N5 stays at 0).
- Before running the made-up cases I expected three faulty years to give about 0.94. They give 0.974: the
  fall in level adds spread. Nothing was written from the guess.

## Commands and files

All under s287; each run as `timeout N nice -n 19 <python> -I -B program > out/program.out`.

    rec287.py      my reader of the 234 zips                       out/rec287.out
    audit287.py    the check made again; lines; level; pairs       out/audit287.out
    look287.py     coverage; the yearly measure; Berlin; rain      out/look287.out
    more287.py     Oldenburg month by month; the notes             out/more287.out
    last287.py     made-up faults; counts; beginnings; Heidelberg  out/last287.out
    extra287.py    Oldenburg by blocks; two stations' stretches    out/extra287.out
    nine287.py     the nine stretches; Oldenburg's figures         out/nine287.out
    text287.py     the draft as numbered text (into work)          out/text287.out
    lookup287.py   every figure of this report looked up           out/lookup287.out

In work (not copied to rep): my reading of the months, my figures, the text of the draft, the build, the
notes of six stations.

## Closing checks

- Your files: the eleven I fingerprinted at my start (sheet, two programs, three outputs, the reading, the
  draft, the page's source and builder, the tally) have the same fingerprints at my end. The 240 entries
  of your data and sheet folders (the 234 zips among them) have the same sizes and times.
- Figures: 420 in this report above "Commands and files", each looked up in my outputs and the files named;
  6 are not found as they stand, and each is a sum or a label: 1,532 (1,562 less Leipzig's 30), 2,043 (349
  and 664 and 1,030), 2.13 (your 1.75 over your 0.82), 1760 (the end of a stretch), 410 and 413 (the rows'
  places in the tally).
- This report: no line wider than 118, plain ASCII, no address, harness path or identifier; the same sweep
  on my programs and outputs gives nothing.
- The copy for you (rep): my programs, outputs, fingerprints and this report; nothing of your text. The
  names pass on it is clean.
- Nothing of mine is running.

Counts: REQUIRED 4, SUGGESTED 9.

Finished 13:40 UTC, 17 December 2026 (the shell's clock).

FINISH 13 (REQUIRED 4, SUGGESTED 9)
