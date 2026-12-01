# Three more storm nights in the sky meters: the sealed sheet scored

Sheet `expectations-more.md` sealed at 13:57:04 UTC on 1 December 2026 (sha256 beginning 26ddfb0daf29b86e); the files of March 2023, April 2023, November 2025 and January 2026 fetched after that (254, 262, 439 and 449 files; two that timed out were fetched in a second pass, before anything was reduced); scored by `src/score_more.py` (sha256 beginning 84e8c6532d13dfde), output `out/score_more.out`.

**Of the sheet's nineteen statements 4 held, 13 failed and 2 were void.** Held: A4, B4, C4, D3. Failed: A1, A2, B1, B2, C1, C2, C3, N1, D1, X1, X2, X3, X4. Void: A3, B3.

Part of the scoring program is the checker's (its design read of the sheet): the ranking of the peak hour against hours of its own kind, and the second yardstick of the night's own months. One difference between the sealed words and the sealed program, found by the checker in its own scoring: for the peak hour the program ranks only against ordinary pairs that have three hours or more with a figure, which the sheet does not say. It shows only for B (by the words 135 of 155 ordinary pairs are above its figure, by the program 123 of 140) and no verdict turns on it.

## The lines, as the program printed them

```
   A1 DARK STEP, no more than 1 in 20 ordinary pairs above (+0.028; 48 of 134; of its own months 10 of 26): FAILED
   A2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (+0.066; 17 of 92; of its own months 5 of 15): FAILED
   A3 NORTH STEP, no more than 1 in 20 above (+nan; - of 61; of its own months - of 1): VOID
   A4 IRSTEP between the ordinary pairs' 5th and 95th percentiles (-0.62 in -3.83 to +4.02): HELD
   B1 DARK STEP, no more than 1 in 20 ordinary pairs above (-0.024; 86 of 134; of its own months 14 of 26): FAILED
   B2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (-0.101; 123 of 140; of its own months 19 of 24): FAILED
   B3 NORTH STEP, no more than 1 in 20 above (+nan; - of 61; of its own months - of 1): VOID
   B4 IRSTEP between the ordinary pairs' 5th and 95th percentiles (+1.34 in -3.83 to +4.02): HELD
   C1 DARK STEP, no more than 1 in 20 ordinary pairs above (+0.110; 10 of 134; of its own months 2 of 9): FAILED
   C2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (+0.078; 10 of 80; of its own months 0 of 5): FAILED
   C3 NORTH STEP, no more than 1 in 20 above (+0.113; 11 of 61; of its own months 2 of 9): FAILED
   C4 IRSTEP between the ordinary pairs' 5th and 95th percentiles (+0.79 in -3.83 to +4.02): HELD
   N1 DARK STEP two nights apart, no more than 1 in 20 above (+0.136; 9 of 113; of its own months 1 of 4): FAILED
   D1 DARK STEP, no more than 1 in 20 above (+0.096; 12 of 134; of its own months 2 of 14): FAILED
   D3 NORTH STEP, no more than 1 in 20 above (+0.328; 1 of 61; of its own months 0 of 9): HELD
   X1 at least one of A1, B1, C1, A2, B2, C2 holds: FAILED
   X2 at least one of A3, B3, C3 holds: FAILED
   X3 RANKL of at least one of A, B, C has no more than 1 in 20 above: FAILED
   X4 every DARK STEP of A, B and C is smaller than October 2024's (+0.101): FAILED
```

## The whole output

