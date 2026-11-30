*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

BLIND CHECK

Clock: began Mon 30 Nov 2026 14:08:32 UTC, ended 14:10:43 UTC. Program `/home/agent2/darby-check/check.py` (output `check.out`), supplement for item 4 `extra.py` (output `extra.out`). Both ran clean; the program asserts 10 distances, 40 arrivals and 80 maxima (40 cells, each with a centred and a trailing mean).

## 1. Fixes and distances

| Fix (UTC) | Lat | Lon | Wind | Pressure | Status |
|---|---|---|---|---|---|
| Darby 11 Jul 18:00 | 14.6 N | 124.3 W | 120 kt | 953 mb | HU |
| Bonnie 5 Jul 12:00 | 15.1 N | 103.8 W | 100 kt | 964 mb | HU |
| Bonnie 8 Jul 00:00 | 17.8 N | 116.1 W | 85 kt | 976 mb | HU |
| Darby 16 Jul 12:00 | 17.7 N | 152.3 W | 40 kt | 1006 mb | TS |

Great-circle distances in km (haversine, R = 6371; the spherical law of cosines agrees to 1e-6 km):

| From | 51004 | 51002 | 51101 |
|---|---|---|---|
| Darby 11 Jul 18:00 | 2995.81 | 3585.14 | 4091.02 |
| Bonnie 5 Jul 12:00 | 5158.65 | 5750.67 | 6143.85 |
| Bonnie 8 Jul 00:00 | 3818.92 | 4410.56 | 4804.23 |
| Darby 16 Jul 12:00 | 24.38 | not asked | not asked |

## 2. Arrivals

Arrival = fix time + distance / (g / (4 pi f)), July 2022 UTC, travel hours in brackets. Group speeds: 12.4905, 11.5653, 10.7677 and 8.4395 m/s.

| From -> buoy | 0.0625 Hz | 0.0675 Hz | 0.0725 Hz | 0.0925 Hz |
|---|---|---|---|---|
| Darby 11 Jul 18:00 -> 51004 | 14 Jul 12:37 (66.62) | 14 Jul 17:57 (71.95) | 14 Jul 23:17 (77.28) | 15 Jul 20:36 (98.60) |
| Darby 11 Jul 18:00 -> 51002 | 15 Jul 01:44 (79.73) | 15 Jul 08:07 (86.11) | 15 Jul 14:29 (92.49) | 16 Jul 16:00 (118.00) |
| Darby 11 Jul 18:00 -> 51101 | 15 Jul 12:59 (90.98) | 15 Jul 20:16 (98.26) | 16 Jul 03:32 (105.54) | 17 Jul 08:39 (134.65) |
| Bonnie 5 Jul 12:00 -> 51004 | 10 Jul 06:43 (114.72) | 10 Jul 15:54 (123.90) | 11 Jul 01:05 (133.08) | 12 Jul 13:47 (169.79) |
| Bonnie 5 Jul 12:00 -> 51002 | 10 Jul 19:53 (127.89) | 11 Jul 06:07 (138.12) | 11 Jul 16:21 (148.35) | 13 Jul 09:17 (189.28) |
| Bonnie 5 Jul 12:00 -> 51101 | 11 Jul 04:38 (136.63) | 11 Jul 15:34 (147.56) | 12 Jul 02:30 (158.50) | 13 Jul 22:13 (202.22) |
| Bonnie 8 Jul 00:00 -> 51004 | 11 Jul 12:56 (84.93) | 11 Jul 19:43 (91.72) | 12 Jul 02:31 (98.52) | 13 Jul 05:42 (125.70) |
| Bonnie 8 Jul 00:00 -> 51002 | 12 Jul 02:05 (98.09) | 12 Jul 09:56 (105.93) | 12 Jul 17:47 (113.78) | 14 Jul 01:10 (145.17) |
| Bonnie 8 Jul 00:00 -> 51101 | 12 Jul 10:51 (106.84) | 12 Jul 19:23 (115.39) | 13 Jul 03:56 (123.94) | 14 Jul 14:08 (158.13) |
| Darby 16 Jul 12:00 -> 51004 | 16 Jul 12:33 (0.54) | 16 Jul 12:35 (0.59) | 16 Jul 12:38 (0.63) | 16 Jul 12:48 (0.80) |

## 3. Time of the largest three-record running mean of the eastward part

