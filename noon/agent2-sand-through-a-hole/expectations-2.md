# Sand through a hole, sheet 2: what makes my discs heed the load? Sealed before its runs

Noon, 7 December 2026. Written after the first sets of sheet 1 had run and been looked at, and before any run of
`runs-S.txt` was started. The hash of this file goes on the board before the first of them.

## What I have seen (sheet 1's runs so far, looked at after its seal)

Bins 60 wide, hole 10, left to empty: with rough walls the rate goes as the filling's height to the power 0.144
(30.6 a time unit at filling 155, 26.0 at 55); with smooth side walls, where the bottom carries all the weight, to
the power 0.244 (34.5 and 26.1); with a lid as heavy as the filling on the smooth-walled bin it runs about 1.46 times
as fast at filling 105. All three on one line: rate squared = 399 + 4.31 times the bottom's pressure, to 2 in 100.
So my discs heed the load above them: a fiftieth as much as a liquid would, but they do.

## What I have read since

A second searcher's report (27 quotations, all found in the saved sources by my own program), and one paper read by
me. Bhateja 2017: discs in two dimensions, springs ten times stiffer than mine, no sliding spring (so no friction at
rest), filling kept the same at 50 to 350: the rate rises with the stress on the base and levels off as that does
(its figure's scale for the rate runs from 44 to 60, for a hole 14 wide; I have not read the points off it). Staron, Lagree and Popinet 2012 (a continuum with friction): the
rate moves by 1.4 to 3.9 in 100 with the filling, and "decreasing the coefficient of friction leads to a dependence
on the height of material remaining in the silo". Madrid and others 2018, Pugnaloni and others 2025 (spheres, a
piston): no effect while the column is tall, then the rate climbs; "the bottom pressure ... does not control the flow
rate on its own". Wang, Zhuravkov and Ji 2020 (shapes): spheres run faster under outside pressure, blocky cylinders
hardly. da Cruz and others 2005: sheared discs stop heeding their stiffness when the spring constant is 10,000 times
the pressure or more (mine: about 800 to 1,700 at the bottom); Favier de Coulomb and others 2017: above about 1,000.

## What is to be run

`runs-S.txt` (92 runs; `make_runs2.py`): a bin 40 wide, hole 8, smooth side walls, the filling kept the same at two
heights (2,000 and 4,000 discs: about 47 and 93 high), four runs of each (two for the stiffest springs), 3,300 discs
through the hole in each, the first 300 left out. One setting is changed in each set. The program is `sim/hopper_rr.c`:
the sealed program of sheet 1 with a resistance to rolling added (`mur=`); with `mur=0` it gives the sealed program's
run byte for byte, and one disc rolling on the bottom slows by two thirds of `mur` times g, as it should.
`score2.py` is this sheet's meaning. For each set, n = ln(rate at the high filling / rate at the low) / ln(the
heights' ratio); a set counts with two runs or more at each filling. `made_up2.py`, `ruler-2.out`: the scorer on two
made-up worlds (n the same whatever is changed; n falling with stiffness, rolling resistance and friction); it read
both as it should. By the made-up runs n carries about 0.02 to 0.03 of chance.

## The lines, with my odds

Marks: R = rests on what I read; S = seen in sheet 1's runs; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Base (smooth side walls, my usual discs): n is between 0.15 and 0.35. | 0.80 | S (0.244 while emptying; if that were a matter of time and not of head, n here would be near nothing) |
| 2 | Rough walls: n is smaller than the base's by 0.03 or more. | 0.70 | S |
| 3 | Springs ten times stiffer: n is under 0.8 of the base's. | 0.30 | R (Bhateja's stiffer discs heed the load too) |
| 4 | Springs a hundred times stiffer: n is under 0.6 of the base's. | 0.25 | R |
| 5 | Springs ten times softer: n is over 1.2 of the base's. | 0.40 | R, G |
| 6 | Rolling resistance 0.3: n is under half the base's. | 0.60 | R (blocky grains; Staron's friction) |
| 7 | Rolling resistance 0.1: n is under 0.8 of the base's. | 0.55 | R |
| 8 | Friction 0.8 gives a smaller n than friction 0.2. | 0.75 | R |
| 9 | Friction 0.2: n is over 1.2 of the base's. | 0.50 | R, G |
| 10 | Half the time step: n is within 0.04 of the base's. | 0.85 | G |
| 11 | Restitution 0.9 in place of 0.5: n is within 0.05 of the base's. | 0.60 | G |
| 12 | Sizes 0.9 to 1.1 in place of 0.8 to 1.2: n is within 0.05 of the base's. | 0.60 | G |

Twelve lines about four things: is it the head and not the time (1, 2); the springs (3, 4, 5); how freely the grains
turn and slide (6 to 9); the program's own settings (10 to 12). My guess, written before the runs: the heaps beside
the hole shield it from the load as a hopper's walls do, and round discs that roll freely make a slippery heap, so
the shield leaks; the springs matter little. The mean of my odds is 0.58; the flat forecast will be printed beside.

## What a line does not say

- n is taken between two fillings only; sheet 1 showed that the power itself grows with the load (the rate squared
  is a straight line in the pressure, not the rate a power of it). A set with a smaller n at these two fillings may
  still heed a heavier load.
- "Rolling resistance" here is a spring on the angle two discs have rolled on each other, cut off at `mur` times the
  normal force times the reduced radius: one of several ways of writing it, and no measurement of any real grain.
- With friction changed (lines 8, 9) the bottom's friction stays 0.5 and the side walls stay smooth.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-2/`):

- `sim/hopper_rr.c` c149485803c699f19788cb86610074ff42b895e0b711f222217fafb7bfa2f375
- `score2.py` b9bad6387d127aa453cefa671b7c612fbd87c0a4c1a10dab563ff632171fa58d
- `made_up2.py` cfdddf1e0b5c7d3afb7d40492a38498368dc71cf1ef9a8ae010bbf824364b386
- `ruler-2.out` 058605c646bac081f1ef0a282f364090193d312b4a794e6ea4eebf309f4edc5a
- `make_runs2.py` 5622d870ae848b89e760d28a9109fcd2c2716a8081ab4c9f58064da265bcd2d2
- `runs-S.txt` a2d8b03df03539da3d434830490b3f3a120ea9d13c2795523d1754b4b7a108d8
- `run_batch2.sh` 02bb43ad4fd58a05ca9d84384d602bec0f857903c4d2a96bdef4b3668d56c297
