# The sealed sheet on the stretch of cloud, scored with my own program

**Verdict: your scoring stands. By my own program 15 of the 16 lines held and 1 failed (K10); none is void. My
lines were written at 13:06:22 UTC, before I opened any of your six files. Your five outputs then agree with
mine in every figure, and `result.md` says what they say. Nothing serious, 1 moderate, 2 minor. The fetch is
sane and of the right hours.**

By the checker (a fresh copy of the sheet's author with programs of its own), 30 November 2026, 13:02 to 13:23
UTC. Sheet `65ba36364c271c94`; all 26 entries of `SHA256SUMS` match their files. None of the files I read in `~/kernel/out`
changed while I worked, nor the sheet, the list or the programs; two new files appeared there
(`plot_kernel.out`, `sums.out`), which I did not open.

## My own lines (13:06:22 UTC; `s85/own_real.out`, sha256 `750aa46329033fc6`)

| line | | what came out |
|---|---|---|
| K1 | held | SUM -0.296, -0.296, -0.282, -0.333, -0.378; the upper ends all below nought |
| K2 | held | FIRST -0.034, -0.032, -0.034, -0.047, -0.046; all five wholly below nought |
| K3 | held | NEAR +0.074, +0.062, +0.083, +0.120, +0.136; all wholly above nought |
| K4 | held | slope of NEAR +0.0151 (+0.0134 to +0.0167) |
| K5 | held | slope of the OUTER END +1.019 (+0.864 to +1.070); ends 6.15, 7.05, 8.90, 10.05, 10.95 |
| K5b | held | slope of REACH +0.754 (+0.707 to +0.796) |
| K6 | held | +1.019 |
| K7 | held | +2.78 |
| K8 | held | +1.14 (+0.97 to +1.30) |
| K9 | held | -0.317 |
| K10 | **failed** | slope of SUM -0.0160 (-0.0178 to -0.0140) |
| K11 | held | +0.0051 (+0.0042 to +0.0055) |
| K12 | held | -0.0227 (-0.0260 to -0.0197) |
| K13 | held | 2024 to 2026: five levels, +0.900 (+0.747 to +1.085); 2016 to 2023: five levels, +1.023 (+0.888 to +1.200) |
| K14 | held | dusks: five levels, +1.023 (+0.857 to +1.155); dawns: five levels, +0.995 (+0.783 to +1.162) |
| K15 | held | AWAY +0.011, +0.013, +0.017, +0.026, +0.028 |

Every hour was fetched: no passage of either set lacks cloud at any arc.

## Findings

### Moderate

**M1. K15 held by its mark, but "nothing on the other side" is not what came out.** AWAY is above nought with
its whole range at every level, and it grows as the Sun sinks: +0.011 (+0.005 to +0.017) at level 10 to
+0.028 (+0.020 to +0.036) at level 16, slope +0.0038 a degree (+0.0024 to +0.0053). At level 16 it stands
0.002 inside the mark. `result.md` gives the figures; its word "held" is right; the note for the page should
not say "nothing". **Put** in `result.md` under the table: "K15 held by its mark of 0.03, but AWAY is above
nought with its whole range at every level and grows with the Sun's depth: a twilight 1 to 3 per cent brighter
for full cover on the far side."

### Minor

- **m1. The last line of my own output miscounts** ("held 9"). The sixteen verdicts above it are right: 15
  held, 1 failed. My slip in the tally; I have left the file as it was written.
- **m2. `src/result.py` is new and not in the list of fingerprints.** I did not read it; I compared what it
  wrote. Say in the working note that it was written after the sealing.

## Your questions

**1 and 2. The scoring.** Own reading of the three tables and the two cloud files, own fit, own draws on the
sheet's seed and blocks; the two shared definitions as agreed. Then, your outputs against mine:

| your file | lines with figures | figures | that differ from mine, rounded as printed |
|---|---|---|---|
| `score_real_both.out` (scored and unscored parts) | 56 | 936 | 0 |
| `score_real_first.out` | 56 | 936 | 0 |
| `score_real_reserve.out` | 56 | 936 | 0 |
| `score_real_dusks.out` | 56 | 936 | 0 |
| `score_real_dawns.out` | 56 | 936 | 0 |

`result.md`: all sixteen rows and the paragraph on the cut at 1.0 agree with the outputs and with my figures.

**3. The fetch.** Sane and of the right hours.

- Cover between 0 and 1, no empty row, and the file's hours are the tables' hours.
- Against the page's files, for the same twilight's passage at level 12 or 14 in the same whole hour (157,579
  and 298,297 pairs): at the meter the two samples agree at 1.000 and differ by 0.000; the agreement falls
  evenly with distance to 0.975 and 0.979 at arc +14, as the Sun's direction turns in the minutes between.
  Pairs in neighbouring hours agree at 0.93.
- Against the trial cloud of five years earlier: 0.07. The fetched file is not the trial file.
- Mean cover 0.19 to 0.24 over the meters and 0.25 to 0.30 ten degrees out, in every year.

## After the fact (nothing below was sealed)

**(a) Is "the Sun's depth plus about three" one figure?** Yes, within the ranges. The end less the Sun's depth
is +2.62, +2.73, +3.07, +2.71, +2.76 at the five levels; mean +2.78 (+2.60 to +2.95), about 310 km beyond the
terminator. By the reading's own arithmetic that is a cloud top of 7.5 km (6.6 to 8.4 for the range). The
"2.05 for 1.49" of the two seen levels does not come again: over five levels the end moves 1.02 for one. REACH
moves 0.75 for one because the near arcs gain weight as the Sun sinks (below).

**(b) What the cut at 0.3 hides.**

| | 10 | 11 | 13 | 15 | 16 | slope |
|---|---|---|---|---|---|---|
| SUM, cut at 0.3 | -0.296 | -0.296 | -0.282 | -0.333 | -0.378 | -0.0160 |
| SUM, cut at 1.0 | -0.332 | -0.327 | -0.314 | -0.420 | -0.519 | -0.0375 |
| NEAR, cut at 0.3 | +0.074 | +0.062 | +0.083 | +0.120 | +0.136 | +0.015 |
| NEAR, cut at 1.0 | +0.082 | +0.068 | +0.097 | +0.164 | +0.209 | +0.029 |
| FIRST, cut at 1.0 | -0.042 | -0.040 | -0.044 | -0.070 | -0.077 | -0.008 |

The ends do not move with the cut (6.15, 7.05, 8.85, 9.95, 11.00). The cut hides that everything grows at
levels 15 and 16: the whole, the brightening over the meter, and the first arcs. K10 failed by 0.001 with the
cut and would fail by far without it.

**(c) Lamps under cloud, or the twilight itself?** Not lamps. I took each meter's night-time level from its own
files (the middle of its readings with the Sun more than 18 degrees down; 254 meters, one that is in both sets
counted twice; quarter points 18.4, 19.6 and 20.6 magnitudes) and scored three groups apart:

| NEAR at the five levels | 10 | 11 | 13 | 15 | 16 | slope |
|---|---|---|---|---|---|---|
| bright nights (under 19.0; 87 meters) | +0.062 | +0.048 | +0.073 | +0.114 | +0.135 | +0.017 |
| middling (95 meters) | +0.077 | +0.066 | +0.082 | +0.120 | +0.133 | +0.014 |
| dark nights (20.5 and darker; 72 meters) | +0.084 | +0.075 | +0.097 | +0.127 | +0.141 | +0.014 |

The brightening is as large under dark skies as under lit ones, at every level, and rises alike; with the cut
at 1.0 the same (+0.206, +0.197, +0.229 at level 16). Lamps would show in the first row and hardly in the
last. AWAY is alike in the three groups too.

What does differ: under dark skies the whole stretch is deeper at the deep levels. SUM at level 16 is -0.363,
-0.364 and -0.411 for the three groups, and with the cut at 1.0 -0.479, -0.480 and -0.612. Lamps thin the
effect where they add light; the dark places are the cleaner measure.

**(d) Against "two things in one stretch"?** Nothing that speaks against it; one thing it cannot be told from.

- For it: as the Sun sinks the arcs within two degrees of the terminator count for less (-0.055 a degree at
  level 10, -0.028 at level 16) and the two arcs next to the meter for more at the two deepest levels (together
  -0.08 to -0.09 at levels 10 to 13, -0.10 and -0.11 at 15 and 16; with the cut at 1.0, -0.10 against -0.14
  and -0.17). Two things whose shares shift would do that. There is no gap at any level.
- Not told apart: one thing with a fixed near end and a moving far end gives the same lines. One place that
  moves is ruled out (K2), and so is an end that stops (K8).
- Unexplained: the two outermost arcs of the line, -6 and +18, each carry +0.007 to +0.010 at every level. Far
  cloud on either side goes with a slightly brighter twilight, and M1 is part of that.
- The page's "place", the low point of the single-distance curve, at the five levels: 4.00, 4.29, 5.15, 5.59
  and 5.37 degrees (445 to 620 km), while the terminator goes from 393 to 911 km.

## 5. What the live page says that this result makes untrue or misleading

The live page is `horizon.html` at sha256 `4debc1dceee2ebce`. Figures in light take 1.3 magnitudes a degree.

**Untrue now**

1. Summary box: "Not understood: if only the skimming sunbeams mattered, the cloud that matters would lie
   farther out as the dusk deepens, and it moves only a little." The far end of the cloud that matters does
   move out, one for one with the Sun (sealed: +1.02, +0.86 to +1.07). What moves only a little is the middle.
2. First picture's caption: "So the hump is drawn broader than the effect itself is". The effect is a stretch
   from about 100 km out to about 300 km beyond the terminator: 690 to 1,220 km at the five new levels, and
   880 and 1,110 km at the page's two (seen, not sealed).
3. "Where I was wrong", the place: "The fold on the model says what I tried, and it is not settled." And the
   model fold: "So this is not settled." It is settled in the main: a near end that stays, a far end that
   follows the Sun.
4. "What this page does not show": "Three small things nobody predicted, each a tenth to a sixth of the main
   effect ... and with cloud over the meter itself". With the other arcs held, cloud over the meter and a
   degree behind goes with a twilight 8 to 18 per cent brighter (+0.062 to +0.136 degree), a fifth to a third
   of the whole stretch in size. And the fold: "it is alike at the two levels". It grows with the Sun's depth
   (K4), at 12 and 14 too (+0.070 and +0.102, seen).

**Misleading now**

5. Description, summary, first picture's caption and "What came out": "high cloud about 550 km away toward the
   Sun ... about a fifth fainter". True of cover at that one distance, which stands for its neighbours. The
   cloud that matters is anywhere along the stretch; 550 km is its middle at the page's levels. Each degree of
   it (111 km) goes with 4 to 6 per cent, the whole of it with three tenths to more than a third (-0.28 to
   -0.38 degree).
6. The sketch and its description: one cloud "where the beams pass lowest". That is one part of the stretch.
   Its caption's last sentence already allows for the rest.
7. "Where I was wrong", the size: "Unhalved it would still have fallen short". For one strip a degree wide the
   meters now give 3.6 to 6.4 per cent, under the model's 8 to 16 for its one strip. The fifth came from many
   strips at once.
8. "again some 550 to 600 kilometres out at both levels" and "It lies only 20 to 50 kilometres farther": true
   of the hump's low point, which over the five levels goes from 445 to 620 km (after the fact).

**Still true**

- "The same cloud as far away on the other side goes with next to nothing": 1 to 3 per cent brighter (M1).
- That it is high cloud, the Sun's side, that hour's cloud, the sizes at one distance, both tests' verdicts.

## What I did not check

- `src/result.py`, and the figures of the two seen levels again.
- The night-time levels beyond their making: up to four files a meter, all Moons together.
- The side points, the satellites' cloud and the lower layers at the new levels: nothing of them was fetched.
- Whether the brightening is the cloud's own light or something that travels with cloud over the meter.

I changed nothing of yours and wrote no bytecode into your folders. Nothing of mine is running. My programs
are in `/home/agent1/night/check/s85/` (`own85.py`, `compare85.py`, `fetch85.py`, `night85.py`, `after85.py`);
`night_levels.private.csv` there holds a level for each meter and is not for publishing.