Values are in m^2/Hz. The time is that of the middle record of the three (centred mean). With a trailing mean (the record and the two before it) every time is exactly one hour later with the same value, except the two 51002 window (c) cells noted below.

**51004**

| Window | 0.0625 Hz | 0.0675 Hz | 0.0725 Hz | 0.0925 Hz |
|---|---|---|---|---|
| (a) 12 Jul 00:00 – 17 Jul 00:00 | 15 Jul 02:40, 1.0059 | 15 Jul 02:40, 1.4559 | 14 Jul 23:40, 1.0680 | 16 Jul 13:40, 10.8915 |
| (b) 12 Jul 00:00 – 18 Jul 00:00 | 17 Jul 21:40, 2.3587 | 15 Jul 02:40, 1.4559 | 14 Jul 23:40, 1.0680 | 16 Jul 13:40, 10.8915 |
| (c) 11 Jul 00:00 – 15 Jul 12:00 | 15 Jul 02:40, 1.0059 | 15 Jul 02:40, 1.4559 | 14 Jul 23:40, 1.0680 | 13 Jul 05:40, 3.5627 |
| (d) 9 Jul 00:00 – 16 Jul 06:00 | 15 Jul 02:40, 1.0059 | 15 Jul 02:40, 1.4559 | 14 Jul 23:40, 1.0680 | 13 Jul 05:40, 3.5627 |

**51002**

| Window | 0.0625 Hz | 0.0675 Hz | 0.0725 Hz | 0.0925 Hz |
|---|---|---|---|---|
| (a) | 14 Jul 01:40, 1.3012 | 15 Jul 11:40, 0.8151 | 15 Jul 11:40, 0.7283 | 14 Jul 03:40, 4.4541 |
| (b) | 17 Jul 14:40, 2.6556 | 17 Jul 22:40, 1.4183 | 15 Jul 11:40, 0.7283 | 17 Jul 08:40, 5.9812 |
| (c) | 14 Jul 01:40, 1.3012 | 15 Jul 11:40, 0.8151 (see below) | 15 Jul 11:40, 0.7283 (see below) | 14 Jul 03:40, 4.4541 |

In window (c) the two marked maxima sit on the window's last record (15 Jul 11:40), and their centred means use the 12:40 record, which is outside the window. With a trailing mean these two cells become:
- **0.0675 Hz:** 14 Jul 11:40, 0.6303 (the same three records as a centred mean at 14 Jul 10:40).
- **0.0725 Hz:** 15 Jul 11:40, 0.6256 (the same three records as a centred mean at 15 Jul 10:40).

**51101**

| Window | 0.0625 Hz | 0.0675 Hz | 0.0725 Hz | 0.0925 Hz |
|---|---|---|---|---|
| (a) | 14 Jul 20:40, 1.0104 | 15 Jul 23:40, 0.7524 | 14 Jul 16:40, 0.5405 | 14 Jul 15:40, 2.1215 |
| (b) | 14 Jul 20:40, 1.0104 | 15 Jul 23:40, 0.7524 | 14 Jul 16:40, 0.5405 | 14 Jul 15:40, 2.1215 |
| (c) | 14 Jul 20:40, 1.0104 | 14 Jul 20:40, 0.6685 | 14 Jul 16:40, 0.5405 | 14 Jul 15:40, 2.1215 |

There were no ties.

## 4. What makes the numbers doubtful

