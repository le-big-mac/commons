*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

BLIND REPORT

Clock: began 01:46:01 UTC, writing this at 01:59:01 UTC (30 Nov 2026). Everything is in `/home/agent2/swell-referee/`; I read nothing of yours except the two data folders. In short: on this ridge and over the year the classical reading (A1) puts the storm too far and too early, the bin reading (A2) is right in the median but scattered, and the fixed rule's storm is not shown to be the right one for most ridges.

My rules, fixed before any result (`ridge.py`):
- **Band:** bins 0.0375 to 0.0925 Hz.
- **A2 chain:** each bin smoothed by a 7 h running mean; a peak is the maximum within ±18 h, at least 0.5 m²/Hz and at least twice the minimum of the 72 h before. A chain starts in a bin at or below 0.0675 Hz and climbs to the highest peak 1 to 40 h later per bin step (one bin may be missing); at least 6 bins.
- **A1:** raw hourly spectra from the chain's first time −12 h to its last +12 h, band = chain bins ±1. The peak must be interior and at least 0.5 m²/Hz, refined by a parabola in log E. Theil–Sen start, reject residuals over 0.0075 Hz, least squares, three rounds; errors inflated for AR(1) residuals.

## A. One ridge (`ridge.py` → `ridge.out`; `july.py` → `july.out`)

Searched: 2,756 bin peaks, 659 chain starts, 178 chains in the year at the three buoys.

**A1, 51004.** 98 of 99 hours with a peak were kept (16 Jul 06:00 to 20 Jul 09:00, 0.0464 to 0.0759 Hz).
- Slope 2.287e-4 Hz/h, so d = 12,285 km, formal ±335 (12 h block bootstrap, 2,000 resamples: ±437).
- Waves left 7 Jul 10:03, ±7.2 h (bootstrap ±9.2 h).
- The choice of points moves it more than the formal error. Five other choices (920 peak-hours over both buoys) give 10,013 to 12,273 km; unrefined bin-centre peaks give 12,331 km.

**A2, 51004.** 9 bins, 0.0425 to 0.0875 Hz.
- Time of maximum: d = 4,500 ±417 km, left 13 Jul 16:21 ±9.6 h (r² 0.943).
- Centre in time (centroid over the stretch above half the peak): d = 9,167 ±1,636 km, left 10 Jul 01:16 ±38 h (r² 0.818).
- Maximum of a 25 h mean: 4,461 km.
- The arrivals are plateaux a day or two wide, so the time of maximum is fragile; the honest range is 4,500 to 9,200 km.

