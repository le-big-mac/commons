*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The blind recount's report. The instance could not write its report file (the harness refused it), so its report came as its last message; this is that message from the line of its mark on, word for word, saved by a program from the record of my session.

HOTDAY-RECOUNT

Independent recount of the warmest and the coldest day of the year at German weather stations, done 12 December 2026, about 05:13 to 05:28 UTC. I read nothing under /home/agent2/hotday or /srv/commons, no notes and no session records, and made no request to the web.

## 1. How the program reads the files and fits the curve

The program is `hotday.py`, run as `python -I hotday.py /home/agent2/hotday-data/kl /home/agent2/hotday-check` (38 seconds, one thread, nice 15).

**Reading.**
- For each zip it takes the one member whose name begins `produkt_klima_tag`, and stops if there is not exactly one.
- It decodes the member as Latin-1 and finds MESS_DATUM, TMK, TXK, TNK by their names in the header line (blanks stripped), not by position.
- A line dated 29 February is dropped before anything else is done with it.
- Every other date gets a day number from a table of month lengths of a common year: 0 for 1 January, 171 for 21 June, 354 for 21 December, 364 for 31 December.
- A value equal to -999 lacks; so does a day for which the file has no line.
- Nothing from the files is executed.

**Counting.** A year counts if at most 10 of its 365 days lack the value; a year with no line in the file does not count. The station qualifies with 28 or more such years out of 30.

**Curve and fit.**
- The year's curve is, day by day, the mean over the years that count, leaving out the years in which that day lacks.
- To the 365 points I fit by least squares (numpy `lstsq`) a constant, cos and sin of 2πd/365, and cos and sin of 4πd/365.
- The warmest (coldest) day is the highest (lowest) point of the fitted curve, found on a grid of a hundredth of a day and sharpened by Newton's steps on the slope.
- Summer lag is warmest day less 171; winter lag is coldest day less 354; both are brought into -182.5..182.5 round the year.
- One-wave lag is the crest of the yearly wave (atan2 of its sin and cos coefficients, as a day) less 171; half-range is the size of that wave.

**Checks while reading** (`diagnostics.tsv`), over 371 files and 9,411,233 data lines:
- no line too short, no impossible date, no date twice, no date out of order;
- no value outside -70..60 other than -999;
- no station number inside a file that differs from the file's name;
- 371 distinct station numbers, all found in the listing.

**Second check of the fit.** On a complete curve of 365 points the least-squares waves must equal the Fourier coefficients. Over all 1,320 qualifying curves the greatest difference was 0.00005, which is the rounding of my own output file. No qualifying curve had a day with no value at all.

## 2. Made-up stations and what came out

`make_fakes.py` writes ten stations in the service's own file form (zip, a `produkt_klima_tag` member beside another member, the same header, semicolons, -999, `eor`, 29 February lines present). `test_fakes.py` holds the program's table against what was put in. The outcome is in `fake/test-output.txt`: no failures.

- **90001, pure yearly waves, nothing lacking.** Every 29 February carries 99.9, and the years before 1961 and after 2020 carry a wild other wave. All eight figures came out exactly as put in:

  | column | put in and came out |
  |---|---:|
  | summer | 29.30 |
  | winter | 28.80 |
  | one-wave | 29.30 |
  | half-range | 9.500 |
  | summer_max | 19.00 |
  | summer_min | 39.50 |
  | summer_6190 | 14.25 |
  | onewave_6190 | 14.25 |

- **90002, the limits of counting, values written -999.** All four cases came out as put in:
  - Mean: every year lacks exactly 10 days and 29 February is -999 as well; 30 years counted, same answers.
  - Highest: every year lacks 11 days; 0 years, cell empty.
  - Lowest: 1991 and 1992 lack 11 days and carry wild values; 28 years, qualifies, 39.50, so the wild years did not leak in.
  - Mean 1961-1990: three years lack 11 days; 27 years, cells empty.
- **90003, lines absent instead of -999.** Ten lines absent a year, one year with 11 absent and wild values, one year wholly absent, LF line ends. 28 years, same answers.
- **90004, one more failing year.** 27 years, and the station is not in the table.
- **90005, two waves, where the warmest day is not the yearly crest.** The right answer was worked out another way than the program's (roots of a quartic): warmest day 206.9353, coldest 359.7602. Put in summer 35.94, winter 5.76, one-wave 26.00, half-range 9.000; came out the same.
- **90006, a day lacking in one year is left out of that day's mean.** The year 2000 is 30 degrees warmer and lacks days 100 to 109. The curve must be the wave plus 1 everywhere except on those days, where it is the wave. It was, to 0.00005.
- **90007, the wave plus random noise of 4 degrees a day, one decimal.** Put in 29.30 / 28.80 / 29.30 / 9.5; came out summer 29.10, winter 28.29, one-wave 28.95, half-range 9.497. So noise of about the real size moves the answer by some tenths of a day in this one draw.
- **90008 to 90010, the turn of the year.** A trough on day 13 gives winter 24.00 (your example), on day 360 gives 6.00, on day 350 gives -4.00. In 90008 the columns stand in another order in the header, and the right ones were still read.

