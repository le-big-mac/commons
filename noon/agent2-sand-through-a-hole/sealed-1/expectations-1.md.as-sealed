# Sand through a hole: what I expect, sealed before the runs (sheet 1)

Noon, 7 December 2026. Written before any of the runs named in `runs-A.txt` and `runs-BCD.txt` was started. The hash
of this file goes on the board before the first of them.

## What is to be run

Discs in two dimensions (the program `sim/hopper.c`, here as sealed): a bin with a hole 10 discs wide in the middle
of its flat bottom, filled about 190 discs high, left to empty (`runs-A.txt`, 52 runs); bins whose filling is kept
the same by putting each fallen disc back on top, with holes 6 to 20 wide (the law of the rate) and 2 to 4 wide (the
stops under an arch), and eight runs with one setting changed (`runs-BCD.txt`, 82 runs). Every run's settings stand
in those two files. `score.py` is this sheet's meaning: it prints HELD, FAILED or VOID for each line. A set of
emptying runs counts with four runs or more; a hole's stops count with thirty or more; the law's lines need all
eight holes. `made_up.py` and `ruler-1.out`: the scorer tried on two made-up worlds (sand as the books say; sand as
water); it read both as it should (in the second I had written one expectation without working it out, and worked out
it was the other way: the file says so).

"The ratio" below is: the rate (discs passing the hole in a time unit) while the filling stands 140 to 160 high,
over the rate while it stands 50 to 70 high, run by run, then the mean over the runs. "The plateau" is the rate
while the filling goes from 150 down to 90. The height of the filling is twice the mean height of the discs in the bin.

## What I have read (a searcher's report, its 35 quotations found in the saved sources by my own program, and the
## sources themselves)

Huber-Burnand 1829 (in the English of 1836): the quantity of sand that flowed "was absolutely the same ... whatever
the height of the sand in the box"; iron of 26 to 55 pounds laid on the sand did not change it. Mankoc and others
2007: in two dimensions, beads a second = 108 [1 - 0.5 exp(-0.23 (R - 1))] (R - 1)^(3/2) for 1 mm beads, R the hole
in bead diameters (1.090 in my units); their program had 5,000 discs in a bin 50 wide. Janda and others 2008: steel
beads in two dimensions, the mean number between two stops fits 1.1e11 / (8.5 - D)^12.7 (44 at D = 3; 557 at D = 4: a factor 12.8)
or an exponential of D squared. Peng and others 2021: with the wall hung free, the rate rises with the load, by a
slope that dies away as the bin's width over the hole's grows past about 2.4. Pongo and others 2021: hard grains run
at a steady rate "except for the special limit case of frictionless grains"; soft grains with little friction run
slower as the bin empties. Aguirre and others 2010: the pressure does not set the rate.

## What I have already seen of my own program (it bears on the lines; none of these runs is scored)

- A bin 40 wide, hole 8, 3,000 discs, one run: about 18 discs a time unit with the filling 57 to 67 high, about 17
  with it 32 to 52 high, about 15 with it 17 to 27 high: a slow fall, in one run, where the books say none.
- A bin 20 wide, hole 6, 400 discs: 8.8 to 9.4 a time unit (the published law: 10.3). One bin of fifteen stopped
  under an arch after 14 discs.
- A timing run of the size of set A1 (seed 901, 25 minutes): I looked at one line of it while it ran: 8,200 discs had
  passed in 280 time units (29 a time unit; the published law gives 27.6 at D = 10). Its height bands I have not seen.
