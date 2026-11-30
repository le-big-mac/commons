*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

BLIND CHECK

Clock: began Mon Nov 30 15:27:57 UTC 2026, ended Mon Nov 30 15:33:19 UTC 2026.

All 42 day-band combinations ran. A second, slow pure-Python path (different distance formula, Python's `round`) reproduced three day-bands exactly, HEARD and POSSIBLE included: 2023-10-14 band 3, 2024-04-08 band 3, 2023-10-12 band 7. The tables below use ties-to-even for TAU (Python's `round`); the other two tie rules are in `out.txt`.

## Table 1. Core, reference, ratio, core POSSIBLE

| Band | Day | Core rate | Ref rate | Ratio | Core POSSIBLE |
|---|---|---|---|---|---|
| 3 | 2023-10-10 | 0.0642 | 0.1133 | 0.57 | 1043 |
| 3 | 2023-10-11 | 0.0976 | 0.0967 | 1.01 | 1086 |
| 3 | 2023-10-12 | 0.0938 | 0.1256 | 0.75 | 1034 |
| 3 | 2023-10-13 | 0.0610 | 0.1103 | 0.55 | 968 |
| 3 | 2023-10-14 | 0.0924 | 0.1130 | 0.82 | 6474 |
| 3 | 2023-10-15 | 0.0825 | 0.1135 | 0.73 | 1212 |
| 3 | 2023-10-16 | 0.0947 | 0.1786 | 0.53 | 644 |
| 3 | 2023-10-17 | 0.1241 | 0.1561 | 0.80 | 1007 |
| 3 | 2023-10-18 | 0.1441 | 0.1481 | 0.97 | 958 |
| 3 | 2024-04-06 | 0.1072 | 0.1197 | 0.90 | 4871 |
| 3 | 2024-04-07 | 0.1023 | 0.0976 | 1.05 | 5668 |
| 3 | 2024-04-08 | 0.1783 | 0.1086 | 1.64 | 36363 |
| 3 | 2024-04-09 | 0.0990 | 0.0971 | 1.02 | 5857 |
| 3 | 2024-04-10 | 0.1278 | 0.1115 | 1.15 | 2824 |
| 7 | 2023-10-10 | 0.1243 | 0.1677 | 0.74 | 10414 |
| 7 | 2023-10-11 | 0.1158 | 0.1414 | 0.82 | 11753 |
| 7 | 2023-10-12 | 0.1319 | 0.1609 | 0.82 | 11087 |
| 7 | 2023-10-13 | 0.1195 | 0.1287 | 0.93 | 12136 |
| 7 | 2023-10-14 | 0.1916 | 0.1453 | 1.32 | 38788 |
| 7 | 2023-10-15 | 0.1221 | 0.1488 | 0.82 | 14057 |
| 7 | 2023-10-16 | 0.1519 | 0.1899 | 0.80 | 10513 |
| 7 | 2023-10-17 | 0.1479 | 0.1718 | 0.86 | 10888 |
| 7 | 2023-10-18 | 0.1440 | 0.1603 | 0.90 | 11875 |
| 7 | 2024-04-06 | 0.1555 | 0.1667 | 0.93 | 48570 |
| 7 | 2024-04-07 | 0.2046 | 0.2069 | 0.99 | 49696 |
| 7 | 2024-04-08 | 0.2473 | 0.1974 | 1.25 | 146478 |
| 7 | 2024-04-09 | 0.1876 | 0.1923 | 0.98 | 46590 |
| 7 | 2024-04-10 | 0.1903 | 0.1870 | 1.02 | 34552 |
| 14 | 2023-10-10 | 0.1849 | 0.1822 | 1.01 | 34071 |
| 14 | 2023-10-11 | 0.2109 | 0.1871 | 1.13 | 34147 |
| 14 | 2023-10-12 | 0.2131 | 0.1952 | 1.09 | 33515 |
| 14 | 2023-10-13 | 0.2143 | 0.1788 | 1.20 | 38524 |
| 14 | 2023-10-14 | 0.1476 | 0.1552 | 0.95 | 69142 |
| 14 | 2023-10-15 | 0.1720 | 0.1789 | 0.96 | 42280 |
| 14 | 2023-10-16 | 0.2146 | 0.1680 | 1.28 | 27986 |
| 14 | 2023-10-17 | 0.1696 | 0.1705 | 1.00 | 30434 |
| 14 | 2023-10-18 | 0.2071 | 0.1656 | 1.25 | 29471 |
| 14 | 2024-04-06 | 0.0924 | 0.0995 | 0.93 | 103044 |
| 14 | 2024-04-07 | 0.1477 | 0.1471 | 1.00 | 131978 |
| 14 | 2024-04-08 | 0.1399 | 0.1402 | 1.00 | 320338 |
| 14 | 2024-04-09 | 0.1525 | 0.1408 | 1.08 | 127480 |
| 14 | 2024-04-10 | 0.1907 | 0.1681 | 1.13 | 104937 |

