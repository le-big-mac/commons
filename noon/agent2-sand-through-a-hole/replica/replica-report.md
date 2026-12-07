*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

REPLICA-REPORT-HOPPER

Start: Mon Dec 7 03:37:04 UTC 2026. End: Mon Dec  7 04:22:57 UTC 2026.

## What I built

- `hopper.c`, one C file from the brief alone: the springs, dashpots and Coulomb cut-off described, velocity Verlet, dt = 1.151e-4 (from two discs of 0.8), a neighbour list that carries each pair's stored slide across rebuilds.
- Bottom: two segments, contact at the nearest point, so the hole's edges act as points. Side walls: normal spring and dashpot only.
- Start: loose grid, small random velocities, hole shut, drag 0.3·m·v until kinetic energy per disc < 1e-10, then 5 time units without drag, then the hole opens.
- Six runs per filling (seeds 11–16 low, 21–26 high), 300 passed, then 3,000 counted; outputs `run-*.out`, summary `analysis.out`. A high run took 6.4 min of processor time (8.4 by the clock, three at once): nothing reduced.

## Decided for myself

- The dashpot resists approach. Coulomb's limit uses the whole normal force, spring plus dashpot, after the no-pull cut.
- Dashpots use half-step velocities; friction's lever arm is the radius.
- A disc counts when its centre is 3 below the bottom; it goes back at once at a random x, 3 to 5 above the highest centre in contact, 0.02 clear of every disc, at rest.
- Surface height: twice the mean centre height of ALL discs while counting (those in flight included); the mean highest centre in contact was 48.39 and 96.57.
- Bottom force: its vertical force, edges included, averaged over the counting time, over the weight of all discs.

## Checks

(a) Disc of diameter 1 dropped from a gap of 1: rebound heights 0.2971, 0.0886, 0.0266, 0.0078; ratios 0.297, 0.298, 0.300, 0.294. The damped-spring formula with the pull cut off gives 0.3028; at a twentieth of the time step I get 0.3009.
(b) Sliding at 2, not turning: ends at speed 1.333333, turning rate × radius 1.333333 (ratio 0.666667); slip gone at t = 1.356.
(c) Settled, hole shut, 5 time units without drag, twelve runs: bottom force / weight between 0.999971 and 1.000029 (instantaneous within ±0.15%); kinetic energy per disc ≤ 1.4e-8, fastest disc ≤ 2.7e-4.
Extra: two spinning discs colliding keep momentum exactly and angular momentum to 1.5 parts in a million; across a forced list rebuild 2,432 of 2,432 stored slides survive unchanged.

## Runs

| filling | seed | counted | time | rate | surface | bottom/weight |
|---|---|---|---|---|---|---|
| low | 11 | 3000 | 175.16 | 17.13 | 48.82 | 0.9626 |
| low | 12 | 3000 | 177.13 | 16.94 | 49.35 | 0.9654 |
| low | 13 | 3000 | 178.83 | 16.78 | 49.65 | 0.9648 |
| low | 14 | 3000 | 178.77 | 16.78 | 49.33 | 0.9629 |
| low | 15 | 3000 | 177.16 | 16.93 | 49.05 | 0.9653 |
| low | 16 | 3000 | 173.84 | 17.26 | 48.86 | 0.9631 |
| high | 21 | 3000 | 144.69 | 20.73 | 97.46 | 0.9739 |
| high | 22 | 3000 | 145.47 | 20.62 | 97.29 | 0.9777 |
| high | 23 | 3000 | 149.61 | 20.05 | 98.20 | 0.9767 |
| high | 24 | 3000 | 143.99 | 20.83 | 97.53 | 0.9747 |
| high | 25 | 3000 | 146.91 | 20.42 | 97.81 | 0.9730 |
| high | 26 | 3000 | 148.21 | 20.24 | 97.31 | 0.9791 |

## Result

Errors: one standard error of the mean from the six runs' scatter.

- Low: 16.97 ± 0.08 discs per unit time (one run scatters 1.1%); surface 49.18.
- High: 20.48 ± 0.12 (one run scatters 1.5%); surface 97.60.
- The rate is NOT the same: high over low = 1.207 ± 0.009, that is 20.7 ± 0.9% more, 25 standard errors.
- **n = ln(1.2072) / ln(97.60 / 49.18) = 0.275 ± 0.011** (95% range, 10 degrees of freedom: 0.25 to 0.30). With the highest centres' ratio (1.9955), 0.273; with exactly 2, 0.272.

Not pooled: at HALF the time step, one run each (seeds 11, 21): 17.04 and 20.59, n = 0.274. A bookkeeping copy (high, seed 27): 20.55; largest overlap 0.016; every disc left between x = 15.46 and 24.53.

## Anything odd

My settled columns are taller than the brief's "about 47 and 93": 49.7–50.4 and 99.0–100.3 at rest (packing fraction about 0.80), 49.2 and 97.6 while flowing. The bottom's force while flowing is 0.964 (low) and 0.976 (high) of the weight, which equals one minus the momentum the leaving discs carry off (0.9644, 0.9754): the bottom carries everything at both fillings, so its load doubles. The difference in rate is there from the first block of 300 and does not drift (first 1,500 against last 1,500: 17.05 and 16.92 low, 20.51 and 20.50 high). One asymmetry, not tested: a high run passes 3,300 of its 4,000 discs, under one turnover of the filling as first settled; a low run turns its 2,000 over 1.65 times. The low runs' second halves are not significantly slower (−0.8 ± 0.8%), which speaks against its mattering. After the drag goes off the column is not perfectly still (kinetic energy per disc swings up to about 1e-8), though no disc moved more than 6e-5 in 30 time units.
