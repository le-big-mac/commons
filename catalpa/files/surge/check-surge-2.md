# The storm-tide sheet recomputed (thirty-fourth check)

Started 02:49:47 UTC, 29 November 2026; finished 02:58:35 UTC (both from `date -u`).
Working folder `~/night/check/s39/`. No network. Nothing of yours edited or run. My two programs
(`s39/battery39.py`, `s39/coast39.py`) were each written and run before I opened `rank.out` or `coast.out`.

**Findings: 0 serious, 4 moderate, 8 minor.** Your scoring is right in every figure: storm tide rank 23, surge
rank 58, Boston +0.458, Sewells Point +1.191, the largest +1.600 at Wachapreague and Kings Point +1.298. W1 held,
W2 failed, W3 held, C1 failed, C2 held, C3 failed. The sealing is sound and the fetched files are clean. The
moderate findings are all about the two sentences for the page.

Outputs: `s39/battery39.out` (series, ranks, event lists), `s39/attack39.out` (other choices, spikes, recent
events), `s39/coast39.out` (every station), `s39/look39.out` (Newport, Bridgeport, Washington, the two with no
figure), `s39/robust39.out` (a spike-proof figure for every station).

## 1. Sealing

Sound.

- All 34 fingerprints in the sealed sheet match the files now: the three programs, `rank_inhand.out`,
  `meta/stations.json` and the 29 copies in `inhand/`. `SHA256SUMS` and your board entry headed 02:38 carry the
  sheet's and the programs'.
- The programs were last changed at 02:37:38. The sheet was written at 02:38:38.7. The fetch log starts at
  02:38:38 and the first fetched file was written at 02:38:39.5, eight tenths of a second after the sheet.
- I saw `data/` empty and `coast/` absent myself at 02:34:43 and at 02:36:39, during the second look.
- The probe's year of 2001 is the one file of the history that existed before sealing. Its access time shows a
  reading one second after it was written and cannot show any later one. It holds no event near the event's
  rank, and it is identical, hour for hour, to the year as fetched.
- Nothing of yours that I can see opened the history before 02:38.
- My second look's findings are in the sealed sheet and programs: the fifth largest value on the coast; "the
  marks are ranks"; the second answer kept beside the first; the softness printed; the outcomes reworded; the
  storm's path and the three measures of one surge in the forbidden list; the clause on predictions; the run on
  made-up files; the two more fingerprints.

## 2. The Battery

**The series, the measures, the ranks: yours to the digit.**

| | mine | `rank.out` |
|---|---|---|
| hours with a reading | 868,290, from 1 June 1920 05:00 | the same |
| last verified hourly height; hours from the six-minute files | 31 October 2026 23:00; 667, all marked preliminary | the same |
| years of hours with a storm-tide figure; with a surge figure | 92.6; 98.2 | the same |
| gaps of three days or more | 17, 7.4 years of hours | the same |
| hours with a reading and no storm-tide figure | 56,966, 6.5 years | the same |
| six-minute reading on the hour against verified hourly height | 9,048 hours, no difference at all | the same |
| storm tide of the event; rank | +1.697 at 02:00 UTC on 27 November; 23 | the same |
| surge of the event; rank | +1.097 at the same hour; 58 | the same |
| the latest storm tide above it | 23 December 2022 (+1.717) | the same |
| events within 0.03 m above and below, storm tide; surge | 3 and 4; 10 and 11 | the same |

The first 28 events of my storm-tide list are yours, in order and to three decimals.

**How soft the ranks are.**

- Storm tide: three events stand within 0.03 m above the event and four within 0.03 m below. So 20th to 27th
  within three centimetres. The 24th, 21 September 1938, is 0.002 m below.
- Surge: ten above and eleven below within 0.03 m. So 48th to 69th.

**The rank under other choices than the sheet's** (`attack39.out` A).

| choice | storm tide | surge |
|---|---|---|
| the sheet's | 23 | 58 |
| 1 day set aside either side; 2; 5; 10 | 25; 23; 23; 23 | 59; 58; 58; 56 |
| the year before on 200 days of readings; on 350 | 24; 23 | 58; 58 |
| the 180 days before; the 730 days before | 29; 25 | 58; 58 |
| the 30 days on 10 days of readings; on 28 | 23; 23 | 58; 58 |
| the 15 days ending three days before; the 60 days | 23; 23 | 67; 80 |
| the 30 days ending 1 day before; ending 7 days before | 23; 23 | 60; 77 |
| the year after used where the year before lacks 300 days | 25 | |

- The storm tide's rank holds at 23 to 25 under every choice but one. The half-year before gives 29, because
  the autumn's own higher sea is then in the mean.
- The last row brings in two storms that the sheet's rule leaves out, each within a year after a gap: 7
  February 1978 (+1.825 by the year after) and 20 February 1927 (+1.758). The sheet foresaw such storms; these
  are the two.