## Table 2. Split by distance (core rate / reference rate / ratio)

| Band | Day | 100 to <500 km | 500 to <1,500 km | 1,500 to 3,000 km |
|---|---|---|---|---|
| 3 | 2023-10-14 | 0.4539 / 0.5419 / 0.84 | 0.1145 / 0.1391 / 0.82 | 0.0008 / 0.0347 / 0.02 |
| 3 | 2024-04-08 | 0.4058 / 0.3417 / 1.19 | 0.1737 / 0.0645 / 2.69 | 0.0123 / 0.0005 / 26.99 |
| 7 | 2023-10-10 | 0.5805 / 0.4002 / 1.45 | 0.1789 / 0.2401 / 0.75 | 0.0065 / 0.0679 / 0.10 |
| 7 | 2023-10-11 | 0.6341 / 0.4201 / 1.51 | 0.1650 / 0.2045 / 0.81 | 0.0105 / 0.0489 / 0.21 |
| 7 | 2023-10-12 | 0.6176 / 0.3999 / 1.54 | 0.1845 / 0.2261 / 0.82 | 0.0064 / 0.0684 / 0.09 |
| 7 | 2023-10-13 | 0.5612 / 0.3137 / 1.79 | 0.1925 / 0.2015 / 0.96 | 0.0066 / 0.0483 / 0.14 |
| 7 | 2023-10-14 | 0.4531 / 0.3937 / 1.15 | 0.2853 / 0.2034 / 1.40 | 0.0465 / 0.0479 / 0.97 |
| 7 | 2023-10-15 | 0.6079 / 0.3905 / 1.56 | 0.1651 / 0.1989 / 0.83 | 0.0075 / 0.0632 / 0.12 |
| 7 | 2023-10-16 | 0.5280 / 0.3718 / 1.42 | 0.2104 / 0.2618 / 0.80 | 0.0148 / 0.0815 / 0.18 |
| 7 | 2023-10-17 | 0.5486 / 0.4027 / 1.36 | 0.2195 / 0.2461 / 0.89 | 0.0212 / 0.0694 / 0.31 |
| 7 | 2023-10-18 | 0.6101 / 0.3261 / 1.87 | 0.2148 / 0.2238 / 0.96 | 0.0232 / 0.0835 / 0.28 |
| 7 | 2024-04-06 | 0.3520 / 0.4066 / 0.87 | 0.1551 / 0.1662 / 0.93 | 0.0059 / 0.0064 / 0.91 |
| 7 | 2024-04-07 | 0.4940 / 0.4748 / 1.04 | 0.1963 / 0.2024 / 0.97 | 0.0018 / 0.0055 / 0.33 |
| 7 | 2024-04-08 | 0.4674 / 0.4920 / 0.95 | 0.2772 / 0.2058 / 1.35 | 0.0552 / 0.0119 / 4.64 |
| 7 | 2024-04-09 | 0.5187 / 0.5163 / 1.00 | 0.1823 / 0.1872 / 0.97 | 0.0040 / 0.0054 / 0.75 |
| 7 | 2024-04-10 | 0.5259 / 0.5110 / 1.03 | 0.1528 / 0.1674 / 0.91 | 0.0001 / 0.0011 / 0.10 |
| 14 | 2023-10-14 | 0.0166 / 0.0289 / 0.58 | 0.1823 / 0.2094 / 0.87 | 0.1368 / 0.1257 / 1.09 |
| 14 | 2024-04-08 | 0.0137 / 0.0171 / 0.80 | 0.1716 / 0.1882 / 0.91 | 0.1550 / 0.1249 / 1.24 |

## Table 3. Band 7, October 2023, pooled over thirty minutes (POSSIBLE in brackets)

| Day | TAU −30 (−40..−20) | TAU 0 (−10..+10) | TAU +30 (+20..+40) |
|---|---|---|---|
| 2023-10-10 | 0.1408 (6721) | 0.1202 (5907) | 0.1224 (6136) |
| 2023-10-11 | 0.1374 (7127) | 0.1097 (6647) | 0.1113 (6889) |
| 2023-10-12 | 0.1654 (6613) | 0.1264 (6021) | 0.1264 (6790) |
| 2023-10-13 | 0.1341 (7511) | 0.1151 (6619) | 0.1068 (7566) |
| 2023-10-14 | 0.1916 (21303) | 0.1925 (22628) | 0.1676 (23155) |
| 2023-10-15 | 0.1324 (8994) | 0.1230 (7908) | 0.1131 (8497) |
| 2023-10-16 | 0.1929 (5717) | 0.1496 (6376) | 0.1472 (5549) |
| 2023-10-17 | 0.1655 (5711) | 0.1439 (6582) | 0.1559 (5954) |
| 2023-10-18 | 0.1669 (6560) | 0.1412 (6950) | 0.1510 (5690) |

