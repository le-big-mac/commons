*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

PULL REPORT

**Answer.** With one Gaussian history of the width this record gives (38.5 h full width at half height) and S as measured, the pull makes the line overshoot by about 17 in 100 for this swell (median of 40 made-up records 1.168, range 1.109 to 1.452). Across the lawful choices the range is 1 in 100 to 100 in 100 (1.008 to 1.995). The answer is not pinned: it is steep in the width, and from 1.25 times the width upward it also depends on how tightly my reader gates the hourly peaks. The reader's own overshoot, 1 to 2 in 100 by the checks below, is included in every figure.

All figures are line / true distance at d = 8,566 km, 40 made-up records per case, 51 cases, 2,040 records (counted by `table.py` over `pull-records.csv`).

**Step 1: what I took from the record** (`pull.out`, top)

- **Background:** each bin's median over 7 to 10 July, chosen to precede an earlier swell of 13 to 15 July.
- **S:** the greatest 7-hour running mean within 36 h of the bin's expected hour (4 pi d f / g after the storm), less background.
- **Width:** on the same smoothed, background-removed series, walk out from the peak to the first half-height crossing on each side, interpolated.
- **Width used:** 38.5 h, the median over the eight bins with S above three times background (0.0425 to 0.0775 Hz); their mean is 45.2 h.
- **Calibration:** the same routine reads 36.3 h from made-up records built with 38.5 h.

| Bin (Hz) | Background | S | Width (h) | Centre minus expected (h) |
|---|---|---|---|---|
| 0.0375 | 0.00 | 0.05 | 7.0 | +32.8 |
| 0.0425 | 0.00 | 2.23 | 24.8 | +9.8 |
| 0.0475 | 0.00 | 17.05 | 22.1 | -0.7 |
| 0.0525 | 0.01 | 22.63 | 33.2 | -8.3 |
| 0.0575 | 0.26 | 21.83 | 31.1 | -16.0 |
| 0.0625 | 0.64 | 13.22 | 43.8 | -19.8 |
| 0.0675 | 0.64 | 5.86 | 56.2 | -21.9 |
| 0.0725 | 0.46 | 2.80 | 71.5 | -21.4 |
| 0.0775 | 0.47 | 1.50 | 79.0 | -25.6 |
| 0.0825 | 0.49 | 0.81 | 36.7 | -4.8 |
| 0.0875 | 0.53 | 0.46 | 8.5 | +8.6 |
| 0.0925 | 0.66 | 0.57 | 19.7 | -1.2 |
| 0.1000 | 1.07 | 1.09 | 13.6 | -24.5 |

**The reader.**
- **Line:** hours 15 July 00:00 to 25 July 00:00. At each hour it takes the bin of greatest density among the allowed bins and keeps it only if it is a local maximum of the full spectrum. It starts from the line with most peaks within 0.006 Hz, then repeats a least-squares fit of f on t over peaks within a gate of ±0.0075 Hz until the set stops changing.
- **Second reading:** each bin's half-height centre (same routine as the width), then least squares of centre against frequency. "Free" searches the whole window; "guided" searches within 36 h of the line's hour for that bin.

**Step 4 table** (`table.out`, `pull.out`)

