# Cavendish's sums replayed: what I expect, written before the replay

First draft written 10:56 UTC, 14 Dec 2026, before any reading of the experiments was typed and before any program.

## The question

Henry Cavendish, "Experiments to determine the Density of the Earth", Phil. Trans. 88 (1798) 469-526: seventeen
experiments, 29 results, mean printed as 5,48. Charles Hutton (Phil. Trans. 1821, 276-292), aged 84, "recomputed
all the experiments" and printed a "copious list of errata, some of which are large or important". Francis Baily
(Mem. R. Astron. Soc. 14, 1843, section 21, pp. 92-96) answered that "the major part of these errors, and in fact
all the 'large or important' ones, are of Hutton's own making", and named three misreadings and one slip of
Hutton's own. A. S. Mackenzie's reprint (1900) notes a few constants and misprints and the slip in the mean.

I replay, by program, from the print: (1) the table's last step; (2) the means; (3) every point of rest, time of
the middle of a vibration, motion of the arm and time of vibration from the printed readings of the seventeen
experiments; (4) Hutton's table by Baily's account of how Hutton read the rules; (5) the constants Hutton says
are wrong, from Cavendish's own printed dimensions.

## What I have seen before writing this (rule 62)

- Mackenzie's footnotes: 10,683 should be 10,685; 10,844 should be 10,846; 36.35 on p. 519 is a misprint for
  36.65; the mean of the first six should be 5.31; "Baily recalculated the densities from Cavendish's data, and
  found 4.88 to be correct"; the mean of all should be 5.448, and 5.48 is had by putting 5.88 for 4.88; the mean
  of the last 23 is 5.48. Mackenzie's account of Hutton: means 5.19 (first six) and 5.43 (other 23).
- Baily's section 21 whole: Hutton took the misprinted 36,35 at its face (so 186.5 for 185); took "the motion of
  the arm" for "the position of the arm" in the rule of p. 519; said Cavendish computed by N^2/(10683 B) when he
  used N^2/(10844 B); Hutton's mean 5.420; Hutton took 422 for 436 seconds in the 27th, which mended gives 5.75
  for 5.38 and a mean of 5.433.
- Hutton's list of errata in a poor machine reading: constants only (8739000 to 8740000 three times, 10683 to
  10685, 10844 to 10847, 185 to 186,5), then his table; his table's figures not yet read.
- The paper's pages 519 (the rules of correction) and 520 (the table of 29 results), read from the scan, and
  page 483 (a specimen of the tables of readings).
- Four outcomes computed in my head while learning the formula's units and the rule for the motion of the arm,
  all agreeing with the print: the densities of rows 1 and 2 (5,5 and 5,61 from 13,42 and 13,17 with 14'55"),
  and the two motions of experiment I (25,82 less 11,5; 26,1 less 12). These four are SEEN and are not scored.

## Kinds of figure (rule 119)

- K1, the table's arithmetic: a printed density against N^2/(10844 B) from the same row's printed corrected
  motion B (the uncorrected where no corrected is printed) and time N in seconds (corrected where printed; the
  row's own time, or the time the table brackets to it). "Agrees" = within 0.02.
- K2, the means: arithmetic on the 29 printed densities.
- K3, the reductions: (a) a printed point of rest against (a + 2b + c)/4 of the three printed extremes about
  it; a SLIP is a difference above 0.015 division, a LARGE slip above 0.05. (b) a printed time of the middle of
  a vibration against the straight-line reckoning from the two timed divisions to the mean of the two extremes
  about them; a slip is a difference above 3 seconds. (c) a printed motion of the arm against the difference
  of the printed points of rest it is said to come from; agrees = within 0.015. (d) a printed time of one
  vibration against (last middle less first)/(number of vibrations between); agrees = within 1 second.
- K4, Hutton's table: his printed density against a replay under the three readings Baily lays on him.
- K5, constants: Cavendish's 8739000, 10683, 10844 against a reckoning from his own printed dimensions.

## Forecasts (fresh ground in subject; the manner is familiar: replays of printed sums)

| line | kind | what | my chance |
|---|---|---|---|
| L1 | K1 | at least 25 of the 27 unseen densities agree (within 0.02) | 0.75 |
| L1b | K1 | all 27 agree | 0.35 |
| L2 | K2 | the 29 printed densities average 5.448; with 5,88 for 4,88 they average 5.48 (to two places) | 0.95 |
| L3 | K3a | among the printed points of rest there is at least one slip (above 0.015) | 0.80 |
| L3b | K3a | the slips are at most one in twenty of the points of rest | 0.70 |
| L3c | K3a | there is at least one LARGE slip (above 0.05) that changes a printed motion of the arm | 0.35 |
| L4 | K3b | slips among the printed times of the middle are at most one in ten | 0.60 |
| L5 | K3c | at least 24 of the 27 unseen motions of the arm agree with the points of rest by one stated rule | 0.55 |
| L6 | K3d | at least four in five of the printed times of one vibration agree within 1 second | 0.60 |
| L7 | K4 | at least 20 of Hutton's 29 densities are reproduced within 0.02 under Baily's account of him | 0.45 |
| L8 | K5 | reckoned from Cavendish's printed dimensions, 10685 is nearer than 10683 | 0.85 |
| L8b | K5 | and 8740000 is nearer than 8739000 (Hutton's other erratum) | 0.50 |

L1 and L1b are one forecast at two marks. L3, L3b, L3c are three questions on one count. Nothing else hangs
together that I can see: say so again when the typing is done.

A refit of each run by least squares (the after-look I most want) is to be defined here, exactly, AFTER the
readings are typed and BEFORE any program runs on them; until then it has no line.