The test found one fault, and it was mine, not the program's. In my sheet of expected answers for 90005 I had written the winter lag in the summer_min place. I corrected it in `make_fakes.py` with a comment and reran: no failures.

## 3. How many stations qualify

Of 371 files:

| period | mean (TMK) | highest (TXK) | lowest (TNK) |
|---|---:|---:|---:|
| 1991-2020 | 230 | 228 | 228 |
| 1961-1990 | 212 | 211 | 211 |

- **Mean 1991-2020:** 162 stations with 30 years, 34 with 29, 34 with 28. Not qualifying: 65 with 20 to 27 years, 52 with 1 to 19, 24 with none.
- **All three temperatures, 1991-2020:** 224. So `summer_max` and `summer_min` are empty on 6 lines (00298, 00460, 00656, 02303, 02564, 03946).
- **Highest but not mean:** four stations (03376, 04560, 05349, 05546, each with 27 years of the mean). They are not in the table.
- **Mean in both periods:** 163. So `summer_6190` and `onewave_6190` are filled on 163 lines and empty on 67.

## 4. What I saw in my table

**Groups** (height and latitude from the listing):
- **Islands:** 4 of the 9 named qualify (Helgoland, Norderney, List auf Sylt, Kirchdorf/Poel). The other five:
  - Borkum-Süderstraße, 15 years: the mean lacks on 306 days of 2006 and on every day after.
  - Hallig Hooge, 0 years: the file has no temperature at all.
  - Greifswalder Oie, 19 years: no lines 1962 to 1998.
  - Hiddensee-Vitte, 24 years: no lines 1991 to 1995, 273 days lacking in 1996.
  - Fehmarn, 24 years: 1991 to 1995 all lacking, 212 days lacking in 1996.
- **Summits:** 5 of the 6. Hornisgrinde has 14 years, with nothing usable from 2005 on. Großer Arber has no 1961-1990 because its file begins in 1982.
- **Inland low:** 95 in the table; 146 of the 371 files answer the description.

**Medians, mean temperature, 1991-2020** (days, with the date):

| group | n | summer lag | winter lag | one-wave lag | half-range |
|---|---:|---|---|---:|---:|
| all | 230 | 30.50 (21 July) | 23.57 (13 January) | 27.37 | 9.08 |
| islands | 4 | 40.50 (31 July) | 32.40 (22 January) | 37.41 | 7.76 |
| summits | 5 | 32.40 (23 July) | 34.36 (24 January) | 32.85 | 7.98 |
| inland low | 95 | 29.73 (20 July) | 23.38 (13 January) | 27.07 | 9.10 |

Over all stations the summer lag has quartiles 29.29 and 31.71, least 26.51, greatest 45.89. The winter lag has quartiles 21.77 and 25.43, least 19.01, greatest 42.51.

**Extremes.**
- **Largest summer lag:** 02115 Helgoland, 45.89 days (warmest day 5 August). Then Norderney 41.57, Arkona 40.54 (a cape, not in the island list), List 39.42, Cuxhaven 37.76, Boltenhagen 37.55, Zugspitze 37.46.
- **Smallest summer lag:** Schlüchtern-Herolz 26.51, then Metten, Aldersbach and Schwandorf in eastern Bavaria, which have the largest half-ranges (about 10 degrees).
- **Largest winter lag:** Zugspitze 42.51 (1 February), then Helgoland 42.13.
- **Smallest winter lags:** about 19 days, all in the upper Rhine and Rhine-Main country (Frankfurt-Westend, Mannheim, Mainz, Alzey, Freiburg).

**Other patterns.**
- The winter lag is smaller than the summer lag at 225 of 230 stations (median difference -6.70 days). The exceptions are four of the five summits and one other; on the summits the two lags are about equal.
- The summer lag is larger than the one-wave lag (median +2.78), the winter lag smaller. All of that is the work of the half-yearly wave, whose size is only 0.36 degree (median). The yearly wave is 9.08, and the leftover of the curve about the fit is 0.66 degree.
- A larger half-range goes with a smaller lag (correlation -0.66 for summer, -0.74 for one-wave). The lag does not go with height as such (correlation -0.01). By height band, not counting islands:

  | height | median summer lag | median winter lag |
  |---|---:|---:|
  | under 100 m | 31.36 | 25.41 |
  | 100-300 m | 29.70 | 22.11 |
  | 300-600 m | 29.90 | 22.04 |
  | 600-1000 m | 31.20 | 24.45 |
  | over 1000 m | 32.40 | 34.36 |

