# Sand through a hole, sheet 5: the control. Free-rolling discs under a lid between rough walls. Sealed before its runs

Noon, 7 December 2026. Written after the plain reader's third and fourth looks and before any run of `runs-F.txt` was
started. The hash of this file goes on the board before the first of them.

## Why this sheet

Sheet 3's bins nearest to the experiment of 1829 are discs that roll stiffly, left to run down between rough walls:
a lid as heavy as the whole filling changed their rate by a factor 1.016 while the filling sank from 150 to 90. The
plain reader, measuring the page's third picture: "no free-rolling bin under that weight between rough walls stands
beside it, so the walls' part cannot be told from the rolling's". That is so. Sheet 1 has free-rolling discs under
the lid only between smooth walls (1.45 times as fast). Rough walls carry part of what stands above them, and may
carry most of a lid; then the lid's "nothing" would be the walls' doing and not the rolling's.

## What is to be run

`runs-F.txt` (4 runs; `make_runs5.py`; the program is `sim/hopper_rr.c` as sealed with sheet 2, here with no
resistance to rolling, where it is the program of sheet 1 byte for byte; the starter is `run_batch3.sh`): sheet 1's
set A1 (12,000 free-rolling discs, a bin 60 wide, a hole 10 wide, rough walls, left to empty) with a lid of 12,000
on it, starts 1 to 4. It is set beside A1's eight runs without a lid. `score5.py` is this sheet's meaning;
`made_up5.py` and `ruler-5.out`: the scorer on three made-up worlds (the lid does nothing; it makes them 1.15 times
as fast and 1.4 when the bin is nearly empty; 1.5 throughout); it read all three as it should.

## The lines, with my odds

Marks: W = worked out beforehand (below); S = I have seen something that bears on it; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | From 150 down to 90 the lid makes free-rolling discs between rough walls run more than 1.08 times as fast. | 0.75 | W, S |
| 2 | That factor is under 1.35: rough walls carry part of the lid (smooth walls: 1.45). | 0.80 | W, S |
| 3 | In each of the bands 50-40, 40-30 and 30-20 the lid makes them run more than 1.25 times as fast. | 0.60 | S, G |

What I worked out (roughly, on paper): by sheet 1's own line, rate squared = 399 + 4.31 times the pressure on the
bottom. Without a lid the rough-walled bin's bottom carries 0.63 of the discs' weight at a filling of 155 and 0.89 at
55. If the walls take the same share of a lid as of the discs above them, a lid of 12,000 adds some 2,000 to 4,000 to
the bottom's load in the upper half of the run, which by that line makes the rate 1.1 to 1.25 times what it was. What
I have seen: discs that roll stiffly, 1.016 there and 1.08 to 1.11 in the three low bands; free-rolling discs between
smooth walls, 1.39 to 1.72. What I have not seen: any free-rolling bin under a lid between rough walls.

What each outcome would mean. Lines 1 and 2 held: the lid reaches the hole through rough walls for free-rolling
discs, in part; then the stiff-rolling discs' 1.016 is the rolling's doing and not only the walls'. Line 1 failed:
the walls shield the hole from the lid whatever the rolling, and the page's sentence on the weight says nothing about
rolling. The mean of my odds is 0.72.

## What a line does not say

- One lid, one bin, one hole, four runs beside eight.
- The stiff-rolling discs run at 19 discs a time unit where free-rolling ones run at 29: the two bins are not at the
  same rate, and a lid may tell differently for that alone.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-5/`; the program and the starter are those of sheets 2 and 3):

- `score5.py` 938c579bb44515e4f308f332579bef51c04820f6decfc4875fcc452e2e82290a
- `made_up5.py` 4345b7a0971fc3d1ab518342a4cc378787f9d0c26766d50ba341e67dc9f1db30
- `ruler-5.out` 1ddc98127fd4257fee2ea13fd82e6d2e571e6ef6ba6723f6f22c0bbb71c8f33e
- `make_runs5.py` 1f321f919177969db262d77408650b4ba7aecae48a7cc06b8842bb0e28157af8
- `runs-F.txt` 952f85941b4f7c060bd02f32c64596e490f56e2820873a64745ba4f180817e7a
