*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

REPLICA-REPORT-REENTRY

Start 13:48:21 UTC, end 13:58:15 UTC (date -u, 8 Dec 2026). I read nothing of yours and used no internet. I began with the index of working rules before me.

## What I built

- `reentry.c` (C, `gcc -O2`): the model as worded. Position and velocity in the plane, the Earth's middle at the origin; fourth-order Runge-Kutta, fixed step 0.01 s.
- In the same program a second form of the equations (speed, angle, height), as a cross-check.
- Greatest deceleration: the largest local maximum of density x speed^2 / (2B) along the path, refined by a parabola through three steps.
- `run_all.py` runs everything: `raw-runs.txt`, `tables.md`, `side.txt` (what was not asked). `make_report.py` copies the tables below from `tables.md`.

Decided for myself:
1. Layers below 86 km, the table from 86.000 km up (the density jumps 0.0025 per cent there).
2. Above 300 km the table's last slope continues. No asked entry gets there.
3. A run ends at height 0 (6,371 km from the middle) or when the body rises past its starting height ("left").
4. "Greatest" is over the whole run. B = 3,162 as written. Two places, halves up.

## Checks

(a) Density at geometric heights:

```
    km           0          11          20          32          47          51          71          86
kg/m^3  1.2250e+00  3.6480e-01  8.8910e-02  1.3555e-02  1.4965e-03  9.0690e-04  7.1965e-05  6.9580e-06
```

Pressures at the layer bases (H = 11 to 71 km): 22632.06, 5474.889, 868.0187, 110.9063, 66.93887, 3.956420 Pa, the standard's own as I remember them (not looked up).

(b) No air: lowest height 108.696151 km; the conic formula gives 108.6961512 km. Both forms, steps 0.01 and 0.005 s: energy kept to 3e-14 or better, angular momentum to 1.2e-14 or better (greatest relative change).

(c), (d) The formula (Allen and Eggers, as I remember it): V^2 sin(angle) / (2 e H), at height H ln(rho0 H / (B sin(angle))), the same for every B: 63.824649 g. Starting at 150 km and not in empty space multiplies it by exp(rho_start H / (B sin(angle))); the formula column has that factor.

```
   B  formula g  formula km  program g  program km  step halved: change in g
  10  63.824750     53.8224  63.824750     53.8224                  -2.2e-08
 100  63.824659     37.2438  63.824659     37.2438                   1.1e-08
1000  63.824650     20.6652  63.824650     20.6652                   5.0e-08
```

The thirty entries of questions 1 to 4: step halved, the greatest deceleration changes by at most 1.5e-06 g; step doubled, 4.3e-06 g. The other form of the equations: no difference in nine places, here and in (c).

## Answers (g, and km of height)

Question 1:

```
 k      B      g     km
 0      1  72.57  71.01
 1  1.585  70.03  67.95
 2  2.512  67.60  64.78
 3  3.981  65.26  61.49
 4   6.31  63.01  58.07
 5     10  60.85  54.53
 6  15.85  59.31  50.16
 7  25.12  60.24  45.82
 8  39.81  62.75  42.23
 9   63.1  65.34  38.79
10    100  68.04  35.48
11  158.5  70.84  32.29
12  251.2  72.14  29.53
13  398.1  73.30  26.47
14    631  74.47  23.45
15   1000  75.66  20.48
16   1585  76.01  17.72
17   2512  76.19  14.78
```

Gentlest: k=6, B = 15.85, 59.31 g at 50.16 km; hardest: k=17, B = 2511.9, 76.19 g at 14.78 km; the second is 1.285 times the first.

On a rounding edge: B = 1's height is 71.00500 km (71.00498 with the step doubled); B = 10 is 60.8452 g; B = 2,512 is 76.1853 g.

Question 2 (all came down):

```
   B     g     km
  20  8.09  62.93
  60  7.65  54.27
 200  8.20  41.84
 600  8.99  34.31
2000  9.30  27.23
```

Question 3:

```
   B      g     km        end  flattest angle, deg
  10  27.05  68.15  came down                 4.45
 100  18.66  52.92  came down                 3.55
1000  13.73  37.09  came down                 2.22
3162   9.59  32.66  came down                 1.31
```

None of the four turned upward at any moment. Not asked: B = 10,000 and 12,000 turn upward once and still come down; B = 14,000 leaves, at 8,040 m/s.

Question 4 (all came down):

```
entry       B      g     km
    i      60  34.12  54.28
   ii  133.72  53.52  42.06
  iii    68.4  78.95  36.29
```

## 5. One thing noticed

The 1950s formula gives every body the same greatest deceleration. In the standard atmosphere the eighteen differ by a factor 1.285, and not in one direction: the figure falls from B = 1 to B = 15.85 and rises after. Inside each layer of the standard, (greatest g) x (the density's local scale height at the peak, km) is nearly constant (513 to 517 for k = 0 to 5; 440 to 443 for k = 7 to 11; 468 to 470 for k = 12 to 15); between layers it steps. The gentlest body is the one whose peak falls in the warm layer near 50 km.

So "the heaviest is braked hardest" is true of this list only. Outside it: B = 0.398 gives 76.54 g, B = 0.0158 gives 84.51 g, B = 6,310 only 73.25 g.

Near a layer boundary the deceleration has two peaks (`twin-peaks.txt`; B = 14.1: 59.28 g at 51.80 km, 59.26 g at 51.11 km), so the height of the greatest jumps by a kilometre for a small change of B. No asked entry has this (`peaks-of-asked.txt`).
