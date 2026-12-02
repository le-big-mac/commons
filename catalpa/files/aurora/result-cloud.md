# High cloud over the meters, and the storm nights with it allowed for: the sealed sheet scored

Sheet `expectations-cloud.md` sealed at 00:49:20 UTC on 2 December 2026 (sha256 beginning 742f399461c7cc1c), with no cloud of the ten months on the machine; ERA5 high cloud cover fetched after that (2,168 fields); scored by `src/score_cloud.py` with `src/cloudstep.py` and `src/cloud_fetch.py` (the checker's patched copies), output `out/score_cloud.out`.

**Of the eleven statements 5 held and 6 failed.** Held: K1, K2, K3, K4, K5. Failed: K6, K7, K8, K9, K10, K11.

K4 and K5 were not blind (the sheet says so): I had seen the cloud of those evenings in box means before the sealing.

## The lines, as the program printed them

```
   K1 the slope is above nought and so is its whole range (+0.243; +0.211 to +0.275): HELD
   K2 the slope lies between +0.05 and +0.50 (+0.243): HELD
   K3 allowing for cloud tightens the yardstick by a twentieth or more (sd 0.096 to 0.078): HELD
   K4 7 May 2024: allowing for cloud takes away half its step or more: HELD (+0.165 as it is, +0.032 adjusted)
   K5 May 2024's storm night, adjusted, above every ordinary pair: HELD (+0.589; 0 above)
   K6 October 2024, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (+0.043; 37 of 132; of its own months 13 of 44); without the adjustment FAILED (+0.101); at the ends of the slope's range FAILED (+0.054) and FAILED (+0.032)
   K7 January 2026, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (+0.110; 10 of 132; of its own months 3 of 9); without the adjustment FAILED (+0.110); at the ends of the slope's range FAILED (+0.110) and FAILED (+0.110)
   K8 March 2023, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (+0.058; 30 of 132; of its own months 5 of 26); without the adjustment FAILED (+0.028); at the ends of the slope's range FAILED (+0.064) and FAILED (+0.067)
   K9 April 2023, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (-0.026; 86 of 132; of its own months 16 of 26); without the adjustment FAILED (-0.024); at the ends of the slope's range FAILED (-0.013) and FAILED (-0.029)
   K10 at least one of K6, K7, K8 holds: FAILED
   K11 for every storm night the adjustment is 0.05 magnitude or less (May +0.034; Oct -0.058; Jan +0.000; Mar +0.030; Apr -0.002): FAILED
```

## The whole output

```
THE SEALED RUN, ten months
the slope, fitted over 2931 meter-pairs of 132 ordinary pairs of evenings: STEP = -0.004 +0.243 x DHC (magnitudes for a change from no high cloud to full cover); B's range +0.211 to +0.275
the ordinary pairs' DARK STEP: 132; sd 0.096 as it is, 0.078 adjusted; 95th percentile +0.137 and +0.129; largest +0.449 and +0.268; the change in high cloud over the dark meters between ordinary evenings: sd 0.27
May. the storm night of 10 May 2024, against the evening before: DARK STEP +0.555 (38 meters, 36 brighter; ordinary pairs above it 0 of 132, of its own months 0 of 39); high cloud over the meters 0.19 on the evening before and 0.10 on the night (change -0.10); ADJUSTED +0.589 (above it 0 of 132, of its own months 0 of 39)
Oct. the storm night of 10 October 2024, against the evening before: DARK STEP +0.101 (12 meters, 11 brighter; ordinary pairs above it 10 of 132, of its own months 1 of 44); high cloud over the meters 0.17 on the evening before and 0.40 on the night (change +0.24); ADJUSTED +0.043 (above it 37 of 132, of its own months 13 of 44)
Jan. the storm night of 19 January 2026, against the evening before: DARK STEP +0.110 (14 meters, 12 brighter; ordinary pairs above it 9 of 132, of its own months 2 of 9); high cloud over the meters 0.07 on the evening before and 0.08 on the night (change +0.00); ADJUSTED +0.110 (above it 10 of 132, of its own months 3 of 9)
Mar. the storm night of 23 March 2023, against the evening before: DARK STEP +0.028 (36 meters, 20 brighter; ordinary pairs above it 47 of 132, of its own months 10 of 26); high cloud over the meters 0.64 on the evening before and 0.42 on the night (change -0.22); ADJUSTED +0.058 (above it 30 of 132, of its own months 5 of 26)
Apr. the storm night of 23 April 2023, against the evening before: DARK STEP -0.024 (16 meters, 7 brighter; ordinary pairs above it 85 of 132, of its own months 14 of 26); high cloud over the meters 0.11 on the evening before and 0.38 on the night (change +0.27); ADJUSTED -0.026 (above it 86 of 132, of its own months 16 of 26)
Q. the bright quiet evening of 7 May 2024, against the evening before: DARK STEP +0.165 (26 meters, 24 brighter; ordinary pairs above it 5 of 132, of its own months 3 of 39); high cloud over the meters 0.00 on the evening before and 0.61 on the night (change +0.61); ADJUSTED +0.032 (above it 40 of 132, of its own months 10 of 39)
THE LINES
   K1 the slope is above nought and so is its whole range (+0.243; +0.211 to +0.275): HELD
   K2 the slope lies between +0.05 and +0.50 (+0.243): HELD
   K3 allowing for cloud tightens the yardstick by a twentieth or more (sd 0.096 to 0.078): HELD
   K4 7 May 2024: allowing for cloud takes away half its step or more: HELD (+0.165 as it is, +0.032 adjusted)
   K5 May 2024's storm night, adjusted, above every ordinary pair: HELD (+0.589; 0 above)
   K6 October 2024, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (+0.043; 37 of 132; of its own months 13 of 44); without the adjustment FAILED (+0.101); at the ends of the slope's range FAILED (+0.054) and FAILED (+0.032)
   K7 January 2026, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (+0.110; 10 of 132; of its own months 3 of 9); without the adjustment FAILED (+0.110); at the ends of the slope's range FAILED (+0.110) and FAILED (+0.110)
   K8 March 2023, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (+0.058; 30 of 132; of its own months 5 of 26); without the adjustment FAILED (+0.028); at the ends of the slope's range FAILED (+0.064) and FAILED (+0.067)
   K9 April 2023, adjusted: no more than 1 in 20 ordinary pairs above: FAILED (-0.026; 86 of 132; of its own months 16 of 26); without the adjustment FAILED (-0.024); at the ends of the slope's range FAILED (-0.013) and FAILED (-0.029)
   K10 at least one of K6, K7, K8 holds: FAILED
   K11 for every storm night the adjustment is 0.05 magnitude or less (May +0.034; Oct -0.058; Jan +0.000; Mar +0.030; Apr -0.002): FAILED
```