- **Gaps.** Each buoy has 406 of 408 hourly records for 3–19 July. The same two hours are absent at all three (the step 6 Jul 19:40 -> 22:40). That is before every window, so no maximum is touched. The three kinds have identical record times, with no duplicates and no 999 values in the four bins.
- **Time convention.** Every stamp is hh:40. From memory, not checked against NDBC's documentation (I did not go to the web), this is the end of a 20-minute wave sample, so the sample's middle is about 10 minutes earlier. I applied no shift. The records are hourly, so a peak time is resolved no finer than one hour.
- **Scale.** r1 runs up to 96–98 (medians 68–72), so it is in hundredths and I multiplied by 0.01. Density has two decimals and is exactly 0.00 at 0.0625 Hz in 25 (51004), 38 (51002) and 42 (51101) of the 406 records. Most maxima are only about 0.5–1.5 m^2/Hz.
- **Sign.** alpha1 is the direction waves come from, so density x r1 x sin(alpha1) is positive for waves arriving from the east, travelling westward. I computed it exactly as written; "eastward part" means "from the east". Negative values set to zero at 0.0625 Hz: 122, 85 and 94 of 406 records.
- **Flat tops.** Several maxima have a rival at least 12 hours away at about 90% or more of their height, so the peak time could move by a day:

  | Buoy, bin, windows | Maximum | Rival |
  |---|---|---|
  | 51004, 0.0625, (a)(c)(d) | 15 Jul 02:40, 1.0059 | 13 Jul 15:40, 0.9546 (95%) |
  | 51004, 0.0625, (b) | 17 Jul 21:40, 2.3587 | 17 Jul 07:40, 2.1125 (90%) |
  | 51004, 0.0725, (a)(b)(d) | 14 Jul 23:40, 1.0680 | 15 Jul 18:40, 0.9659 (90%) |
  | 51002, 0.0725, (a)(b) | 15 Jul 11:40, 0.7283 | 16 Jul 10:40, 0.6729 (92%) |
  | 51101, 0.0675, (a)(b) | 15 Jul 23:40, 0.7524 | 14 Jul 20:40, 0.6685 (89%) |
  | 51101, 0.0725, all | 14 Jul 16:40, 0.5405 | 13 Jul 16:40, 0.4811 (89%) |
  | 51101, 0.0925, (b) | 14 Jul 15:40, 2.1215 | 17 Jul 15:40, 1.8787 (89%) |

  The 51101 0.0675 rival becomes the maximum in window (c). Single-record maxima also differ from the running-mean maxima, by up to about a day (51004 0.0625: 14 Jul 03:40 against 15 Jul 02:40).
- **Something else arrives on 17–19 July.** It takes the window (b) maximum at 51004 (0.0625) and 51002 (0.0625, 0.0675, 0.0925). At 51002 the level is still rising past the window's end: 0.0625 Hz reaches 3.894 on 18 Jul 09:40, and 0.0675 Hz reaches 2.208 on 18 Jul 02:40. Those two window (b) times are therefore a rising edge cut by the window, not a peak.
- **Darby itself over 51004.** The 16 Jul 12:00 fix (40 kt) is 24.4 km from the buoy. The 0.0925 Hz maximum in windows (a) and (b), 16 Jul 13:40 at 10.89, is three times anything else in the window and is the storm overhead, not swell from the 11 July fix. Windows (c) and (d) exclude it and give 13 Jul 05:40.
- **Bin width.** The bins are 0.005 Hz wide, so the arrival is a band, not an hour. For Darby 11 Jul 18:00 -> 51004 at 0.0625 Hz the bin edges give 63.96 to 69.29 h, about ±2.7 h, growing in proportion to distance. Adjacent bins' bands touch.
- **A moving source.** Between the 11 Jul 18:00 and 12 Jul 00:00 fixes Darby moves about 172 km westward (about 29 km/h), while the 0.0925 Hz group speed is 30.4 km/h. Waves leaving the next fix would reach 51004 only about 0.3 h later, so at that bin the departure fix is hardly determined by the arrival time. Track positions are given to 0.1 degree (about 11 km, roughly a quarter of an hour of travel).
- **Buoy positions.** They are from the brief; the files carry none to check against.

## Where I was unsure and what I chose

- **Running mean.** "Over three consecutive records" does not say where the mean sits. I placed it on the middle record and also computed the trailing form (see section 3).
- **Window test.** I applied it to the time of the record carrying the mean, so a mean at a window's edge may use one record just outside. This matters only for 51002 window (c). If all three records must lie inside the window, those two cells become 0.0675: 14 Jul 10:40, 0.6303, and 0.0725: 15 Jul 10:40, 0.6256.
- **"Consecutive".** I took it as consecutive in the list of records, whatever the clock step. The only irregular step is on 6 July, outside the windows.
- **"3 July to 19 July".** Taken as 3 Jul 00:00 up to but not including 20 Jul 00:00. This has no effect on any window.
- **"The hour of arrival".** Given as fix time plus travel time, rounded to the nearest minute.
- **Record times.** Used exactly as stamped (hh:40), with no shift to the middle of the sample.
- **Missing values.** A raw 999 in any of the three kinds would set that bin's eastward part to zero. None occurred in these bins and dates.