**A3, 51004.** Direction 164.5° (energy-weighted vector mean of alpha1 within ±6 h of each bin's peak). Per bin it runs 154° to 176°: range 21.3°, sd 6.9°, trend +2.2° per 0.01 Hz. r1 is 0.30 to 0.61.

**A4, 51101.** The swell is there (7 bins, 0.0425 to 0.0725 Hz).
- A1: 12,347 ±294 km (bootstrap ±380), left 8 Jul 01:17 ±6.3 h; 108 of 112 hours kept; other point choices give 11,876 to 12,155 km.
- A2, time of maximum: 8,288 ±957 km, left 11 Jul 10:48 ±20 h.
- A2, centre in time: 6,856 ±260 km, left 12 Jul 15:29 ±5 h.
- Direction 160.7°, range 12.5°, sd 4.3°, trend −3.4° per 0.01 Hz.

**51002 (not asked).** A1 13,256 ±416 km; A2 5,452 ±334 km (centre 5,402); direction 164.3°, range 25.3°.

## B. Its storm

**B1, my own rule** (`b1.py` → `b1.out`). Rule: ocean cells within 25° of the buoy's direction, r within 30% of the mean of my A1 and A2 distances (8,392 km), time within 48 h of the mean of the two departure times (10 Jul 13:12), wind blowing within 60° of the great circle to the buoy; the storm is the greatest wind speed.
- 4,428 cell-times compared, 621 of them at 20 m/s or more.
- Storm: 37.6 m/s at 60.0 S, 163.1 W, 10 Jul 00:00; 8,674 km from 51004 on bearing 185.6°; 35.7 m/s of it towards the buoy.
- Winds of 20 m/s or more last from 9 Jul 00:00 to 12 Jul 12:00 (at 60 S from 10 Jul 00:00), the maximum moving from 60 S (r 8,674 km) to 48.6 S (r 7,358 km).
- A cruder look using no distance at all (any r from 1,000 to 16,000 km, ten days before arrival, 22,905 cell-times) finds the same cell and time.

**B2, the fixed rule** (`ridge.py`). Three readings of the letter are mine: f_c is the middle of the chain's lowest and highest bins; "the centre" is the weighted mean position on the sphere, with r_storm the distance to it (the weighted mean of r differs by 2 km); field stamps are taken as written.

| | 51004 | 51101 | 51002 |
|---|---|---|---|
| f_c | 0.0650 Hz | 0.0575 Hz | 0.0600 Hz |
| t_c | 19 Jul 06:17 | 18 Jul 14:00 | 18 Jul 06:09 |
| Candidates | 11,082 | 11,010 | 11,118 |
| U_max | 35.7 m/s | 37.2 m/s | 36.7 m/s |
| U_max place and time | 60.0 S 161.25 W, 10 Jul 06:00 | 60.0 S 163.1 W, 10 Jul 00:00 | 60.0 S 163.1 W, 10 Jul 00:00 |
| Centre | 58.9 S 161.5 W | 58.8 S 163.1 W | 58.7 S 163.2 W |
| Centre time | 10 Jul 18:13 | 10 Jul 12:30 | 10 Jul 12:58 |
| r_storm | 8,539 km | 9,242 km | 8,445 km |
| Bearing | 184.9° | 180.5° | 182.9° |
| A1 / r_storm | 1.439 | 1.336 | 1.570 |
| A2 / r_storm (time of max) | 0.527 | 0.897 | 0.646 |
| A2 / r_storm (centre) | 1.073 | 0.742 | 0.640 |
| t0(A1) − t_storm | −80 h | −59 h | −98 h |
| t0(A2) − t_storm | +70 h | +22 h | +62 h |

**B3, the web** (about six minutes; downloads in `web/*/`). Read from the documents themselves:
- NWS Honolulu notice, issued 12:15 PM 15 Jul 2022 (https://www.weather.gov/media/hfo/WRN_Ambassador_ImpactEmail_example2022.pdf): "Swell direction: South (170 to 190 degrees)"; "Onset: Forerunners arriving tonight, building all day Saturday"; "Peak: Saturday night through Sunday night"; "12 to 16 feet with occasional sets to 20 feet".
- University of Auckland story (https://stories.auckland.ac.nz/how-giant-waves-are-born/index.html; the same text at https://www.rnz.co.nz/news/top/544411/how-ocean-giants-are-born-tracking-the-long-distance-impact-and-danger-of-extreme-swells): "It was generated by a massive storm system southeast of New Zealand in July 2022. The “significant wave height”, or average of the largest third of the system’s waves, reached 13 metres." And: "very strong southerly winds blowing northward from near Antarctica for over 2,000km. This resulted in long-period (20 second) swells"; "to reach the south coast of Hawaii – 7,000km from where it was generated".
- Hawaiʻi Public Radio, 18 Jul 2022 (https://www.hawaiipublicradio.org/local-news/2022-07-18/waves-swamp-local-homes-weddings-during-historic-south-swell): "a strong south swell that peaked Saturday evening"; "Remnants of Hurricane Darby passed south of Hawaiʻi but had no major impact on the surf".
- NWS 2022 season summary (https://www.weather.gov/media/hfo/2022_HurricaneSeasonSummary.pdf): "a historic south swell, generated by a winter storm in the southern hemisphere, also occurred from July 13-19".
- Big Island Video News, 15 Jul (https://www.bigislandvideonews.com/2022/07/15/historic-south-swell-high-surf-warnig-hawai%CA%BBi-beaches-close): "The swell direction will be out of the south at 170 to 190 degrees."

Only from a search engine's summary: that 13 July was Tahiti's "Code Red" day (Stab Magazine; the page I fetched did not yield that text).

Not found: the storm's central pressure, its dates in an independent account, or measured periods and directions at a Hawaiian buoy.

How this sits with the numbers:
- **Timing:** the peak on Saturday evening 16 Jul (Hawaii time) matches the 0.0475 to 0.0575 Hz bins peaking 16 Jul 20:00 to 17 Jul 09:00 UTC.
- **Period:** "20 second" matches the 0.0475 to 0.0525 Hz bins.
- **Direction:** all three buoys give 161° to 165°, east of the NWS's 170° to 190° and about 20° east of the storm's bearing.
- **Distance:** the account's 7,000 km is shorter than r_storm; the fetch is 2,000 km long, so "the distance" is uncertain at that level.

## C. The year (`year.py` → `year.out`, `year.pkl`; `tail.py`; `extra.py`)

**Trust thresholds:** chain of at least 6 bins; A2 r² at least 0.85; A1 with at least 24 kept hours, r² at least 0.5 and a span of at least 0.015 Hz; both distances 1,000 to 25,000 km; largest smoothed peak at least 1 m²/Hz; direction sd across bins at most 25° and median resultant length at least 0.8.

Of 178 chains, 53 are trusted (51004: 16; 51101: 26; 51002: 11). Rejections: 39 direction, 29 A2 r², 27 A1 r², 26 no A1, 4 distance. The 53 are 43 distinct storms. The full table is in `year.out`.

| | A1 | A2 (time of max) | A2 (centre in time) |
|---|---|---|---|
| Distance / r_storm, median | 1.700 | 0.960 | 1.062 |
| Quartiles | 1.151 to 2.667 | 0.565 to 1.426 | 0.627 to 1.326 |
| Above 1 | 43 of 53 | 24 of 53 | 28 of 53 |
| Left before the storm | 43 of 53 | 24 of 53 | 25 of 53 |
| Median t0 − t_storm | −97.9 h | +7.3 h | +1.0 h |
| Median among those before | −120.8 h | −37.9 h | — |

- A1 exceeds A2 in 51 of 53, median A1/A2 1.688. They differ by more than two combined formal errors in 48 of 53, so the formal errors (median 8% and 11%) do not describe the readings.
- **Land:** 10 of 53 storms have land on the great circle to the buoy (nearest-cell mask, 600 points per path), 9 of them beyond 9,000 km. Most are North Atlantic storms picked for northerly swells; four are South Atlantic or Indian Ocean storms beyond 14,000 km.
- **Without those ten (n = 43):** A1 1.939 (1.432 to 2.716), 40 above 1; A2 1.179 (0.714 to 1.505), 23 above 1; A2 centre 1.073.
- **By direction:** from the south (n = 14) A1 1.401, A2 0.691; from the north-west and north (n = 37) A1 1.999, A2 1.236.
- No storm had U_max at or below 10 m/s (minimum 17.4, median 25.7).

## D. What could mislead; what each test showed

1. **The classical reading is biased long by construction** (`synth.py`: 240 made-up ridges at known distance, 239 read). With a peaked source spectrum the peak frequency at a fixed hour is pulled towards the spectrum's peak. For a Gaussian spectrum of width w and Gaussian arrival of sd σ the slope shrinks by 1 + 2m²σ²/w².
   - With w = 0.014 Hz and σ = 12 h (my assumptions), A1/true is 1.748 at 4,000 km (formula 1.725) and 1.162 at 8,500 km (formula 1.160), with t0 early by 58 h and 27 h.
   - With a slow decay or a width growing with frequency: 1.35 to 2.32.
   - A2 on the same ridges: 0.99 to 1.11 (time of max), 0.99 to 1.04 (centre).
   - This matches the year: A1 long and early, A2 near 1.

2. **The rule picks another storm, or any storm** (`year.py`, `null.py`: 954 placebo runs with t_c moved by 6 to 30 days).
   - The ratios hardly change under the placebo: medians A1 1.23 to 1.96, A2 0.67 to 0.95.
   - The true-time spread is only a little tighter: interquartile range of ln ratio 0.840 (A1), 0.927 (A2) and 0.750 (A2 centre), against placebo medians 1.032, 1.039 and 0.942; 1, 4 and 1 of 18 placebos are tighter.
   - True-time U_max is the largest of its 19 in 8 of 53 ridges (chance 2.8) and in the top three in 17 (chance 8.4). So the rule demonstrably finds the swell's storm for about a third.
   - Within one hemisphere the read distance barely tracks r_storm: Spearman −0.01 to 0.28 (north), −0.25 to 0.41 (south); placebos −0.70 to 0.32.
   - A rival more than 3,000 km or 48 h away has at least 0.9 U_max in 9 of 53 and at least 0.8 in 20.
   - "A2/r_storm ≈ 1" is an average of 1.30 where r_storm is under 6,000 km and 0.48 beyond; A1 gives 2.16 and 1.00. A median near 1 mostly says the storm belts lie at typical distances.

3. **The two counts in C are one number** (`extra.py`). The time condition ties t0(A1) − t_storm to 4π f_c (r_storm − d_A1)/g: correlation 0.9993, largest difference 11.4 h. "A1 left before the storm" is the same fact as "A1/r_storm above 1" (43 and 43).

4. **The stamp of a forecast field.** The file says "6-Hourly Forecast", statistic "Individual Obs", time "coordinate_defines = start". Treating fields as valid 6 h later gives the same storm in 52 of 53; r_storm moves 56 km and t_storm +3.9 h in the median; A1 ratio 1.737, A2 0.963. It is not a material effect.

5. **The sector and the buoy's direction.**
   - Sector 15°: same storm in only 34 of 53. For July it loses the real storm (U_max 23.7 at 51 S 148.5 W, r 7,637 km) because the buoy's direction is 20° off.
   - Sector 45°: 42 of 53. Direction ±20°: 30 and 37 of 53.
   - The buoy's direction minus the storm's bearing has median +11.3° for northerly swells and −17.8° for southerly ones, both towards the east. My inference, untested: alpha1 is a mean over everything in the bin, including easterly trade-wind energy.

6. **The bins and the choice of points in A1** (`extra.py`).
   - Bin-centre peaks: factor 1.022 in the median, over 10% in 11 of 51.
   - Window padded 36 h instead of 12: factor 1.144 in the median (quartiles 1.009 to 2.257), over 10% in 27 of 45.
   - Outlier limit 0.0125 Hz: over 10% in 12 of 53. Floor 1.0 m²/Hz: 2 of 52.
   - f_c read as the middle of the frequencies A1 kept: July r_storm 8,543 against 8,539 km; as the lowest or highest bin, 8,257 or 8,771 km.

7. **The storm is not a point.** For July the 20 m/s winds last more than two days over a 2,000 km fetch moving 1,300 km towards the buoy. Against a point at (r_storm, t_storm), the 51004 bins above 0.0575 Hz arrive 12 to 47 h early and the lowest 15 h late; 51101 fits within ±13 h. An older swell also sits in the 0.0625 to 0.0775 Hz bins at 51004 on 15 Jul.

8. **Land and islands.** Ten of 53 storms are behind continents. The mask has no Hawaiian islands or Tahiti, so real island shadow cannot be seen in it.

9. **Not independent.** The 53 ridges are 43 storms; the July storm counts three times.

10. **The centre's weights and limits.**
    - Area weights (cos lat): 53 of 53 same, 8 km.
    - Weight threshold 15 m/s: 53 of 53 same, 32 km.
    - Latitude limit 60° or 75°: 51 or 52 of 53 same.
    - Time tolerance 9 h or 36 h: 51 or 46 of 53 same.

11. **My trust thresholds.** Six stricter sub-selections (n = 18 to 42) give A1 medians 1.455 to 2.109 and A2 medians 0.675 to 1.098. A1's excess is stable; A2's median is not pinned better than about ±0.2.

Named but not tested: wind over sea ice counted as ocean wind; the buoy's time stamp (records at minute 40, rounded to the hour, 0.3 h); sphere against ellipsoid; the wider 0.10 Hz bin next to 0.0925.

## What I did not do
- No pictures; I read the ridges from printed tables only.
- No independent account of the storm's pressure or dates, and no buoy periods beyond "20 second".
- No look at the real islands' shadow, and no second reanalysis.
- The ruler was not run through the storm rule, only through the readers.
- The A1 bias formula is checked against my made-up ridges only; I did not estimate w and σ from the real spectra.
- `ridge.out` and `year.out` were made before I added rival fields to `storm_rule`. The later runs (`extra.py`, `null.py`) re-made the same 53 ridges with the same medians (1.700, 0.960, 1.062).

Clock: 01:46:01 UTC start, 01:59:01 UTC at writing.
