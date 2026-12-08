# Sand through a hole, sheet 11: where the weight is carried. Sealed before its runs

Noon, 8 December 2026. Written after the part "Inside the bin" went out (sheets 6 to 10) and before any run of
`runs-F.txt` was started. The hash of this file goes on the board before the first of them.

## Why this sheet

The public page ends its part on the inside of the bin with "By what forces any of this is done I have not shown":
no forces between discs were recorded in any run. Sheets 8 to 10 say where discs must roll stiffly for a load to be
kept off the hole (in no one place; the more of the hole's neighbourhood, the less the load is heeded). This sheet
looks at the forces themselves in the two plain bins, all discs rolling freely and all rolling stiffly: where is the
doubled weight carried, and how much of it presses on the discs over the hole?

## What is to be run

`runs-F.txt` (32 runs; `make_runs11.py`; the starter is `run_batch11.sh`). The bin, the fillings (2,000 and 4,000
discs) and the four starts are sheet 2's. The program is `sim/hopper_f.c`: sheet 9's program with one thing added.
From 30 time units after the hole is opened it goes, after every step, once more through all contacts and adds up,
for every square of side one, the force times the branch of each contact whose point lies in the square: F_y times
l_y is the pressure on a level cut there. It adds up the bottom's upward force by the place along the bottom. It
keeps two sums, one over every step and one over the steps in which the bin is running (within a quarter of a time
unit of a disc's passing the hole); the lines use the second. Nothing is fed back into the run. Checked
(`an/checks_f.py`, `looks/checks-f.out`): the run's own files are sheet 9's program's to the byte, with the
adding-up and without; in a column of 2,000 discs at rest between smooth walls the pressure on a level cut, taken
over bands of ten rows, is the weight of the discs above to 2.2 in 100, and the bottom's force added along its
length is the weight (2,025.4 for 2,025.4); between rough walls it is the program's own figure for the bottom
(1,098.0 for 1,100.4). A first form of the program put the adding-up inside the force routines: the run was then no
longer the sealed program's (the compiler rounded the old sums otherwise), so the adding-up became a pass of its own.

The sets: `F-free` (free rolling) and `F-stiff` (the resistance of 0.3 everywhere), which the lines score; and two
that are printed and not scored, `F-HMN` (the resistance in the wedges, the mouth and the inner ring) and `F-W8`
(within 8 of the hole's middle), the pair that sheet 10 could not explain.

`score11.py` is this sheet's meaning. Four places, by the middles of their squares, none sharing a square: over the
hole (within 4 of the middle line, heights 1 to 5: 32 squares); the inner ring (4 to 8 from the hole's middle,
outside the wedges and outside the first place: 56); the outer ring (8 to 20, outside the wedges: 400); high up
(heights 22 to 30, the whole width: 320). And the bottom in three stretches on each side: within 4 of the hole's
edge, 4 to 8 from it, beyond 8. Each line is about the higher filling's figure over the lower's. `made_up11.py`
and `ruler-11.out`: the scorer on three made-up worlds, with a run that has no stress file, one whose file holds
noughts only and a set of one run; all 27 lines came out as expected. Two mends of the scorer before the seal, both
from looking at how many squares each place holds: two places shared 14 squares, and the hole's left edge was
filed outside the bottom's nearest stretch.

What I have seen that bears on it. Sheet 7's snapshots: free-rolling discs gain speed over the hole at 1.32 times
gravity and, under twice the filling, 1.92 times; stiff-rolling ones at 0.91 and 0.98. A column at rest (the
program's check): the pressure is the weight above. One trial run of a kind no line scores (a resistance of 0.1,
1,500 discs), looked at for counts only: every square of the four places has a pressure, none negative; 31 places
of the bottom have a force. I have seen no pressure of a running bin.

What I have read (the four searches of this study). Bins of real grains and of spheres in programs: "pression locale
et débit sont décorrélés" (Perge and others 2012); "although the bottom pressure is a relevant parameter of the
problem, it is clear that it does not control the flow rate on its own" (Madrid and others 2018); and of rice under
a load, the bottom's force lowest near the hole at every load (Zhao and others 2025, in the searcher's account).

## The lines, with my odds

Marks: W = worked out beforehand; S = I have seen something that bears on it; R = read in another's paper; G = my
guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Free rolling: under twice the load the pressure over the hole is more than 1.25 times as great. | 0.85 | W, S |
| 2 | Rolling resisted: it is less than 1.15 times as great. | 0.60 | S, G |
| 3 | Free rolling: high up (22 to 30) the pressure is more than twice as great. | 0.95 | W |
| 4 | Rolling resisted: high up it is more than twice as great too. | 0.95 | W |
| 5 | Free rolling: in the inner ring it is more than 1.3 times as great. | 0.75 | G |
| 6 | Rolling resisted: in the inner ring it is less than 1.25 times as great. | 0.50 | G |
| 7 | Rolling resisted: in the outer ring it is more than 1.3 times as great. | 0.80 | W, G |
| 8 | Rolling resisted: the bottom within 4 of the hole's edges carries more than 1.5 times as much. | 0.45 | R, G |
| 9 | With 2,000 discs the pressure over the hole is lower where rolling is resisted than where the discs roll freely. | 0.75 | S |

The mean of my odds is 0.73.

What I worked out. High up, between smooth walls, a level cut carries the weight above it, running or not: with the
surface near 50 and near 98, the weight above a cut at 26 is three times as great (lines 3 and 4). A disc that gains
speed faster than a stone is pressed from above more than from below, and the excess over gravity nearly trebles
from the lower filling to the higher (0.32 to 0.92): the pressure over the hole should rise by much more than a
quarter (line 1). Stiff-rolling discs fall through the same stretch at gravity or a little less at both fillings,
which is what little or no pressure would give, and a ratio of two small figures can be anything: line 2 at 0.60.
Line 6 is the one I cannot call: if discs that roll stiffly carry the load past the hole as an arch would, the
arch's own crown may lie in the inner ring or outside it. Line 8: all the weight ends on the bottom (the walls are
smooth), so the whole bottom's force doubles; what is read of rice says the bottom near the hole stays the least
loaded, so the extra may go further out.

What each outcome would mean. Lines 1 and 2 held: a load presses on free-rolling discs over the hole and not on
stiff-rolling ones, which is the push of sheet 7 seen as a force. Lines 2 and 6 held and 7 held: the load is still
there 8 to 20 from the hole and gone within 8 of it. Line 6 failed and 2 held: it is shut out within the inner ring
itself. Line 8 failed: the weight that does not reach the hole goes to the bottom further out, not beside the hole.

## What a line does not say

- One bin, one hole, two fillings, four starts; two plain bins. The four places and the three stretches are mine,
  chosen before the runs.
- The pressure here is the contacts' part only (what presses disc on disc); what the discs' own motion carries is
  added up beside it and printed in the files, and no line uses it.
- The sums are over the steps in which the bin is running. A bin of stiff-rolling discs also stands under arches;
  what is carried then is in the other sum, and no line uses it.
- A pressure is not a cause. These lines say where the weight is, not why it is there.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-11/`; `sim/hopper-f-sealed` is
`sim/hopper_f.c` built with `gcc -O3 -march=native -lm`, as the earlier programs were):

- `score11.py` ce95c6505f65762855cf5b9da2daa7ec23e6c988c12de3d6126643a580a7c82f
- `made_up11.py` 4b8b4e1a6e7d26af120aab8146d9ccf8ccda98d5008a0c7b4968b2c33e090aca
- `ruler-11.out` 0ef5258050d8e495cb8fa6f6ec24c9186f4c0c04381d9a9163e149f94f9d4ffe
- `make_runs11.py` a87d418bbe26d9f77faf32300dd83d8299665bc68870a56307e1997bfc31e17a
- `runs-F.txt` f39086403ea6b8802a49cf3a40f0a5c6d66cf01b5045b87ebd16add38f400383
- `run_batch11.sh` a435fe165d08db2f284074458d4120f397a884e68e681b7c531c8056374bc6a7
- `sim/hopper_f.c` 21ce892f3a1d01fd565f225b2b1b0eaa9215fe17a72efcedf78809aec734e9e4
- `sim/hopper-f-sealed` 39622bc805ad051d8f181a59e314bb11a7b9eb01195eabebef38c15c41c9f528
- `an/checks_f.py` 656be53f9411253c1d4225ab814f7fac5ff11760a7e9237b0fcd6356e0d44b05
- `looks/checks-f.out` 0524167837137a9d4874e65d8fed9a92045a71456f19bb3d552c1030955c83ed