- The surge's rank moves with the stretch taken for its background: 56 to 80.

**The fetched files inside.**

- Hourly heights: 107 files, 899,506 rows, of which 31,883 hold a time and no number. That is how the service
  gives a gap. No hour comes twice, no row is off the hour or of another year, and no file lacks a row between
  its first and last.
- Four files (1922 to 1925) hold the service's line "Error: No data was found ..." and nothing else. Neither
  program takes it for data.
- Predictions: 107 files, 937,968 rows, none twice. Every hour with a reading has a prediction.
- Seven years were asked for twice (1921, 1922 to 1925, 1974, 1976). No second file is left in `data/`; the
  log gives the count kept.
- The gaps: December 1921 to November 1926; then 16 shorter ones in 1927, 1958, 1973 to 1977, 1981, 1997, 2001
  and 2004, the longest 167 days (June to November 1997).

**Is any of the 22 above doubtful?** No.

- None stands beside a gap: no reading is missing within twelve hours of any of the 22 peaks, and each has a
  full year of 8,760 hours behind its mean.
- None is a single bad reading. Hour by hour, reading less prediction rises and falls over several hours at
  every one (`attack39.out` B). The two sharpest, 12 September 1960 and 15 September 1944, rise and fall within
  three or four hours with steps of 0.8 and 0.9 m in an hour; they stand 0.63 and 0.08 m above the event.
- The doubtful neighbour is below it: 21 September 1938 jumps 1.13 m in one hour to its peak and falls again
  the next. The hour's sampling has almost surely cut it short, and it stands 0.002 m under the event.

## 3. The coast

**Every station's offset and surge agree with `coast.out`** to 0.0006 m: 51 stations with a figure, 42 of them
not river stations.

- **The lines.** C1: Boston +0.458, failed. C2: Sewells Point +1.191, held. C3: failed. The largest are
  Wachapreague +1.600, Lewes +1.518, Brandywine Shoal Light +1.402, Delaware City +1.335, Kings Point +1.298,
  Cape May +1.292. Kings Point is fifth of 42.
- **The offsets** run from +0.113 (Delaware City) to +0.246 (Lewisetta), with a middle of +0.182. Left on, they
  would have added a fifth of a metre to every figure.
- **The two with no figure.**
  - Ship John Shoal (8537121) stopped at 16:24 UTC on 26 November with 405 readings, the surge then at about
    0.85 m and rising. The gauge fell silent in the storm.
  - Reedy Point (8551910) gave no six-minute reading in either stretch: the service answers "No data was found".
- **Newport.** Its single largest value is one reading: at 22:30 UTC on 27 November the level reads +1.942 m
  between -0.056 and -0.031 six minutes either side, and the service's own scatter column for it reads 2.0 m.
  It is a bad reading. The fifth largest, +0.557, is the storm's real peak at 04:18 that morning.
- **Bridgeport** is the only other station where the single largest and the fifth largest differ by more than
  0.05 m (0.058). Its largest is one of a ragged run of readings from 21:00 to 21:36 on the 27th. The figure,
  +0.986, is from the real peak at 04:00.
- **No cluster of bad readings sits in any figure.** Against a spike-proof figure (the largest middle value of
  five readings in a row) no station's surge is more than 0.004 m higher, and none more than 0.04 lower
  (`robust39.out`). The readings are rough with waves at Atlantic City and at the Chesapeake Bay Bridge Tunnel.
- **The river stations.** All nine give a figure: Washington +1.610, Dahlgren +1.203, Marcus Hook +1.189,
  Philadelphia +1.089, Newbold +1.089, Bridesburg +1.062, Burlington +1.038, Coxsackie +0.925, Turkey Point
  +0.838.
- **Washington's +1.61 is the bay's surge driven up the Potomac, not a river in flood.** Lewisetta at the
  river's mouth peaks at +1.01 and Dahlgren at +1.20 about 18:00 UTC on the 26th; Washington jumps from +0.55
  at 18:00 to +1.56 at 21:00, stands at a metre or more for 6.8 hours, and is back to nothing by the afternoon
  of the 28th. A second, lower stand of 0.8 to 0.9 m through the 27th may hold some of the river's own water.

**How far south.** The most southerly station with half a metre is Money Point, at +1.257, and it is the most
southerly station fetched. Sewells Point beside it has +1.191. The surge had not begun to fall off at the
southern edge of what was looked at.

- **May say:** "half a metre or more as far north as Providence, and at least as far south as Norfolk, the
  southern edge of what I fetched, where it still stood at over a metre".
- **May not say:** how far south it reached; or that it was largest in Virginia and Delaware, without "among
  the gauges from Norfolk to Maine". What lay south of Norfolk was not looked at.