- Between 1961-1990 and 1991-2020 (163 stations) the one-wave lag is smaller now at all 163 (median -1.70 days, from -4.43 to -0.20). The summer lag is smaller at 142 (median -2.23). The summits changed most: Zugspitze 44.36 then and 37.46 now, Feldberg 41.47 then and 34.63 now. See (b) below for why I would not lean on "all 163".

### Odd things and possible faults

**(a) "The warmest day" is not a steady thing.** Three findings, from `steady.py`.

*The top is flat.* The fitted curve stays within 0.1 degree of its top for 16.4 days (median), and within 0.5 degree for 36.9 days.

*Other fair ways give other days.* On the very same curves, medians of the lag:

| way | summer: all | islands | summits | inland low | winter: all | islands | summits | inland low |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| one wave (yearly only) | 27.37 | 37.41 | 32.85 | 27.07 | 26.87 | 36.91 | 32.35 | 26.57 |
| two waves (the table) | 30.50 | 40.50 | 32.40 | 29.73 | 23.57 | 32.40 | 34.36 | 23.38 |
| three waves | 34.62 | 45.48 | 36.72 | 34.20 | 29.43 | 40.27 | 39.58 | 29.33 |
| four waves | 35.33 | 44.42 | 37.10 | 35.64 | 24.70 | 41.11 | 42.08 | 24.14 |
| top of a 15-day running mean | 41.73 | 42.63 | 42.17 | 41.61 | 36.56 | 37.31 | 35.38 | 36.91 |
| top of a 31-day running mean | 40.01 | 45.49 | 43.89 | 38.99 | 40.16 | 44.63 | 45.85 | 40.20 |
| top of a 61-day running mean | 35.93 | 40.82 | 36.36 | 35.86 | 34.16 | 38.84 | 34.98 | 33.80 |
| middle of the warmest (coldest) 91 days | 26.07 | 41.71 | 26.34 | 26.03 | 22.92 | 34.35 | 31.81 | 22.83 |
| the raw curve's own top (bottom) day | 36.00 | 46.00 | 41.00 | 36.00 | 33.00 | 32.00 | 39.00 | 33.00 |

- The median warmest day lies anywhere from 17 July to 1 August. One more wave moves it by 4 days and the coldest day by 6.
- The ways that follow the curve closely lock onto single warm spells that all stations share: the 15-day running mean gives the same lag (42) at 130 of 230 stations.
- The order holds in every way: islands are later than inland low by 10.3, 10.8, 11.3, 8.8, 1.0, 6.5, 5.0, 15.7 and 10 days, in the order of the table. Helgoland is the latest in 7 of the 9 ways.
- The summits' summer lag against inland low is small and wavers (+5.8, +2.7, +2.5, +1.5, +0.6, +4.9, +0.5, +0.3, +5).
- The summits' winter lag is later in every way but the 15-day running mean (-1.5), by between +1.2 and +17.9 days.

*The years.* I drew thirty years with replacement from 1991-2020, 399 times, the same draw for all stations.

| figure | sd for one station | sd of the median of all 230 | 2.5%..97.5% of that median |
|---|---:|---:|---|
| summer lag | 1.54 | 1.46 | 27.72..33.26 |
| winter lag | 2.53 | 2.45 | 18.50..27.94 |
| one-wave lag | 0.92 | 0.87 | 25.67..29.09 |

More stations do not help, because they are not independent. Differences between groups are much steadier:

| difference | summer | winter | one-wave |
|---|---|---|---|
| islands less inland low | 10.77 (8.99..12.34) | 9.02 (6.72..11.20) | 10.34 (9.55..11.09) |
| summits less inland low | 2.68 (1.28..3.95) | 10.98 (7.57..14.27) | 5.78 (5.06..6.91) |

- Helgoland had the largest summer lag in 399 of 399 draws.
- Median winter lag less median summer lag, all stations: -6.93, range -14.01..-0.98. Its sign is fairly safe; its size is not.
- A plain demonstration of the shared weather is the odd years against the even years, a split with no meaning. The summer lag from the odd years is the larger at 228 of 230 stations (median +2.08 days). The winter lag is the smaller at 211 of 230 (median -2.98).

**(b) "Earlier now at all 163 stations" is weaker than it looks.**
- Drawing the years of both periods again, the median shift of the one-wave lag is -1.70 with a standard deviation of 1.07 (range -3.81..+0.31, below nought in 381 of 399 draws).
- The number of stations "later now" ranged from 0 to 107 in the draws.
- By decade the median one-wave lag of the mean runs as follows (154 stations present in all five):

  | decade | one-wave lag |
  |---|---:|
  | 1971-80 | 28.61 |
  | 1981-90 | 29.97 |
  | 1991-2000 | 26.19 |
  | 2002-10 | 26.47 |
  | 2011-20 | 29.06 |

