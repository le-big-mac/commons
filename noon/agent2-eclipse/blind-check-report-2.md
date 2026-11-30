*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

BLIND CHECK, SECOND RUN

Clock: began Mon Nov 30 15:42:11 UTC 2026, ended Mon Nov 30 15:43:14 UTC 2026.

`check.py` was run unchanged over all fourteen days. The slow second path again reproduced 2024-04-08 band 3 exactly, and all 81 October arrays are identical to the first run. Tables use ties-to-even for TAU, as before.

One thing is not as you said: the refetched April rows differ slightly from the old ones inside the old window. The core uses only bins from the old window, yet core HEARD/POSSIBLE changed on two of the fifteen day-bands:
- 2024-04-06 band 14: 9523/103044 became 9534/103112 (core rate 0.0924 became 0.0925).
- 2024-04-07 band 14: 19489/131978 became 19493/131988.

The other thirteen are identical. I cannot say why, since the old files are overwritten.

## (1) Table 1, April

| Band | Day | Core rate | Ref rate | Ratio | Core POSSIBLE |
|---|---|---|---|---|---|
| 3 | 2024-04-06 | 0.1072 | 0.1524 | 0.70 | 4871 |
| 3 | 2024-04-07 | 0.1023 | 0.1148 | 0.89 | 5668 |
| 3 | 2024-04-08 | 0.1783 | 0.1199 | 1.49 | 36363 |
| 3 | 2024-04-09 | 0.0990 | 0.1120 | 0.88 | 5857 |
| 3 | 2024-04-10 | 0.1278 | 0.1258 | 1.02 | 2824 |
| 7 | 2024-04-06 | 0.1555 | 0.1741 | 0.89 | 48570 |
| 7 | 2024-04-07 | 0.2046 | 0.2239 | 0.91 | 49696 |
| 7 | 2024-04-08 | 0.2473 | 0.2065 | 1.20 | 146478 |
| 7 | 2024-04-09 | 0.1876 | 0.2056 | 0.91 | 46590 |
| 7 | 2024-04-10 | 0.1903 | 0.2024 | 0.94 | 34552 |
| 14 | 2024-04-06 | 0.0925 | 0.0985 | 0.94 | 103112 |
| 14 | 2024-04-07 | 0.1477 | 0.1454 | 1.02 | 131988 |
| 14 | 2024-04-08 | 0.1399 | 0.1418 | 0.99 | 320338 |
| 14 | 2024-04-09 | 0.1525 | 0.1405 | 1.09 | 127480 |
| 14 | 2024-04-10 | 0.1907 | 0.1693 | 1.13 | 104937 |

The largest spread between the three tie rules over these 15 ratios is 0.013 (band 3, 2024-04-10: 1.016 / 1.021 / 1.029).

## (2) Table 2, April (core rate / reference rate / ratio)

| Band | Day | 100 to <500 km | 500 to <1,500 km | 1,500 to 3,000 km |
|---|---|---|---|---|
| 3 | 2024-04-08 | 0.4058 / 0.3691 / 1.10 | 0.1737 / 0.0739 / 2.35 | 0.0123 / 0.0011 / 11.45 |
| 7 | 2024-04-06 | 0.3520 / 0.3940 / 0.89 | 0.1551 / 0.1782 / 0.87 | 0.0059 / 0.0081 / 0.72 |
| 7 | 2024-04-07 | 0.4940 / 0.4896 / 1.01 | 0.1963 / 0.2242 / 0.88 | 0.0018 / 0.0100 / 0.18 |
| 7 | 2024-04-08 | 0.4674 / 0.4983 / 0.94 | 0.2772 / 0.2204 / 1.26 | 0.0552 / 0.0152 / 3.64 |
| 7 | 2024-04-09 | 0.5187 / 0.5246 / 0.99 | 0.1823 / 0.2089 / 0.87 | 0.0040 / 0.0093 / 0.43 |
| 7 | 2024-04-10 | 0.5259 / 0.5225 / 1.01 | 0.1528 / 0.1921 / 0.80 | 0.0001 / 0.0037 / 0.03 |
| 14 | 2024-04-08 | 0.0137 / 0.0180 / 0.76 | 0.1716 / 0.1884 / 0.91 | 0.1550 / 0.1293 / 1.20 |

Two cells still rest on thin counts:
- Band 3 beyond 1,500 km: the ratio 11.45 rests on 19 heard slots of 17,668 in the reference (118 of 9,586 in the core). It is also where the tie rules spread most (11.45 / 11.51 / 11.56).
- Band 7, 2024-04-10, beyond 1,500 km: 1 heard slot of 9,639 in the core.

## (3) Reference window

Yes: all 559 cells now have every reference bin on both sides; none lacks one. All 45 April files hold the same 49 bins, the first starting 14:30 and the last starting 22:30 (so ending 22:40), with no gaps.

Under ties-to-even, the 24 cells whose `t` is a multiple of 600 s still take only four of the seven reference TAU values on each side. That comes from the rounding rule, not from the ends of the data.

The share of reference POSSIBLE from before the shadow is now 0.28 to 0.55 across the fifteen day-bands; the lowest is band 3 on 2024-04-10 (0.281).

## (4) Eclipse day 2024-04-08, only senders and receivers also seen on another April day

| Band | All: core / ref / ratio | Kept: core / ref / ratio | Kept core POSSIBLE |
|---|---|---|---|
| 3 | 0.1783 / 0.1199 / 1.49 | 0.1671 / 0.1068 / 1.56 | 14556 of 36363 |
| 7 | 0.2473 / 0.2065 / 1.20 | 0.2177 / 0.1789 / 1.22 | 76660 of 146478 |
| 14 | 0.1399 / 0.1418 / 0.99 | 0.1228 / 0.1276 / 0.96 | 173779 of 320338 |

The kept set is larger than in the first run (band 3 kept core POSSIBLE was 13584) because the other days' call lists now cover a longer window. The same script reproduced the October figures unchanged (0.82 / 0.80, 1.32 / 1.23, 0.95 / 0.94).

Everything is in `/home/agent2/eclipse-check/`: first-run outputs are kept in `run1/`, and `out.txt`, `out2.txt`, `out3.txt`, `out6.txt` and `out7.txt` are the second run. The 2024 "reach" line inside `out3.txt` is stale (that script hard-codes the old window); `out6.txt` has the reach computed from the bins actually in the files.