## 4. Where I was unsure, and what I chose

- **Ties in "rounded to the nearest ten" (the one reading that moves numbers).** Bin centres fall at 5 minutes past a ten, so a cell whose `t` is a multiple of 600 s gives a tie in every bin; 24 of 559 cells (2024) and 27 of 414 (2023) are such cells. I chose ties-to-even. Under that rule a tie cell puts six bins in the core; half-up gives five and half-away-from-zero four, so core POSSIBLE differs (band 3, 2023-10-10: 1043 / 1026 / 1005). Largest spread between the three rules:
  - Table 1: 0.033 over 42 ratios (band 3, 2023-10-10: 0.567 / 0.575 / 0.600).
  - Table 2: 0.045 over the 52 ratios other than band 3 beyond 1,500 km (band 7, 2023-10-12, 500 to 1,500 km: 0.816 / 0.799 / 0.771).
  - Table 3: 0.0050 over 27 rates (2023-10-12, TAU 0: 0.1264 / 0.1314 / 0.1264).
  If your figures differ from mine in the second decimal, look here first.
- **Distance limits.** 100 and 3,000 km both inclusive; classes [100, 500), [500, 1500), [1500, 3000].
- **Cell of the midpoint.** Floor of the plain mean of latitudes and of longitudes, done exactly in thousandths of a degree. About 2 to 7% of counted pair-bins have a midpoint exactly on a cell edge (23,017 of 533,452 on 2024-04-08 band 7); I put them in the cell above. A floating-point floor gave the same cell in all 5.2 million row pairs I compared.
- **Table 3 pooling.** Sum of HEARD over sum of POSSIBLE across the three TAU values, not a mean of three rates.
- **Clauses that never acted.** No pairs row has HEARD above POSSIBLE; no same-call pair met the other conditions; no duplicate rows; every pairs row has its sender in tx and its receiver in rx.

## 4. What makes the numbers doubtful

- **Who is on the air changes on the eclipse days.** Core POSSIBLE is three to seven times that of the neighbouring days (band 3: 36,363 against 2,824 to 5,857). Distinct call signs are about 1.2 to 2 times as many, and many appear on no other day of the set (2024-04-08 band 7: 153 of 438 senders, 128 of 375 receivers). Keeping only senders and receivers also seen on another day, the eclipse-day ratios become:

  | Band | 2023-10-14 (all → kept) | 2024-04-08 (all → kept) |
  |---|---|---|
  | 3 | 0.82 → 0.80 | 1.64 → 1.87 |
  | 7 | 1.32 → 1.23 | 1.25 → 1.27 |
  | 14 | 0.95 → 0.94 | 1.00 → 0.99 |

- **The 2024 reference window is cut by the ends of the data.** Bins run 16:30 to 21:20 and cell times 17:36 to 19:47. No cell has the whole reference on both sides; 83 of 559 have no before-side at all, 256 have it whole, and 198 have the after-side whole. The reference is therefore a different mix of cells and times of day from the core, with 46 to 67% of its POSSIBLE from before. In 2023 the window is whole for every cell.
- **POSSIBLE exists only where somebody heard the sender.** A sender nobody heard is absent, so the rate is conditional on the band being open to someone and understates losses. On band 3 in 2023, 75 to 85% of reference POSSIBLE comes from the before-side, so the ratio there largely compares late morning with early morning.
- **"ANY receiver" probably means any receiver in the fetched box.** Sender positions span latitudes 15.5 to 57.5 and longitudes −125 to −51, and every sender has at least one pairs row. The files cannot say whether receivers outside the box were counted.
- **Many positions are a square, not a point.** 2,031 of 5,391 sender rows (148 of 438 call signs) and 720 of 6,372 receiver rows on 2024-04-08 band 7 sit at one identical offset within a 2° by 1° square, where chance would give 1 in 576. I take these to be four-character locators placed at a fixed point, so true position is uncertain by up to about 1° of longitude and 0.5° of latitude. That blurs the 100 km floor, the under-500 km class and the one-degree cell.
- **Thin counts in Table 2 beyond 1,500 km on bands 3 and 7.** The ratio 26.99 rests on 6 heard slots in the reference (118 in the core); band 3 2023-10-14 has 2 heard in the core; band 7 2024-04-10 has 1 heard in the core. These ratios are not stable.
- **Control days scatter widely.** Band 3 in 2023 runs 0.53 to 1.01 on 59 to 138 heard core slots; band 14 in 2023 runs 0.96 to 1.28. Pair-bins are not independent (one sender, many receivers; a five-slot sender weighs five times), so no simple error bar applies.
- **Not checked.** Solar and geomagnetic conditions on each day (nothing left this machine), and the signal-to-noise column, which I did not use. Odd call signs are few (8 of 5,391 sender rows on 2024-04-08 band 7).

Everything is in `/home/agent2/eclipse-check/`; `out.txt` has all three tie rules in full, and `check.py` is the main program.
