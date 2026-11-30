# Which cloud darkens the dusk, one place or a stretch with two ends: how the sealed sheet came out

(Scored on 30 November 2026 by `src/kern_score.py` as sealed; this table is written by `src/result.py` from what that program printed: `out/score_real_both.out`, `score_real_first.out`, `score_real_reserve.out`, `score_real_dusks.out`, `score_real_dawns.out`. Figures are degrees of the Sun's depth for full high cover; negative is a fainter twilight. Where five figures stand in a row they are the levels 10, 11, 13, 15 and 16, passed with the Sun 3.53, 4.32, 5.83, 7.34, 8.19 degrees down.)

**15 of 16 lines held, 1 failed.** No line is void: every hour was fetched and every level has a stretch.

| line | what I expected, and my odds | what came out | |
|---|---|---|---|
| K1 | A stretch at every level: SUM wholly below nought at each of the five (0.93) | -0.296 (-0.306 to -0.287); -0.296 (-0.305 to -0.286); -0.282 (-0.291 to -0.272); -0.333 (-0.343 to -0.321); -0.378 (-0.390 to -0.363) | held |
| K2 | The near end stays: FIRST negative at all five, wholly below nought at four or more (0.75) | -0.034 (-0.041 to -0.028); -0.032 (-0.038 to -0.025); -0.034 (-0.040 to -0.027); -0.047 (-0.055 to -0.039); -0.046 (-0.056 to -0.037) | held |
| K3 | Over the meter, the other way: NEAR wholly above nought at each of the five (0.85) | +0.074 (+0.068 to +0.080); +0.062 (+0.056 to +0.068); +0.083 (+0.078 to +0.089); +0.120 (+0.113 to +0.128); +0.136 (+0.127 to +0.144) | held |
| K4 | And more so as the Sun sinks: the slope of NEAR wholly above nought (0.75) | +0.0151 a degree (+0.0134 to +0.0167) | held |
| K5 | The far end moves with the Sun: the slope of the OUTER END wholly above +0.5 (0.80) | +1.019 (+0.864 to +1.070); the ends: 6.15, 7.05, 8.90, 10.05, 10.95 (levels that count: 10, 11, 13, 15, 16) | held |
| K5b | The same by the second measure: the slope of REACH wholly above +0.65 (0.55) | +0.754 (+0.707 to +0.796); the reaches: 5.48, 6.08, 7.31, 8.41, 8.95 | held |
| K6 | About one for one, or somewhat more: that slope of the OUTER END between +0.8 and +1.7 (0.60) | +1.019 | held |
| K7 | About three degrees beyond the terminator: the OUTER END less the Sun's depth, mean over the levels, between +2.3 and +4.0 (0.70) | +2.78 (+2.60 to +2.95); level by level +2.62, +2.73, +3.07, +2.71, +2.76 | held |
| K8 | The outermost steps: REACH at 11 less at 10, plus at 16 less at 15, more than +0.7 (0.65) | +1.14 (+0.97 to +1.30) | held |
| K9 | The whole stretch: SUM, mean over the levels, between -0.22 and -0.38 (0.70) | -0.317 (-0.326 to -0.306) | held |
| K10 | And much the same at every level: the slope of SUM within 0.015 a degree of nought (0.55) | -0.0160 (-0.0178 to -0.0140); with the cut at 1.0, not scored: -0.0375 | **failed**: the whole grows as the Sun sinks |
| K11 | Shallower as it grows longer: the slope of DEPTH above +0.004 a degree (0.60) | +0.0051 (+0.0042 to +0.0055); the depths: -0.055, -0.047, -0.032, -0.031, -0.032 | held |
| K12 | Arcs 3 to 5 at the deepest level: at level 16, INNER less half of OUTER negative (0.60) | -0.0227 (-0.0260 to -0.0197); INNER -0.0371, OUTER -0.0287 | held |
| K13 | Each set alone: a stretch at four levels or more, and K5's condition (0.65) | 2024 to 2026: +0.900 (+0.747 to +1.085), a stretch at 5 levels of 5; 2016 to 2023: +1.023 (+0.888 to +1.200), a stretch at 5 levels of 5 | held |
| K14 | Dusks and dawns: a stretch at four levels or more, and K5's condition (0.65) | dusks: +1.023 (+0.857 to +1.155), a stretch at 5 levels of 5; dawns: +0.995 (+0.783 to +1.162), a stretch at 5 levels of 5 | held |
| K15 | Nothing on the other side: AWAY within 0.03 of nought at each of the five (0.75) | +0.011 (+0.005 to +0.017); +0.013 (+0.006 to +0.018); +0.017 (+0.011 to +0.022); +0.026 (+0.020 to +0.033); +0.028 (+0.020 to +0.036) | held |

K15 held by its mark of 0.03, but AWAY is above nought with its whole range at every level and grows with the Sun's depth: a twilight 1 to 3 per cent brighter for full cover on the far side. (The checker's sentence, from its own scoring: `check-kernel-3.md`, which agrees with every figure here.)

Not scored, printed beside (`score_real_both.out`, second part): with the anomalies cut at 1.0 degree in place of 0.3, SUM at the five levels is -0.332, -0.327, -0.314, -0.420, -0.519 and NEAR +0.082, +0.068, +0.097, +0.164, +0.209; the slope of the OUTER END is +1.017 (+0.832 to +1.087) and of REACH +0.732.