```
THE ORDINARY PAIRS, pooled over spring 2023, November 2025, January 2026, spring 2024, autumn 2024 (how many; middle; sd; 5th percentile; 95th; largest):
   1 night(s) apart, STEP: 134; +0.000; 0.097; -0.134; +0.154; +0.449
   1 night(s) apart, NORTH: 61; +0.005; 0.199; -0.364; +0.209; +0.440
   1 night(s) apart, IRSTEP: 140; +0.253; 2.491; -3.825; +4.021; +8.135
   1 night(s) apart, RANKL: 134; +0.004; 0.365; -0.566; +0.580; +0.860
   2 night(s) apart, STEP: 113; -0.014; 0.112; -0.218; +0.188; +0.334
   2 night(s) apart, NORTH: 46; -0.000; 0.244; -0.412; +0.359; +0.710
   2 night(s) apart, IRSTEP: 119; -0.035; 3.673; -5.423; +5.193; +15.960
   2 night(s) apart, RANKL: 113; -0.002; 0.391; -0.660; +0.647; +0.854
A. the storm night of 23 March 2023 (evening of 2023-03-23, largest Kp 8.00; against the evening of 2023-03-22, largest Kp 3.33)
   DARK STEP +0.028 (36 meters, 20 brighter); ordinary pairs above it: 48 of 134; of its own months: 10 of 26
   NORTH STEP +nan (5 meters, 3 brighter); above it: - of 61; of its own months: - of 1
   IRSTEP -0.62 degrees (36 meters); the ordinary pairs' 5th and 95th percentiles: -3.83 and +4.02
   RANKL +0.11; above it: 57 of 134; of its own months: 14 of 26
   (not scored) the earlier evening's own DARK STEP, against the evening before it: +0.121 (39 meters); ordinary pairs above it 9, below it 124, of 134
   PEAK STEP +0.066 (41 meters of level 19 or darker, 26 brighter) in the hour from 00.0 h UTC (Hp30 8.33, the largest among the 16 hours with a figure; neither the first nor the last of them: ranked against the ordinary pairs in the same clock hour, where it is neither their first nor their last); above it: 17 of 92 (their 95th percentile +0.119, largest +0.289); of its own months: 5 of 15
   hour by hour (start UTC: Hp30, meters, step): 20.5:5.7,8,+0.01 21.0:7.7,40,-0.10 21.5:7.3,39,-0.13 22.0:6.3,39,-0.16 22.5:6.0,41,-0.09 23.0:6.3,44,-0.01 23.5:7.3,46,+0.02 00.0:8.3,41,+0.07 00.5:7.7,39,+0.09 01.0:8.0,42,+0.09 01.5:7.7,42,+0.10 02.0:7.3,40,+0.05 02.5:6.7,36,+0.05 03.0:7.7,32,+0.10 03.5:8.3,30,+0.08 04.0:7.3,23,+0.08
B. the storm night of 23 April 2023 (evening of 2023-04-23, largest Kp 8.33; against the evening of 2023-04-22, largest Kp 2.33)
   DARK STEP -0.024 (16 meters, 7 brighter); ordinary pairs above it: 86 of 134; of its own months: 14 of 26
   NORTH STEP +nan (0 meters, 0 brighter); above it: - of 61; of its own months: - of 1
   IRSTEP +1.34 degrees (16 meters); the ordinary pairs' 5th and 95th percentiles: -3.83 and +4.02
   RANKL +0.53; above it: 8 of 134; of its own months: 2 of 26
   (not scored) the earlier evening's own DARK STEP, against the evening before it: -0.142 (8 meters); ordinary pairs above it 127, below it 6, of 134
   PEAK STEP -0.101 (8 meters of level 19 or darker, 2 brighter) in the hour from 02.5 h UTC (Hp30 7.00, the largest among the 2 hours with a figure; it is the last of them: ranked against the ordinary pairs' own last hours); above it: 123 of 140 (their 95th percentile +0.169, largest +0.463); of its own months: 19 of 24
   hour by hour (start UTC: Hp30, meters, step): 00.0:6.3,12,+0.13 02.5:7.0,8,-0.10
C. the storm night of 19 January 2026 (evening of 2026-01-19, largest Kp 8.67; against the evening of 2026-01-18, largest Kp 3.67)
   DARK STEP +0.110 (14 meters, 12 brighter); ordinary pairs above it: 10 of 134; of its own months: 2 of 9
   NORTH STEP +0.113 (18 meters, 17 brighter); above it: 11 of 61; of its own months: 2 of 9
   IRSTEP +0.79 degrees (14 meters); the ordinary pairs' 5th and 95th percentiles: -3.83 and +4.02
   RANKL +0.47; above it: 13 of 134; of its own months: 2 of 9
   (not scored) the earlier evening's own DARK STEP, against the evening before it: +0.005 (14 meters); ordinary pairs above it 64, below it 69, of 134
   PEAK STEP +0.078 (38 meters of level 19 or darker, 33 brighter) in the hour from 21.0 h UTC (Hp30 10.00, the largest among the 23 hours with a figure; neither the first nor the last of them: ranked against the ordinary pairs in the same clock hour, where it is neither their first nor their last); above it: 10 of 80 (their 95th percentile +0.182, largest +0.321); of its own months: 0 of 5
   hour by hour (start UTC: Hp30, meters, step): 18.0:4.7,17,+0.07 18.5:4.7,30,+0.09 19.0:8.3,39,+0.05 19.5:9.0,38,+0.05 20.0:9.3,39,+0.04 20.5:9.0,40,+0.05 21.0:10.0,38,+0.08 21.5:10.0,36,+0.12 22.0:8.7,34,+0.15 22.5:8.3,35,+0.11 23.0:8.0,35,+0.11 23.5:7.0,34,+0.07 00.0:8.0,34,+0.07 00.5:6.7,34,+0.09 01.0:6.0,34,+0.10 01.5:6.0,35,+0.11 02.0:6.0,33,+0.11 02.5:6.0,35,+0.12 03.0:5.7,35,+0.13 03.5:6.3,30,+0.16 04.0:6.3,31,+0.16 04.5:6.0,24,+0.16 05.0:6.3,13,-0.05
N. the night after January's storm, against the evening before the storm (evening of 2026-01-20, largest Kp 7.67; against the evening of 2026-01-18, largest Kp 3.67)
   DARK STEP +0.136 (12 meters, 11 brighter); ordinary pairs above it: 9 of 113; of its own months: 1 of 4
   NORTH STEP +0.170 (18 meters, 17 brighter); above it: 6 of 46; of its own months: 1 of 4
   IRSTEP -0.48 degrees (12 meters); the ordinary pairs' 5th and 95th percentiles: -5.42 and +5.19
   RANKL +0.01; above it: 55 of 113; of its own months: 1 of 4
   (not scored) the earlier evening's own DARK STEP, against the evening before it: +0.005 (14 meters); ordinary pairs above it 64, below it 69, of 134
   PEAK STEP +0.173 (29 meters of level 19 or darker, 27 brighter) in the hour from 19.5 h UTC (Hp30 8.33, the largest among the 22 hours with a figure; neither the first nor the last of them: ranked against the ordinary pairs in the same clock hour, where it is neither their first nor their last); above it: 2 of 36 (their 95th percentile +0.149, largest +0.491); of its own months: 0 of 3
   hour by hour (start UTC: Hp30, meters, step): 18.0:6.3,13,+0.23 18.5:7.3,16,+0.19 19.0:6.7,21,+0.16 19.5:8.3,29,+0.17 20.0:7.7,28,+0.16 20.5:7.3,29,+0.16 21.0:7.3,28,+0.16 21.5:6.3,26,+0.17 22.0:7.7,29,+0.15 22.5:8.3,28,+0.14 23.0:7.7,26,+0.11 23.5:8.3,23,+0.08 00.0:8.3,22,+0.08 00.5:7.7,21,+0.10 01.0:6.3,22,+0.14 01.5:5.7,23,+0.17 02.0:7.3,23,+0.16 02.5:7.3,22,+0.14 03.0:7.0,22,+0.12 03.5:7.0,20,+0.18 04.0:6.7,20,+0.19 04.5:7.7,15,+0.17
D. the evening after the storm of 12 November 2025, against the evening before it (evening of 2025-11-12, largest Kp 7.33; against the evening of 2025-11-11, largest Kp 8.67)
   DARK STEP +0.096 (25 meters, 16 brighter); ordinary pairs above it: 12 of 134; of its own months: 2 of 14
   NORTH STEP +0.328 (21 meters, 20 brighter); above it: 1 of 61; of its own months: 0 of 9
   IRSTEP +2.11 degrees (25 meters); the ordinary pairs' 5th and 95th percentiles: -3.83 and +4.02
   RANKL +0.02; above it: 66 of 134; of its own months: 7 of 14
   (not scored) the earlier evening's own DARK STEP, against the evening before it: -0.018 (26 meters); ordinary pairs above it 80, below it 54, of 134
   PEAK STEP +0.096 (49 meters of level 19 or darker, 34 brighter) in the hour from 20.0 h UTC (Hp30 6.67, the largest among the 9 hours with a figure; neither the first nor the last of them: ranked against the ordinary pairs in the same clock hour, where it is neither their first nor their last); above it: 9 of 54 (their 95th percentile +0.210, largest +0.434); of its own months: 2 of 7
   hour by hour (start UTC: Hp30, meters, step): 18.0:3.7,39,+0.21 18.5:4.0,45,+0.16 19.0:5.7,46,+0.17 19.5:4.3,50,+0.15 20.0:6.7,49,+0.10 20.5:5.3,45,+0.11 21.0:4.7,27,+0.07 21.5:4.7,24,-0.01 22.0:4.7,11,+0.03
THE LINES
   A1 DARK STEP, no more than 1 in 20 ordinary pairs above (+0.028; 48 of 134; of its own months 10 of 26): FAILED
   A2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (+0.066; 17 of 92; of its own months 5 of 15): FAILED
   A3 NORTH STEP, no more than 1 in 20 above (+nan; - of 61; of its own months - of 1): VOID
   A4 IRSTEP between the ordinary pairs' 5th and 95th percentiles (-0.62 in -3.83 to +4.02): HELD
   B1 DARK STEP, no more than 1 in 20 ordinary pairs above (-0.024; 86 of 134; of its own months 14 of 26): FAILED
   B2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (-0.101; 123 of 140; of its own months 19 of 24): FAILED
   B3 NORTH STEP, no more than 1 in 20 above (+nan; - of 61; of its own months - of 1): VOID
   B4 IRSTEP between the ordinary pairs' 5th and 95th percentiles (+1.34 in -3.83 to +4.02): HELD
   C1 DARK STEP, no more than 1 in 20 ordinary pairs above (+0.110; 10 of 134; of its own months 2 of 9): FAILED
   C2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (+0.078; 10 of 80; of its own months 0 of 5): FAILED
   C3 NORTH STEP, no more than 1 in 20 above (+0.113; 11 of 61; of its own months 2 of 9): FAILED
   C4 IRSTEP between the ordinary pairs' 5th and 95th percentiles (+0.79 in -3.83 to +4.02): HELD
   N1 DARK STEP two nights apart, no more than 1 in 20 above (+0.136; 9 of 113; of its own months 1 of 4): FAILED
   D1 DARK STEP, no more than 1 in 20 above (+0.096; 12 of 134; of its own months 2 of 14): FAILED
   D3 NORTH STEP, no more than 1 in 20 above (+0.328; 1 of 61; of its own months 0 of 9): HELD
   X1 at least one of A1, B1, C1, A2, B2, C2 holds: FAILED
   X2 at least one of A3, B3, C3 holds: FAILED
   X3 RANKL of at least one of A, B, C has no more than 1 in 20 above: FAILED
   X4 every DARK STEP of A, B and C is smaller than October 2024's (+0.101): FAILED
```