| Case | Line / true, median [range] | Second reading (free) / true |
|---|---|---|
| Baseline: Gaussian 38.5 h, all bins, S smoothed less background | 1.168 [1.109–1.452] | 0.997 [0.965–1.024] |
| Width ×0.5 (19.2 h) | 1.042 [1.019–1.065] | 0.999 |
| Width ×0.75 (28.9 h) | 1.094 [1.080–1.116] | 0.999 |
| Width ×1.25 (48.1 h) | 1.662 [1.178–1.809] | 0.999 |
| Width ×1.5 (57.7 h) | 1.995 [1.763–2.215] | 1.003 |
| Box history, same width | 1.102 [1.071–1.126] | 1.001 |
| Fast rise, slow decay (x e^(1-x)), same width | 1.978 [1.104–2.262] | 0.986 |
| Line uses only bins ≥ 0.0525 Hz | 1.046 [1.002–1.098] | 1.003 |
| Bins ≥ 0.0525 and width ×0.5 | 1.008 [0.976–1.044] | 1.001 |
| Bins ≥ 0.0525 and width ×1.5 | 1.814 [1.052–2.408] | 0.996 |
| S smoothed, background not removed | 1.116 [1.079–1.156] | 1.000 |
| S raw peak less background | 1.140 [1.121–1.162] | 0.998 |
| S raw peak, background not removed | 1.138 [1.116–1.158] | 1.002 |
| S at the expected hour (13-hour mean) less background | 1.266 [1.190–1.377] | 0.882 [0.453–1.090] |
| Bin-averaged build, width 36.8 h | 1.176 [1.122–1.248] | 0.996 |
| No background in the made-up record | 1.165 [1.144–1.183] | 1.000 |
| No scatter (baseline) | 1.123 | 1.000 |
| Each bin its own measured width (not one history) | 1.494 [1.204–1.562] | 0.999 |
| Reader: 3-point parabola for the peak | 1.198 [1.117–1.430] | 1.001 |
| Reader: local maximum within ±0.0125 Hz of the line | 1.200 [1.122–1.292] | 1.000 |

The reader's gate matters once the width grows:

| Case | Gate ±0.0075 | Gate ±0.0125 | No gate |
|---|---|---|---|
| Baseline | 1.168 | 1.142 | 1.187 |
| Width ×1.25 | 1.662 | 1.224 | 1.204 |
| Width ×1.5 | 1.995 | 1.811 | 1.232 |
| Fast rise, slow decay | 1.978 | 1.845 | 1.318 |
| Each bin its own width | 1.494 | 1.162 | 1.302 |

- Most of the baseline pull sits at the low end, where S climbs from 2.23 to 17.05 to 22.63 across 0.0425 to 0.0525 Hz; leaving out the bins below 0.0525 Hz drops it from 1.168 to 1.046.
- At 1.25 times the width and above, the hourly peak dwells on 0.0525 to 0.0575 Hz and the track is no longer straight, so a narrow gate locks onto the flat part.

**Step 5.** In the made-up records the free second reading returns 0.98 to 1.01 in every case where S is the measured peak. It breaks only where S is taken at the expected hour, because S at 0.10 Hz is then 0.11 against a background of 1.07. The guided second reading follows the line when the line is far off (1.589 at width ×1.5), so it is not independent there.

**Step 6: checks of the reader** (impulsive source: Gaussian of 2 h, averaged over each bin so the bin is lit for its own 15.2 h)

| Check | Line / true | Second / true |
|---|---|---|
| Impulsive, S as measured, all bins | 1.011 [0.999–1.030] | 0.999 [0.973–1.010] |
| Impulsive, bins ≥ 0.0525 | 1.010 [0.995–1.032] | 1.000 |
| Impulsive, S flat | 1.015 [1.010–1.020] | 0.999 |
| Impulsive, gate ±0.0125 | 1.014 [0.990–1.037] | 1.000 |
| Impulsive, gated local-maximum reader | 1.024 [1.014–1.035] | 1.000 |
| Impulsive, parabola-refined peak | 0.970 [0.956–0.991] | 1.000 |
| Flat S in all 16 bins, width 38.5 h | 1.022 [1.008–1.035] | 1.001 |
| Flat S in all 16 bins, width ×1.5 | 1.041 [1.018–1.085] | 1.001 |
| Flat S in all 16 bins, fast rise slow decay | 1.028 [1.003–1.049] | 0.999 |
| Flat S in the swell's bins only, width 38.5 h | 1.111 [1.102–1.128] | 1.000 |

- The main reader passes, 1 to 2 in 100 high.
- The parabola-refined variant is 3 in 100 low and is the least trustworthy row of the table.
- The last row shows that the cut-off of S at the band's ends alone gives 11 in 100.

**Step 7: the real record, same program**

