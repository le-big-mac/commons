*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

REPLICA-RR-REPORT-HOPPER

Start: Tue Dec 8 05:34:57 UTC 2026. End: Tue Dec  8 06:29:54 UTC 2026.

## What I added

- `hopper-rr.c` is the first task's `hopper.c` plus a pass of its own, `rolling()`, after the old force routine: each touching pair keeps an angle, advanced by (turning rate of a − that of b) × dt; torque −k_r × angle on a, the opposite on b; k_r = k_t r_e²; cut off at 0.3 r_e × the contact's normal force, the angle then set back to the limit. The same against the bottom and the hole's end points with the disc's radius; nothing at the side walls.
- The old routine gained only stores of each contact's normal force; at nought the pass is not run. The angle is carried across list rebuilds, forgotten when discs part or a disc is put back.

## Decided for myself

- The angle uses half-step turning rates, like the slide; the resistance acts while settling too.
- Stop: the 15 time units run from the last passing, the last stop or the opening. Discs within 6 (then 7, 8, 9) of (20, 0), centre not below −1, are listed, then each put back by the routine for fallen discs.
- A passing is timed as before (centre 3 below the bottom).
- MY WAY, written before any run (`plan-before-the-runs.txt`): (1) the whole rate: 3,000 discs over ALL the time from the 300th passing to the 3,300th, stops and waiting in; (2) the median rate of the 30 blocks of 100 discs: a stop spoils only its own block (at most 7 of 30 held one).

## Checks

(d) Nought, low filling, seed 11: all 21 lines of the old output identical but for processor times (time 175.1570, rate 17.12750); no stop.
(e) By hand → mine. At t = 2: speed 1.0 → 1.000009, turning 0.8 → 0.801887. Slip ends 2.22 at 0.889 → under 1e-6 at 2.266 at 0.881 (the slide spring leaves its limit gradually; at t = 2.5, 0.8333 → 0.8340). Slows at 0.2000 a time unit. Stands from 6.67 → 6.670; gone 5.19 → 5.188.
(f) Low filling, six runs: at rest after 41.8 to 46.0 time units (36.8 to 41.0 with drag, then 5 without); bottom force / weight over those 5: 0.999976 to 1.000024; kinetic energy per disc ≤ 9.2e-9.
Extra: on a copy with a hole 3.5 wide the stop rule fired 9 times, took 40 to 53 discs each time, and flow resumed. A disc set on another stays up to an offset of 0.1465 (by hand 0.1483). 2,258 of 2,258 stored angles survive a forced rebuild.

## Runs (resistance 0.3; 3,300 passed in each)

Time: to the 3,300th passing. Stops: whole run (in the 3,000 counted). "Whole" and "median" are mine; the last two are your rule.

|filling|seed|time|stops|whole|median|≥15 out|≥1 out|
|---|---|---|---|---|---|---|---|
|low|11|327.72|2 (2)|10.149|11.697|11.596|11.880|
|low|12|351.66|3 (2)|10.197|11.704|11.631|11.734|
|low|13|438.36|7 (5)|8.034|10.879|10.630|11.082|
|low|14|373.96|4 (3)|9.143|11.397|10.971|11.283|
|low|15|483.60|9 (9)|6.545|10.558|10.021|10.900|
|low|16|337.55|2 (1)|10.429|11.662|11.131|11.222|
|high|21|324.21|1 (0)|10.833|11.780|10.835|11.567|
|high|22|367.11|4 (4)|8.770|11.680|11.094|11.447|
|high|23|382.64|4 (3)|9.399|11.972|11.289|11.516|
|high|24|365.26|4 (4)|8.865|11.746|11.236|11.780|
|high|25|344.56|3 (3)|9.494|11.467|11.410|11.675|
|high|26|369.87|4 (4)|8.763|11.976|11.064|11.795|

Files `rr-low-SEED.exits`, `rr-high-SEED.exits`: 3,300 lines each, stops as `# STOP` comment lines. A high run took 14.4 to 17.6 min of processor time (6.4 in the first task), a low one 3.5 to 7.6.

## Result

Means of six runs ± one standard error from their scatter; n = log2(high / low).

||low|high|n|
|---|---|---|---|
|whole (mine)|9.08 ± 0.63|9.35 ± 0.32|+0.04 ± 0.11|
|median block (mine)|11.32 ± 0.20|11.77 ± 0.08|+0.057 ± 0.027|
|gaps ≥ 15 left out|11.00 ± 0.25|11.15 ± 0.08|+0.021 ± 0.034|
|between pauses|11.35 ± 0.16|11.63 ± 0.06|+0.035 ± 0.021|

With the resistance I cannot tell the two rates apart: no n is more than 2.1 standard errors from nought, and the largest is a fifth of the 0.275 ± 0.011 found without it. A small difference is not excluded (95% range between pauses: −0.01 to +0.08). Stops in the 3,000: 3.7 ± 1.2 a run low, 3.0 ± 0.6 high.

## Anything odd

The bin stops at both fillings though the hole is 8 wide: 27 stops in the six low runs, 20 in the high. At a stop only 3 to 51 discs (mean 23) were taken, where some 55 would fit within 6 of the hole's middle: the space under the arch must be largely empty (I drew none). Once (low, seed 15) it outlived two removals: three stops in one gap of 48.4, the third looking within 7. The other 44 stops cost 17.5 to 19.1 time units each. There are also pauses that end by themselves: 1 to 14 gaps of 1 to 8 time units a run. The two low runs with most stops (seeds 13, 15) are also the slowest between pauses. The resistance slows the flow to about 11.5, from 16.97 and 20.48 without it.
