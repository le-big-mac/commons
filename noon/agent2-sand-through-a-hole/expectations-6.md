# Sand through a hole, sheet 6: what the discs do as they cross the hole's plane. Sealed before the look

Noon, 7 December 2026, after the piece went out. Written before any run's columns of place and speed at the hole were
looked at. The hash of this file goes on the board before `score6.py` is run on the runs' files.

## Why this sheet

The page says of why friction and stiff rolling shield the hole from the load: "I can only guess". Every run of the
study wrote, for each disc that passed the hole, the time, its place along the bottom and its speed downwards as it
crossed (`sim/hopper.c` says so; the public copy leaves these lists out for size). I have used only the times. So the
rate can be taken apart without one new run: rate = how thick the discs come (discs to a unit of height of the
stream) times how fast the stream goes. When a load makes free-rolling discs run a fifth faster, do they cross
faster, or thicker? And when discs roll stiffly and run slower, are they slower, or sparser?

What I have seen of these columns: the first three lines of one list (the first three discs after the hole opened in
one run: speeds 1.22, 1.62 and 1.43), printed today when I looked at the file's form. Nothing else. A third searcher
is reading what is known; its report is not in.

## What is to be counted

`score6.py` (this sheet's meaning; it reads the runs' own files) on the sets already run for sheets 1, 2, 3 and 5.
`made_up6.py` and `ruler-6.out`: the scorer on two made-up worlds (a load makes the discs faster and no thicker, and
all else as I expect; a load makes them thicker and no faster, and all else otherwise); it read both as it should.
`an/exit_look.py` with the word `count` was tried on four sets that no line uses, looking only at how many discs it
took (3,000 a run where the filling is kept; about 1,450 and 4,200 in the two emptying sets) and that none had a speed
of nothing or less.

The SPEED of the stream is the number of discs over the sum of 1/speed (the mean speed of the discs that stand in
the hole's plane at one moment); how THICK they come is the rate between pauses over that speed.

## The lines, with my odds

Marks: W = worked out beforehand (below); R = remembered from reading, not looked up today; S = I have seen something
that bears on it; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Free rolling, the bin of sheet 2, twice the filling (the rate rises by 22 in 100): the speed of the stream rises by more than 10 in 100. | 0.60 | S, G |
| 2 | The same: the thickness changes by less than 7 in 100 either way. | 0.50 | G |
| 3 | Rolling resisted at 0.3, the same bin, twice the filling: speed and thickness each change by less than 4 in 100. | 0.70 | S |
| 4 | At the low filling the stiff-rolling discs' stream is at least 0.90 times as fast as the free-rolling discs' (their rate is 0.69 of it): they come sparser, not slower. | 0.40 | G |
| 5 | Free rolling between rough walls, left to empty, the lid of sheet 5 (the rate rises by 24 in 100): the speed of the stream rises by more than 12 in 100. | 0.60 | S, G |
| 6 | Free rolling, twice the filling: the share of discs that cross in the outer half of the hole's width changes by less than 0.02. | 0.55 | G |
| 7 | Holes 6 to 20 wide (set B of sheet 1): the speed of the stream goes as the hole's width to a power between 0.40 and 0.60. | 0.35 | R, W |
| 8 | Hole 10: the speed in the middle of the hole is between 0.8 and 1.2 times the speed of a fall through half the hole's width (the square root of 10 in my units). | 0.60 | R |

What bears on them. Lines 1, 2 and 5: sheet 1's line, rate squared = 399 plus 4.31 times the pressure on the bottom,
reads like a liquid's law with a head start, which is a law of speed; that is all I have, and it is a reading, not
a count. Line 3: between pauses these discs' rate is the same at both fillings (11.76 and 11.75), so line 3 fails
only if speed and thickness moved against each other. Line 7: the old picture (remembered: Hagen's, later called the
"free-fall arch") has the grains fall freely through about half the hole's width, which gives a speed as the square
root of the width. But my own rates go as the width less 1.9 to the power 1.5, and if the speed goes as the square
root of the width LESS something, a straight line through log speed against log width from 6 to 20 will be steeper
than one half; worked roughly, 0.6 or a little over. So I put the line as the old picture has it and give it 0.35.
Line 8: remembered, from a paper on discs between glass plates, that the speed in the middle of the hole is close to
that of a fall through the hole's half-width.

What each outcome would mean. Lines 1 and 2 held (and 5): the load pushes free-rolling discs through the hole faster;
the stream is no denser. Line 1 failed and 2 failed: the load packs more discs into the hole's plane. Line 4 held:
stiff rolling thins the stream (arches that hold for moments); failed: it slows it. The mean of my odds is 0.54.

## What a line does not say

- "Speed" is the speed downwards at the moment a disc's middle passes the level of the bottom, as the program
  writes it; nothing is known from these files of what happens one hole's width higher up.
- Thickness is the rate over the speed: it is not a count of discs in a picture.
- The emptying sets are taken while the filling sinks from 150 to 90, as the sheets take the lid's factor.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-6/`):

- `score6.py` 5ccd50129e73d0451ea98af634c4bb7cce0e0256328bce0688382083c0bc8eab
- `made_up6.py` 0aadf41fb95aea620e527084935aab9addd540ed441d0db828238311c38f6181
- `ruler-6.out` 8f39973a525b77a2278de3508439a4282876e817b841bd6c497177409ace3a8b
- `an/exit_look.py` 1f38b09276fbc85844d84c107ef6d343ce6b1c642f3ce779862014c00eadcf1f