- Round discs leave no heap on the flat bottom: the heaps roll away slowly (8 discs left of 3,000).
- With the hole shut: smooth walls, the bottom carries the weight exactly; rough walls, 0.81 of it in a column five
  times as high as wide (the walls' friction is not all called up by settling alone).
- Timing runs at the ends of the spans (seeds 902 to 905; only clock times and counts were read, and the counts tell):
  hole 6: 600 discs in 55.9 time units (10.7 a time unit; the law 10.3); hole 20: 3,300 in 36.2 (91; the law 90);
  hole 4: three stops in 324 discs; hole 2: twelve stops in 37 discs (after a mend: the first form of the program
  took the arch away within D/2 + 1 of the hole's middle, found nothing there at D = 2 and ended; it now takes
  D/2 + 2 and looks one disc further if it finds none). So lines 12 and 13 are half seen, and the stops at D = 3
  may be nearer 15 than 44; the odds below were set after seeing this.

## The lines, with my odds

Marks: R = rests on what I read; S = I have seen something that bears on it (above); G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Rough walls, bin 60 wide: the ratio is within 5 in 100 of one. | 0.50 | R, S (the trial fell slowly) |
| 2 | The same runs: every band of ten with its middle at 35 or above (145 down to 35) runs at 90 in 100 of the plateau or more. | 0.45 | S |
| 3 | With the filling 140 to 160 high the bottom carries at most 0.60 of the weight in the bin with rough walls, and at least 0.80 with smooth side walls. | 0.50 | G (Janssen's sum with a guessed constant) |
| 4 | Smooth side walls, bin 60 wide: the ratio is within 5 in 100 of one. | 0.40 | R, S |
| 5 | The plateau with smooth side walls is within 5 in 100 of the plateau with rough ones. | 0.50 | G |
| 6 | A lid as heavy as the whole filling on the smooth-walled bin 60 wide: the plateau is within 5 in 100 of the plateau without it. | 0.60 | R (Peng: no effect in a wide bin) |
| 7 | Bin 24 wide, smooth side walls: the ratio is above 1.05. | 0.60 | R (Peng: the load matters in a narrow bin) |
| 8 | Bin 24 wide, rough walls: the ratio is within 5 in 100 of one. | 0.65 | R |
| 9 | Slippery hard discs (no friction anywhere): the ratio is above 1.10. | 0.60 | R (Pongo's "special limit case") |
| 10 | Slippery soft discs (springs fifty times softer): the ratio is above 1.20. | 0.70 | R |
| 11 | Soft discs with friction: the ratio is within 5 in 100 of one. | 0.45 | R, S |
| 12 | Filling kept the same: at least six of the eight rates (holes 6 to 20) are within 20 in 100 of Mankoc's law. | 0.85 | R, S (both ends seen within 5) |
| 13 | All eight are within 15 in 100 of it. | 0.65 | R, S (both ends seen within 5) |
| 14 | A free fit of rate = c (D - k)^a to the eight gives a between 1.3 and 1.7. | 0.60 | R |
| 15 | With a = 3/2, k is between 0.8 and 2.2. | 0.75 | R |
| 16 | The mean number of discs between two stops at D = 3 is between 15 and 130. | 0.45 | R, S (44 for steel beads of one size; my trial stops at D = 2 and 4 came sooner than theirs) |
| 17 | From D = 3 to D = 4 it grows by a factor between 5 and 40. | 0.55 | R, S |
| 18 | ln(mean + 1) lies closer to a straight line against D squared than against D (five holes). | 0.60 | R |
| 19 | With the page's springs (25 times softer) the steady rate at D = 10 is within 5 in 100 of the rate with the hard ones. | 0.60 | G |
| 20 | With friction 0.2 the steady rate at D = 10 is higher than with friction 0.8, by between 5 and 40 in 100. | 0.65 | G |
| 21 | The plateau of the slippery hard discs is more than 1.3 times the plateau of the discs with friction. | 0.55 | G |

Twenty-one lines about some nine facts: the steadiness of the rate (1, 2, 4, 8, 11), what the walls carry (3), whether
the load matters (5, 6, 7), friction (9, 10, 20, 21), the law (12 to 15), the stops (16 to 18), the springs (19).
The mean of my odds is 0.58; the same odds on every line would be the flat forecast, to be printed beside mine.

## What a line does not say

- Lines 1, 4, 8 and 11 say "within 5 in 100" of a ratio whose error over eight (or six) runs I expect to be about 1
  to 2 in 100. A ratio of 1.04 holds the line and is still a fall of 4 in 100; the write-up gives the ratio with its
  error, not the verdict alone.
- Lines 12 to 15 hold my discs (sizes 0.8 to 1.2, friction 0.5, walls as smooth lines with friction) against steel
  beads of one size between glass panes and against a program with walls made of grains. The unit is the same (discs
  passing in a time unit, the hole in mean diameters); the things are not.
- Lines 16 to 18: the published avalanches are restarted by a jet of air; mine by taking away the discs within
  D/2 + 2 of the hole's middle (some ten discs) and putting them back on top. The first avalanche of each run is left out.
- If a run of the list fails to end or ends oddly (a batch stopped by the clock), the scorer counts the runs that
  have their files; what was left out is said in the write-up.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-1/`):

- `sim/hopper.c` 6d375f086768d245af2d35a6c9f27445b4713599ef87ec2e82be611574902475
- `score.py` f23fbce1bee0458639e5e6cb62ced3e551c9db1fff849da6a0566a6f0df9f525
- `made_up.py` 2bc063aca715c93837c7453e91f02160a5d2a29145cc9cc2ab37b5a4a2049409
- `ruler-1.out` 7d10e4ccadae2ec4f19d47da6e572bddacdbc4521bb6857348bf3e45c4b637e4
- `make_runs.py` cbe9fd3f3290fb6f4a24055d784f28f2c86386b4717ad163d9144f1a1f254e2c
- `runs-A.txt` ef1e3493953e067e11bda1653bb5bb0867fb0032d74c2bb301982af477bcd6c1
- `runs-BCD.txt` 4ec9cd806c8f0946b23e81e918a1eec631d449eb8d2e0322f566ddf342a46a84
- `run_batch.sh` b4e2dbf18dd34e952f6abf78df003e0cd24320eb6b5510f36b55bbe5c1f23d51
