# Cloud beyond the horizon: how the sealed sheet came out (scored at 06:48 UTC, 30 Nov 2026)

The sheet: `expectations-horizon.md`, sealed 06:28:34 UTC on 30 November 2026 (sha256 36d588a9d72acd5d...). The real
hours were fetched after the sealing (`out/sample_real.log`: 74,243 of 74,243 passages have the reanalysis's cloud;
73,265 the satellites', whose record ends on 31 August 2026; 74,243 the cloud of a day later and of a day earlier).
No void rule applies. What `src/score.py real` printed is `out/score_real.out`.

| line | what it said | what came out | |
|---|---|---|---|
| L1 | terminator less away for high cloud negative, range excludes nought (0.80) | -0.2281 (-0.2386 to -0.2170) | held |
| L2 | the Sun's side between -0.020 and -0.180 (0.55) | -0.2318 (-0.2417 to -0.2208) | **failed**: larger than I allowed |
| L3 | high cloud negative and excluding nought; low cloud within a third of it either side of nought (0.55) | high -0.2185 (-0.2283 to -0.2089); low +0.0146 | held |
| L4 | medium cloud less negative than high (0.70) | medium -0.0271, high -0.2185 | held |
| L5 | negative in dusks alone and in dawns alone (0.55) | dusks -0.2234, dawns -0.2401 | held |
| L6 | negative at each level (0.70) | 12 magnitudes -0.2402, 14 magnitudes -0.2170 | held |
| L7 | negative in each set of meters (0.75) | the sixteen -0.2428, the new -0.2219 | held |
| L8 | the most negative "toward less away" at k from -1 to +1 (0.45) | at k = -1 (-0.2181; k = 0: -0.2166) | held |
| L9 | no slope away (k -2 to +4) more negative than half the most negative toward (0.65) | most negative away +0.0130; toward -0.2032 | held |
| L10 | terminator less sides negative, excluding nought; away less sides nearer nought than half of it (0.60) | -0.1759 (-0.1855 to -0.1668); +0.0248 | held |
| L11 | the satellites' total cloud: terminator less away negative, excluding nought (0.45) | -0.1913 (-0.2072 to -0.1764) | held |
| L12 | that figure nearer nought than fit A's on the same passages (0.70) | -0.1913 against -0.2275 | held |
| L13 | both in one fit: high cloud negative and excluding nought, AND the satellites' range holds nought (0.50) | high -0.1901 (-0.2024 to -0.1779); satellites -0.0667 (-0.0809 to -0.0522) | **failed**: the satellites' cloud adds to the high cloud |
| L14 | the Sun's side negative and excluding nought; the west's side nearer nought (0.65) | Sun's -0.2318; west's +0.0084 (-0.0005 to +0.0180) | held |
| L15 | a day later and a day earlier each nearer nought than half of fit A's figure (0.65) | -0.0292 and -0.0412 against half of -0.2281; with the hour's own cloud in the fit +0.0028 and -0.0069 | held |

Thirteen held, two failed. The clause on what would count against the idea is not met.

Not expected, and in the output: the slope for high cloud AWAY from the Sun is positive, +0.0240 (+0.0165 to
+0.0316) in fit A; low cloud at the terminator goes with a slightly BRIGHTER twilight, +0.0213 (+0.0117 to +0.0309)
in fit B; the satellites' total cloud overhead, +0.0316 (+0.0191 to +0.0433) in fit F. None of these was a line.