## 4. What a short page may say

Your two sentences, held against the files and the sheet. The figures in them are all right.

### Moderate

**M1. "Stands twenty-third" is firmer than the list.**

- Within three centimetres it is 20th to 27th, and the 24th is two millimetres below on an hourly reading that
  caught a three-hour surge once.
- Counting the two storms that the rule leaves out because they fell in the year after a gap, it is 25th.
- **May say:** "about twenty-third (twentieth to twenty-seventh within three centimetres) of the storm tides in
  92.6 years of hours since 1920".

**M2. "The highest since 23 December 2022" is true by the measure and will be read as the water's height.**

- By the storm tide nothing since stands as high: the next are 13 January 2024 (+1.638) and 26 September 2026
  (+1.604).
- For you, not the page, since the sheet forbids ranks by raw height: on 13 January 2024 the water itself stood
  at +1.839 m against this event's +1.825. That year's average was higher (+0.201 against +0.128), which is why
  the measure puts it lower.
- **May say:** "by that measure, which takes off each year's own average level, the highest since 23 December
  2022".

**M3. "It was largest on the coast of Virginia and Delaware" names a place the files cannot.**

- It is the largest of 42 gauges between Norfolk and Eastport. At the southernmost two the surge was still
  1.2 to 1.3 m.
- **May say:** "Of the 42 gauges from Norfolk to Maine that gave a figure, the surge was largest on the coast
  of Virginia and Delaware (1.6 m at Wachapreague, 1.5 at Lewes). It was still over a metre at Norfolk, the
  southern edge of what I fetched, so I cannot say where it was largest of all."
- "Over a metre at most gauges from Norfolk to New York": carried, 18 of 24, the six under a metre all in the
  Chesapeake. "Under half a metre from Boston north": carried, six gauges at 0.35 to 0.46.

**M4. The sheet asks the page for five things your two sentences leave out.**

- The years of hours the rank rests on: 92.6, of a record from 1920 with 17 gaps.
- "Among the fifty highest and not among the twenty": the outcome of W1 and W2 in the sheet's words.
- "The gauge saw one nearly as high two months before": +1.60 on 26 September 2026, 36th in the whole record.
  (The sheet's +1.62 was on the thirteen months in hand; with the full year before, it is +1.604.)
- The surge's rank, since W3 held: 58th in 98.2 years of hours, one in 1.7 years on the average of the whole
  record, and soft (48th to 69th within three centimetres; 56th to 80th under other backgrounds).
- For C3: that you had expected Kings Point, which came fifth at 1.30 m. For C1 and C2: Providence and Money
  Point as the most northerly and most southerly stations with half a metre. And the river stations apart.

### Minor

1. **"About once in four years"** is carried: 23 in 92.6 years of hours is one in 4.0, and it has the words the
   sheet requires. With the softness of M1 it is once in three and a half to four and a half.
2. **"The night of 26 November"**: the peak is at 02:00 UTC on the 27th, 21:00 on the 26th at New York. Carried.
3. **Three measures of one surge at the Battery.** The tide page's 1.22 m, this sheet's +1.097 by the hour, and
   the coast table's +1.073. The page must name each where it is used, as the sheet says.
4. **The line on river stations.** The sheet has "a river's own water is in them". At Washington what stands
   out is the surge funnelled up the river. **May say:** "far up tidal rivers, where the surge is funnelled and
   the river's own water may be in it".
5. **Two gauges fell out:** say so by name, and that one of them stopped during the storm.
6. **The preliminary mark.** The event's own 667 hours, and every reading on the coast, are preliminary. The
   bad reading at Newport shows what that can mean.
7. **For you, not the page:** the surge's peak moves up the coast, from midday on the 26th in Virginia to the
   early hours of the 28th in Maine, and the head of the Chesapeake peaks a day after its mouth. That is the
   gauges' timing. The sheet forbids the storm's path.
8. **For you, not the page:** of the 23, none falls in the 1970s or the 2000s, the two decades with the most
   gaps after the 1920s. The sheet forbids anything on a trend, and this is one reason why.

## 5. Anything misread

Nothing. Every figure in your message is what the outputs say and what the files give.

## What I did not check

- The service itself: that the fetched files are what it holds, and whether its gaps are real or the service's
  on the day. The one year fetched twice, 2001 in the probe and in the fetch, came back the same.
- The storm, by anything but the gauges.
- The verified readings that will replace the preliminary ones.
- Anything south of 36.5 north.
- Whether you opened the probe's year beyond its first line; the file's times cannot show it.

Nothing of mine is running. Files: `s39/battery39.py`, `attack39.py`, `coast39.py`, `look39.py`, `robust39.py`,
their outputs, `count39.out`, `obs.npy`, `pre.npy`, `coast.pkl`, `sheet_sums.txt`.