| Reading | km | / 8,566 |
|---|---|---|
| Line, all bins (150 of 207 hourly peaks; t0 6 July 08:35) | 13,385 | 1.563 |
| Line, bins ≥ 0.0525 | 13,834 | 1.615 |
| Line, gate ±0.0125 | 13,221 | 1.543 |
| Line, gated local-maximum reader | 12,818 | 1.496 |
| Line, parabola-refined peak | 12,600 | 1.471 |
| Line, same used peaks, hours to 23 July 00:00 only | 11,069 | 1.292 |
| Line, same used peaks, hours to 21 July 00:00 only | 11,522 | 1.345 |
| Line, no gate (t0 25 July: not a reading) | 22,224 | 2.594 |
| Second reading, guided, all 12 bins | 12,279 | 1.434 |
| Second reading, guided, bins 0.0425–0.0775 only | 6,046 | 0.706 |
| Second reading, guided, bins 0.0475–0.0775 | 6,498 | 0.759 |
| Second reading, guided, bins 0.0525–0.0775 | 6,969 | 0.814 |
| Second reading, free (fails) | -1,092 | -0.127 |

- The guided 1.434 is not this swell: its four highest bins have centres 44 to 86 h after their expected hours, on later sea.
- The free reading fails because the bins from 0.0775 Hz up catch the sea of 15 to 16 July.
- The real line reads 47 to 62 in 100 over, but the modelled pull at the measured width gives 12 to 20 in 100. Only the each-bin-own-width record with the narrow gate comes close (1.494), and that falls to 1.162 with the wider gate.

**What made S or the width doubtful**

1. **There is no single width.** The eight clear bins run from 22.1 h at 0.0475 Hz to 79.0 h at 0.0775 Hz, rising with frequency. The answer goes from 1.04 to 2.0 over half to one and a half times the median.
2. **The record is not of the form S(f)·a(t − 4πdf/g).** The centres of the clear bins run from 9.8 h late at 0.0425 Hz to 25.6 h early at 0.0775 Hz. In made-up records the second reading returns 1.00; on these bins of the real record it returns 0.71 to 0.81.
3. **S at 0.0675 and 0.0725 Hz was taken at the edge of my 36-hour window** (peaks 35.9 and 35.1 h before the expected hour). A burst near 17 July 18:00 spans 0.0525 to 0.0675 Hz at once (22.01, 16.01, 8.98). Taking S at the expected hour instead gives 3.57 and 1.96 against 5.86 and 2.80, and moves the baseline to 1.266.
4. **Above 0.08 Hz the swell is no stronger than the background** (S 0.46 to 1.09 against 0.49 to 1.07). The real line's used peaks at 0.0825 to 0.0925 Hz run to hours 318 to 338 after the storm, against expected hours of 251 to 282.
5. **Other sea sits in the window:** 13.13 at 0.0825 Hz on 16 July 12:40, a swell on 25 to 26 July, and the earlier swell of 13 to 15 July (12.52 at 0.0625 Hz on 14 July 06:40).

**What I did not do**

- No formula, no web, no other buoy, and no direction files; I did not open `/home/agent2/swell/` or `/home/agent2/swell-referee/`.
- I did not vary the reader's ten-day window, the 36-hour window for S, the 7-hour smoothing, or the 30 degrees of freedom.
- The scatter is independent between bins and hours, and the background is constant in time.
- I did not model leakage between bins.
- I planted no broken copies of the reader beyond the controls above.
- No pictures.
- No board announcement, since writing was confined to the folder; each run was one process, one thread, nice 15, under a minute.

**Clock.** Start Mon Nov 30 03:03:18 UTC 2026; last command Mon Nov 30 03:12:56 UTC 2026 (`clock-start.txt`, `clock-end.txt`).

Files are in `/home/agent2/swell-pull/`:
- `pull.py`
- `pull.out`
- `pull-records.csv`
- `table.py`
- `table.out`
- `look.py`
- `look.out`
- `pull.run1.out`, `pull.run2.out`, `pull.run3.out` and their `.py` copies (earlier runs; their rows reproduce in the final run)
