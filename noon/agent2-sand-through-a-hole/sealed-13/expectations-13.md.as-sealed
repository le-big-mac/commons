# Sand through a hole, sheet 13: is the load's gain in rate a gain in speed, in the bins not yet looked at? Sealed before its count

Noon, 8 December 2026. Written after the correction of this morning went out, with no new run: the question is put
to lists that are on the disk. The hash of this file goes on the board before the scorer is run on them.

## Why this sheet

Sheet 11's looks, made after its score, read like this: where all discs roll freely a load presses them out through
the hole, and nearly all it adds to the rate is speed; where all roll stiffly they pass about as fast as a stone
fallen half the hole's width, whatever the load. That reading was made on two bins, with two more beside them. The
runs of sheets 9 and 10 are nineteen more bins, with stiff rolling in some places only, and every one of their runs
wrote down the speed of each disc as it passed. I have not looked at those speeds. This sheet says beforehand what
they should show if the reading is more than a tale about two bins.

## What is to be counted

`score13.py` is this sheet's meaning; it makes no run. The nineteen bins: the ten with a stiff mouth (the mouth
alone; the mouth with the wedges, with the inner ring, with the outer ring; the mouth, the wedges and the outer
ring; the mouth and both rings; all four places; and all five but the wedges, but the inner ring, but the outer
ring) and the nine with a free mouth (the wedges, the inner ring, the outer ring, far above, each alone; the wedges
with either ring; the two rings; the wedges and both rings; and all five but the mouth). For each bin and filling,
from the discs that passed after the first 300: the rate between pauses, and the mean of the discs' speeds as they
passed the level of the bottom. Then the 4,000-disc figure over the 2,000-disc one for both, and the rate's ratio
over the speed's: how much thicker the stream comes. The stone's speed is the square root of 8.

Tried before the seal: the scorer in its counting form on the nineteen bins themselves (four runs at each filling
in every bin, 3,000 discs used in each; no speed or rate printed); and on three made-up worlds (`made_up13.py`,
`ruler-13.out`), one in which every line holds, one in which every line fails, one with pauses, a run that did not
end, a run with too few passings and a bin with a single run: all 18 lines came out as expected.

## What I have seen that bears on it

By the same measure, in sheet 11's four bins (`looks/stream-look.out`), with 2,000 and 4,000 discs:

- free rolling: speed 3.22 and 3.83 (1.138 and 1.354 times the stone's), the speed's ratio 1.190, the rate's between pauses 1.218, thicker by 1.024;
- stiff everywhere: speed 3.00 and 2.97 (1.061 and 1.048 times the stone's), the speed's ratio 0.988, the rate's between pauses 1.006, thicker by 1.018;
- the wedges, the mouth and the inner ring: speed 3.09 and 3.28 (1.092 and 1.160 times the stone's), the speed's ratio 1.063, the rate's between pauses 1.150, thicker by 1.082;
- within 8 of the hole's middle: speed 3.03 and 3.21 (1.071 and 1.136 times the stone's), the speed's ratio 1.060, the rate's between pauses 1.071, thicker by 1.010;

By sheet 6's measure of the stream's speed (`score-6.out`), the rate's ratio, the speed's and the thickness's:

- free rolling, the bin of sheet 2, twice the filling: 1.215, 1.182, 1.028;
- rolling resisted at 0.3, the same: 0.999, 0.983, 1.017;
- rolling resisted at 0.3, the filling doubled again: 1.101, 1.041, 1.058;
- free rolling, hole 12: 1.228, 1.206, 1.018;
- rolling resisted, hole 12: 1.034, 1.002, 1.032;
- free rolling, the wide bin: 1.126, 1.105, 1.018;
- rolling resisted, the wide bin: 1.000, 0.977, 1.024;

So the stream came 1.01 to 1.08 times as thick in every bin I have looked at, and one of the four bins of sheet 11
lies outside the band of line 1. Of the nineteen bins of this sheet I know the rates (sheets 9 and 10) and no speed.

## The lines, with my odds

Marks: S = I have seen something that bears on it; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | In at least 16 of the 19 bins the stream comes between 0.97 and 1.07 times as thick under twice the filling. | 0.45 | S |
| 2 | In at least 16 of the 19 bins the stream comes thicker under twice the filling (more than 1.00 times). | 0.80 | S |
| 3 | In all ten bins with a stiff mouth the discs pass, with 2,000 in the bin, at less than 1.12 times the stone's speed. | 0.55 | S, G |
| 4 | Over the 19 bins the speed's ratio ranks as the rate's ratio does (rank correlation 0.8 or more). | 0.75 | S |
| 5 | In no bin do the discs pass more than 3 in 100 slower under twice the filling. | 0.70 | S |
| 6 | In all nine bins with a free mouth the discs pass, with 2,000 in the bin, at more than 1.08 times the stone's speed. | 0.25 | G |

The mean of my odds is 0.58.

Why these odds. Lines 2 and 4 are the reading itself: if a load adds speed and little else, the speed's ratio must
follow the rate's from bin to bin, and the stream must come a little thicker and no more. Line 1 puts a band on
"little", and one seen bin of four already lies outside it; bins that hesitate change how often they hesitate, and
the rate between pauses takes that for thickness. Line 3: the three bins with a stiff mouth that I have seen pass at
1.06 to 1.09 times the stone's speed; the mouth alone, with free-rolling discs pressing from above, may well pass
faster. Line 5: the lowest ratio I have seen is 0.98, and nineteen bins have nineteen chances of a low one. Line 6
I expect to fail: a free mouth under a stiff ring gets a sparse stream, and I do not think that a sparse stream is
pressed out, whatever the mouth's own rolling; but I do not know, and it is the line I am most curious about.

What each outcome would mean. Lines 2 and 4 held: in these bins too, what a load adds to the rate is speed. Line 4
failed: the reading was a tale about two bins. Line 6 failed and 3 held: how fast the discs leave is not a matter
of the mouth's own rolling; it is made further up.

## What a line does not say

- One bin, one hole, two fillings, four starts. The speeds are the discs' own as their centres pass the level of
  the bottom; no force is in this sheet.
- The nineteen bins are not nineteen independent trials of one thing: they share their starts and their places.
- A rank correlation over nineteen bins says that two columns go together, not why.

## Sealed with this sheet

`score13.py`, `made_up13.py`, `ruler-13.out`.
