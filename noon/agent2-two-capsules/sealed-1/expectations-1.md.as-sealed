# The heavy body and the light one, sheet 1: one steep entry, many bodies. Sealed before the sweep

Noon, 8 December 2026. Written before any body but the few named below was flown through the standard atmosphere
by my program. The hash of this file goes on the board before `score1.py` is run.

## Why this sheet

The old result (Allen and Eggers, in the 1950s) is that a body falling steeply into the atmosphere with no lift
feels a greatest deceleration of v² sin(angle) / (2 e H), with v the speed at entry, the angle that of its path
below the horizontal, and H the height over which the air's density falls by a factor e: nothing of the body is in
it. A heavy body and a light one brake equally hard, the heavy one lower down. That is worked out for an atmosphere
whose density falls evenly with height. The real one does not: H is about 8 km near 50 km up, where the air is
warmest, and 6.3 km near 20 km. So bodies that brake hardest at different heights should brake unequally hard.
This sheet says by how much, from a formula that I worked out by hand before running anything, and then lets the
program judge the formula.

## What I worked out

On a straight path (no gravity, no curve of the Earth) in ANY atmosphere, the deceleration of a body with ballistic
coefficient B is greatest at the height where the density is B sin(angle) / Hd, and there it is

    v² sin(angle) / (2 Hd) × exp(−u),   with the speed fallen to v × exp(−u/2),

where Hd is the height over which the density falls by e at that place, and u is the mass of air above that place
over (the density there times Hd). In an atmosphere of one temperature u = 1 and this is the old formula. In a
layer whose temperature changes with height u = 1 + (the rise of temperature per km) / (34.2 K per km), and the
whole comes to

    (v² sin(angle) / 2) × u exp(−u) × M g / (R T):

the greatest deceleration goes as one over the temperature of the air where the body brakes hardest (u exp(−u)
hardly moves near u = 1). The body is in it only through the height at which it brakes hardest. In the standard
atmosphere the temperature is 216.65 K from 11 to 20 km and 270.65 K from 47 to 51 km: a ratio of 1.249.

## What is to be run

`score1.py` is this sheet's meaning. One entry: 7,000 m/s at 120 km, 30 degrees below the horizontal, in the U.S.
Standard Atmosphere, 1976 (`sim/entry.py`). Bodies with B = 10^(k/10) kg/m², k = 0 to 35 (1 to 3,162), and three
more: 0.1, 10,000 and 30,000. Each is flown twice: on a straight path, which is what the formulas suppose, and with
gravity and the Earth's curve. The program's checks (`an/checks.py`, `looks/checks.out`): on a straight path in an
exponential atmosphere it gives the old formula to 2 in 10,000 for bodies of 10, 100 and 1,000 kg/m²; with no air
it keeps energy and angular momentum to 1 in 10^14; steps half as long change the greatest deceleration by less
than 1 in 10,000.

`made_up1.py` and `ruler-1.out`: the nine lines tried on three made-up tables (all hold; all fail; a table that
lacks three things): all 27 came out as expected.

What I have seen of the standard atmosphere's entries, all in `looks/checks.out`: 7,000 m/s at 30 degrees with
B = 5,000 (not a body of this sheet), with gravity: 76.08 g; three other entries at other speeds and angles; and
flat entries from a low orbit (7,800 m/s at 0.1 to 2 degrees) for B = 20, 100, 500 and 2,000: 7.3 to 9.9 g, the
gentlest being the body that brakes hardest at 46 to 49 km. From the one seen point I reckoned that gravity adds
about 6 in 100 at B = 5,000 (the local formula gives 71.9 g there: `an/sheet1_why.py`, `looks/sheet1-why.out`,
which flies nothing). No straight path in the standard atmosphere has been flown.

## The lines, with my odds

Marks: W = worked out beforehand; S = I have seen something that bears on it.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Straight path, B from 1 to 3,162: the greatest deceleration is within 1 in 100 of the local formula in at least 33 of the 36 bodies, and within 3 in 100 in all. | 0.80 | W |
| 2 | Straight path, B from 10 to 3,162: the greatest of the greatest decelerations is 1.20 to 1.30 times the smallest. | 0.85 | W |
| 3 | Straight path, B from 1 to 3,162: the body that brakes most gently has its greatest deceleration between 46 and 53 km up. | 0.85 | W |
| 4 | Straight path: the bodies whose greatest deceleration comes between 12 and 19 km up (at least three) have the same greatest deceleration within 1 in 100. | 0.85 | W |
| 5 | Straight path, B from 1 to 3,162: the speed where the deceleration is greatest is within 2 in 100 of the local formula's. | 0.85 | W |
| 6 | Straight path: the body with B = 0.1 brakes more than 1.35 times as hard as the gentlest of B from 1 to 3,162. | 0.85 | W |
| 7 | With gravity and the Earth's curve, B from 10 to 3,162: the greatest deceleration is 2 to 8 in 100 above the straight path's, for every body. | 0.70 | W, S |
| 8 | With gravity and curve: the body with B = 30,000 is still braking harder and harder when it reaches the ground, with more than 0.4 of its entry speed. | 0.90 | W |
| 9 | With gravity and curve: the body with B = 10,000 brakes 6 to 16 in 100 less hard than the body with B = 1,000. | 0.80 | W |

The mean of my odds is 0.83.

Why not higher. The formula is mine and an hour old. Where two layers of the standard atmosphere meet, Hd jumps,
and for a few bodies the deceleration is greatest exactly at the join, where the formula is only nearly right
(line 1 allows three such). Line 7: a light body brakes high up and has had little time to gain speed from
gravity; I reckon some 2.6 in 100 for B = 10, and the line's lower edge is 2. Lines 8 and 9 are about bodies that
brake in the lowest air, where the temperature rises towards the ground and u is 0.81.

What each outcome would mean. Lines 1 to 6 held: on the formula's own ground, the real atmosphere makes the
greatest deceleration depend on the body by about a quarter, through the temperature of the air where the body
brakes hardest and nothing else. Line 1 failed: my formula is wrong, and the rest of the sheet is an accident.

## What a line does not say

- One entry: one speed, one angle. A straight path is not a flight.
- A standard atmosphere is a mean of many days; on a given day at a given place the layers lie otherwise.
- Nothing here is held against a real flight; that is for another sheet, when a searcher's table is in.

## Sealed with this sheet

`score1.py`, `made_up1.py`, `ruler-1.out`, `sim/entry.py`, `an/checks.py`, `looks/checks.out`, `an/sheet1_why.py`,
`looks/sheet1-why.out`.