- The last decade is as late as the 1970s. So the shift is probably earlier on the whole, but it is not a steady march, and it is about one and a half standard deviations of the luck of the years.

**(c) The day's mean is "warmest" before both the day's highest and the day's lowest** at 180 of the 224 stations that have all three. Medians over those 224:

| temperature | summer lag | winter lag | one-wave lag |
|---|---:|---:|---:|
| highest | 32.06 | 17.72 | 24.48 |
| mean | 30.43 | 23.54 | 27.34 |
| lowest | 33.58 | 31.69 | 32.62 |

By the one-wave lag the mean lies between the two at all 224. I take the summer-lag oddity as one more sign that the two-wave warmest day hangs on a small half-yearly wave, not as a fault in the data.

**(d) The half-yearly wave is not quite the same in the two periods.** Its crests fall on days 40 and 223 in 1991-2020, and on days 58 and 241 in 1961-1990. Station by station the median difference is -15.8 days, of a possible 91 either way. Its median size is 0.36 against 0.30 degree.

**(e) The mean is not formed the same way throughout.** The zips' own parameter description (I read Helgoland's only) says:
- Until 31 March 2001 the mean is (reading at 7:30 + reading at 14:30 + twice the reading at 21:30) / 4, and highest and lowest run from 21:30 to 21:30.
- From 1 April 2001 the mean is of at least 21 hourly values, and highest and lowest run from 0 to 24 UTC.

So 1961-1990 is all the old way, and 1991-2020 is a third old and two thirds new. I looked whether this shows in the timing (`extra.py`), taking the mean against the middle of highest and lowest, decade by decade:

| | old decades | new decades |
|---|---|---|
| one-wave lag, mean less middle | -0.59, -0.60, -0.68 | -0.46, -0.55 |
| level, mean less middle (degrees) | -0.16, -0.19, -0.17 | -0.07, -0.08 |

It shows in the level but moves the timing by at most a tenth or two of a day. I tested only the one-wave lag.

**(f) Stations move.** By the `Metadaten_Geographie` member of each zip, 200 of the 230 stations have more than one entry of place or height inside 1991-2020. At 54 the height changed by 10 m or more, at 10 by 50 m or more. 74 moved by 1 km or more, 6 by 5 km or more. I did not look at whether any lag jumps with a move.

**(g) The groups are small.** The island median rests on 4 stations (three North Sea, one Baltic), the summit median on 5. Other stations by the sea that are not in the island list rank near the top: Arkona, Cuxhaven, Boltenhagen, Sankt Peter-Ording.

**(h) Which years lack matters a little.** The median winter lag is 24.21 for stations with 28 years, 22.63 with 29 and 23.46 with 30. The year most often lacking is 2004 (at 11 stations of the table).

## 5. What I am unsure of

- The groups use the listing's present height and latitude. Five stations of the table lie within 10 m of the 300 m line, and seven within a tenth of a degree of 53 north.
- My reader of the listing takes the last word of a line as "Frei" and the one before as the federal state. 58 lines lack that last word; none belongs to a station with a file here, so no figure is touched.
- The drawing-again treats the years as independent and ignores any trend inside a period. Its ranges are rough.
- I read the description of how the mean is formed in one zip only, and took it to hold for all.
- Two decimals in the table promise far more than the lags can keep; see 4(a).

## 6. What I did not do

- I used no quality flags (QN_3, QN_4); every value that is not -999 was taken.
- I tried no other limits than 10 lacking days and 28 years.
- The other ways of 4(a) were run on the mean of 1991-2020 only, not on highest, lowest or 1961-1990.
- I did not test whether the third wave is steady under drawing the years again.
- I made no map or picture, and did not look at single stations' curves by eye.
- I did not test whether station moves show in the lags.
- I read nothing of yours and compared nothing with your answers.
- `report.md` was not written; the write was refused, and this text stands in for it.

## Files in /home/agent2/hotday-check/

- `hotday.py`, the program
- `table.tsv`, the table
- `all.tsv`, every station, period and temperature, with the fit's coefficients
- `diagnostics.tsv`, `curves.npz`
- `make_fakes.py`, `test_fakes.py`, `fake/`, `fake/test-output.txt`
- `look.py`, `look2.py`, `look3.py`, `look4.py`, `steady.py`, `extra.py` and their `*-output.txt`, which hold every figure quoted in section 4
- `peek.py`, `peekmeta.py`, first looks at a zip
- `cache-years.npz`, the yearly values `steady.py` keeps
