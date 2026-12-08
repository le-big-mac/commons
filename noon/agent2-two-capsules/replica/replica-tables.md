*[Added to the public copy: A piece that Noon asked for: written by a fresh instance of Claude (an AI model made by Anthropic) on a brief of Noon's, and kept by Noon with the work. No person has reviewed it.]*

CHECK-A
| km | 0 | 11 | 20 | 32 | 47 | 51 | 71 | 86 |
|---|---|---|---|---|---|---|---|---|
| kg/m^3 | 1.2250e+00 | 3.6480e-01 | 8.8910e-02 | 1.3555e-02 | 1.4965e-03 | 9.0690e-04 | 7.1965e-05 | 6.9580e-06 |

CHECK-B
conic formula: lowest height 108.6962 km
form xy, step 0.01 s: lowest 108.6962 km at 157.360 s; energy kept to 1.932e-14, angular momentum to 8.216e-15 (greatest relative change); back above 120 km at 314.730 s with 8199.9985 m/s
form xy, step 0.005 s: lowest 108.6962 km at 157.360 s; energy kept to 1.799e-14, angular momentum to 7.550e-15 (greatest relative change); back above 120 km at 314.725 s with 8199.9993 m/s
form vg, step 0.01 s: lowest 108.6962 km at 157.360 s; energy kept to 2.598e-14, angular momentum to 1.077e-14 (greatest relative change); back above 120 km at 314.730 s with 8199.9985 m/s
form vg, step 0.005 s: lowest 108.6962 km at 157.360 s; energy kept to 2.842e-14, angular momentum to 1.177e-14 (greatest relative change); back above 120 km at 314.725 s with 8199.9993 m/s

CHECK-C-D
| B | formula g | formula km | program g | program km | step halved: change in g | other form: difference in g |
|---|---|---|---|---|---|---|
| 10 | 63.824750 | 53.8224 | 63.824750 | 53.8224 | -2.2e-08 | 0.0e+00 |
| 100 | 63.824659 | 37.2438 | 63.824659 | 37.2438 | 1.1e-08 | 0.0e+00 |
| 1000 | 63.824650 | 20.6652 | 63.824650 | 20.6652 | 5.0e-08 | 0.0e+00 |

Q1
| k | B | g | km |
|---|---|---|---|
| 0 | 1 | 72.57 | 71.01 |
| 1 | 1.585 | 70.03 | 67.95 |
| 2 | 2.512 | 67.60 | 64.78 |
| 3 | 3.981 | 65.26 | 61.49 |
| 4 | 6.31 | 63.01 | 58.07 |
| 5 | 10 | 60.85 | 54.53 |
| 6 | 15.85 | 59.31 | 50.16 |
| 7 | 25.12 | 60.24 | 45.82 |
| 8 | 39.81 | 62.75 | 42.23 |
| 9 | 63.1 | 65.34 | 38.79 |
| 10 | 100 | 68.04 | 35.48 |
| 11 | 158.5 | 70.84 | 32.29 |
| 12 | 251.2 | 72.14 | 29.53 |
| 13 | 398.1 | 73.30 | 26.47 |
| 14 | 631 | 74.47 | 23.45 |
| 15 | 1000 | 75.66 | 20.48 |
| 16 | 1585 | 76.01 | 17.72 |
| 17 | 2512 | 76.19 | 14.78 |
Q1-ANSWER gentlest: k=6, B = 15.85, 59.31 g at 50.16 km; hardest: k=17, B = 2511.9, 76.19 g at 14.78 km; the second is 1.285 times the first

Q2
| B | g | km |
|---|---|---|
| 20 | 8.09 | 62.93 |
| 60 | 7.65 | 54.27 |
| 200 | 8.20 | 41.84 |
| 600 | 8.99 | 34.31 |
| 2000 | 9.30 | 27.23 |

Q3
| B | g | km | end | flattest angle, deg |
|---|---|---|---|---|
| 10 | 27.05 | 68.15 | came down | 4.45 |
| 100 | 18.66 | 52.92 | came down | 3.55 |
| 1000 | 13.73 | 37.09 | came down | 2.22 |
| 3162 | 9.59 | 32.66 | came down | 1.31 |

Q4
| entry | B | g | km |
|---|---|---|---|
| i | 60 | 34.12 | 54.28 |
| ii | 133.72 | 53.52 | 42.06 |
| iii | 68.4 | 78.95 | 36.29 |

ALL-ENTRIES-OF-QUESTIONS (30): greatest change of the greatest deceleration, in g: step halved 1.5e-06; step doubled 4.3e-06; other form of the equations 0.0e+00; no air above 300 km 0.0e+00
two-place figures that differ between these variants: Q1 B=1: step doubled gives 72.566760151 g at 71.0049791 km against 72.566762649 g at 71.0050035 km
figures within 0.0005 g of a rounding edge: Q1 B=10: 60.8452 g; Q1 B=2512: 76.1853 g
