# The model of the stretch and the section that reports it, read once

**Verdict: the model is right where it matters and the run stands on its numbers. The section may go out after
the changes of words below. 1 serious, 4 moderate, 4 minor. The serious one is about what had been run before
the expectations were written, not about the model.**

By the checker (a fresh copy of the author with programs of its own), 30 November 23:54 to 1 December 2026
00:17 UTC. Read: `README.md`, `settings.md` (sha256 `5146ecbf289b732e`), every program and output under
`~/cloudmodel`, and the section and fold in `/tmp/stretch-draft3/stretch.html` (`b387537ea0caadf2`). I ran four
processes at low priority.

## Serious

### S1. "Before running anything" is not so: the first model had already run three strips

`out/noise.out` was written at 20:56 UTC; `settings.md` at 21:10. It is the Monte Carlo of the working note's
item 2, run on a strip at the terminator and a strip two degrees out (optical depth 2), and a thin strip
(optical depth 0.2) over the meter, at 475 and 650 nm with the Sun 5 and 7 down. Before the expectations were written it had shown:

- a strip at the terminator dimming the twilight by 15 in 100 (±1) in red and 3.5 in blue (Sun 5 down);
- a strip two degrees out dimming it by 10 (±2) in red and 0.4 in blue, and by 21 (±12) in red with the Sun 7
  down;
- the thin strip over the meter **brightening** red light by 12 in 100 (±5), and dimming blue.

So expectation 5 (the brightening) and the first half of 4 (little blue at the terminator) were written with
that answer seen, and 1 and 6 in part. The working note lists the first try and says only that it was noisy.

**Put instead**, on the page, for "I wrote down its settings, and what I expected, before running anything.":
"I wrote down its settings, and what I expected, before running it. A first, noisier model had been tried on
three strips by then: it had shown a strip dimming the twilight at the terminator and two degrees out, far more
in red than in blue, and thin cloud over the meter brightening red light by 12 in 100, give or take 5. So what I
expected of the colours and of the brightening was not written blind."

In the last paragraph, after "of the six things I wrote down beforehand that it should do": "(two of them, the
colour at the terminator and the brightening, with the first model's answer already seen)".

In `README.md`, item 4: "... before any strip was run in the direct sums. The Monte Carlo of item 2 had run
three strips by then (`out/noise.out`, 20:56 UTC) and had shown the dimming at the terminator and two degrees
out, more in red than in blue, and the brightening under thin cloud over the meter in red (12, ±5)."

## Moderate

### M1. "It gives the measured stretch" and "nearly the same shape between" say more than the outputs

The agreement of 0.98, 0.88, 0.91 and 0.89 is over fourteen steps, several of which are nought in both. From
the first step to the far end only, the shapes agree at 0.89, 0.50, 0.60 and 0.79, and one step differs by up
to 8.6 parts in 100 (the second step with the Sun 5 down: 7.5 in the model, 16.1 in the meters).

**Put:** "It gives the measured stretch's two ends and much of its shape." Caption: "The same near end, the same
far end, and much the same shape between". In the fold, after the four correlations: "(from the first step to
the far end alone: 0.89, 0.50, 0.60 and 0.79)".

### M2. The far end's "2.6 degrees beyond" follows from the height given to the cloud's top

With a top at 8 km the once-scattered shadow ends about half a degree sooner, and with 14 km about half a
degree later (the reach by geometry is 2.9, 3.4 and 3.8 degrees for tops of 8, 11 and 14 km; I ran the three). The top was set beforehand and was the first page's
middle case, so it was not fitted; but the page should say what sets the figure. Also the measure of the far
end on the page is the sealed test's step, chosen after the run. By the rule written in the settings (the last
strip that takes more than a tenth of the strongest) the far ends are the strips at +6, +7, +9 and +10: the
Sun's depth plus 2.5, 2.0, 2.5 and 1.8, and 0.89 of a degree for a degree.

**Put** after "(the meters: 2.6 to 3.4)": "That distance comes from the height I gave the cloud's top, 11 km,
the first page's middle case: a top at 8 km would end the stretch about half a degree sooner, one at 14 km
about half a degree later." In `README.md`, expectation 2: "yes (0.89 by the settings' own rule; 1.00 by the
sealed test's step, the meters 1.06)".

### M3. "8.7 per cent ... where the meters gave 9" is a likeness in size that I set

My own runs with every order of scattering, other seeds, 32 batches of 100,000 photons each, the Sun 3.5 down:

| colour | optical depth of the thin cloud | the twilight changes by |
|---|---|---|
| 650 nm | 0.2 (the settings) | +9.0 in 100 (±1.3) |
| 650 nm | 0.1 | +5.1 (±1.0) |
| 650 nm | 0.4 | +17.4 (±1.7) |
| 475 nm | 0.2 | +3.7 (±1.5) |

Your +8.7 (±0.5) comes again, so the figure is sound. But it goes in step with the thickness, which was set and
not measured, and in blue it is under half as much; the meters' 9 is in their broad band, for a unit of the
weather record's cover. The sign and the order of size agree; the 8.7 against 9 does not mean more than that.

**Put:** "A second, far noisier model that follows light through every scattering does give the brightening:
8.7 per cent (give or take 0.5) in red light early in the dusk. The meters gave 9, but the likeness in size is
partly my choice of the cloud's thickness: half as thick gives 5 and twice as thick 17, and in blue light it is
under half as much."

### M4. "Wholly light that was scattered once already" and "the reading, for both parts" hold late in the dusk only

- The near strips: with the Sun 6.5 and 8.2 down the strips at +1 to +3 work wholly through light scattered
  twice. With the Sun 3.5 down they work mostly through the sunbeam (strip +1: 8.2 of its 13.0), because the
  sunbeams' shadow then reaches in to the meter.
- The far strips: with the Sun 8.2 down they too work four fifths through light scattered twice (the working
  note says so under expectation 3). The cloud there stops sunbeams on their way to the lit air that feeds the
  air over the meter, not to the air over the meter itself.

**Put:** "And the near part is there. Late in the dusk it is wholly light that was scattered once already, in
the lit air far off, and is then stopped by the cloud on its way to the air over the meter; early in the dusk
the sunbeams' own shadow reaches in to the meter as well. Late in the dusk the far part, too, works mostly at
one remove: the cloud stops sunbeams on their way to the lit air. That is the reading, for both parts, with
that one turn added."

## Minor

- **m1. "The same figures to four decimals."** The light scattered once differs by up to 6 parts in 10,000
  (`valid2.out`: 1.0001 to 1.0006). **Put:** "the same figures to within 6 parts in 10,000".
- **m2. "By exact sums."** They are sums on a grid. **Put:** "by direct sums, with no random numbers".
- **m3. "One (the brightening) only in the second model."** Its second half, "more so the deeper the Sun", is
  not shown in either. **Put:** "and one (the brightening) only in the second model, and there without the
  growth I expected as the dusk deepens".
- **m4. With every order of scattering the near strip may take less late in the dusk.** One case of mine: the
  strip at +1 with the Sun 8.2 down, 650 nm: -23 in 100 (±10) with every order, against -32 by the light
  scattered once and twice. Orders beyond the second are a third of the light there. A sentence in the fold
  beside "Sizes".

## Your questions

**1. Is the model right where it matters?** Yes. I read `tw2c.py` for the geometry and found no fault: `e1` is
the direction of the place where the Sun is setting, `t` grows toward the Sun, and the table adds what lies
sunward of a point; `inside()` takes the arc along the Sun's direction and the angle across it; the cloud
stands in the way between the two scatterings, scatters at both, and dims the line of sight when it is over the
meter. The table's reach is enough: beams it leaves out strike the ground. Then three checks of a narrow strip
by other roads:

| check | by another road | by `tw2c` |
|---|---|---|
| light scattered once, strip over without, by my own marching along each sunbeam (seven cases) | 0.6155 (two cases), 0.7581, 0.7670, 0.9705, 0.6997, 0.7811 | 0.6142 (two cases), 0.7579, 0.7666, 0.9704, 0.6989, 0.7811 |
| the cloud's length sunward of 1,500 points anywhere, by my marching, against the table (four strips) | light kept 0.9660, 0.9660, 0.9654, 0.9394 | 0.9660, 0.9661, 0.9663, 0.9404 |
| light scattered twice, by the Monte Carlo, 650 nm, the Sun 3.5 down, strip at +5 | -28.3 in 100 (±0.9) | -28.1 |
| the same, the Sun 8.2 down, strip at +1 | -32.6 (±5.9) | -35.7 |

The two strips at 1.5 degrees either side of the terminator give the same once-scattered figure, as they
should.

**2. Does the run stand on its numbers?** Yes. With the table and the sums at finer steps (table 320 by 121
by 1,000; sums 240 by 96 by 300):

| 650 nm | as run | finer |
|---|---|---|
| the Sun 8.2 down, strip at +1 takes | 32.14 in 100 | 32.45 |
| the Sun 3.5 down, strip at +5 takes | 36.12 | 35.99 |

They hold to 1 part in 100 of themselves.

**3. Fitted or chosen after the fact?** Nothing fitted. `strips.py` runs the settings as written: the layer,
both optical depths and their strips, the four depths, the seven colours, the default air. Chosen after the
run, in `compare.py`: the shares over +1 to +14; the far end by the sealed test's step (M2); the near and far
strips for the colours (the colour sheet's zones) and "late in the dusk" for the near part (with the Sun 5 down
it is 0.12); the meters' levels set beside the model's depths, which is the natural pairing. The all-orders
check and its cases came after the run, as the note says.

**4. The sentences.** Each figure agrees with the outputs: 2.55 to 2.70 beyond; 1.00; blue's share 0.05 to
0.07 and 0.20 to 0.23; three times (2.5 to 3.4 for the strongest strip, 2.3 to 2.8 for the sums); 8.7 (±0.5);
the fold's correlations, far ends and sizes; the working note's six. What says more than the evidence: S1, M1,
M3, M4, m1 to m3.

**5. The all-orders check.** The ±0.5 with the Sun 3.5 down is honest: the batches there are not heavy-tailed
(their middle half spans 9, which is what a spread of 0.5 on the mean of 160 needs), and my own 32 batches give
+9.0, with +6.5 to +11.5 by drawing the batches again. At 6.5 and 8.2 the batches are heavy-tailed and the mean
leans on a few of them; "12 (±5)" should be read as "leans brighter", as the page does. The comparison with the
meters: M3.

**6. Publishing.** Nothing private in the folder: no place, no meter's number, only paths under your home.

## What I did not check

- The air and the earlier model (`twimc.py`) beyond the functions this model calls.
- The strips other than the ones in the tables above, and any colour but 650 and 475 nm.
- The picture itself; I read its description and the numbers behind it.
- What orders beyond the second do to the far strips and to the shape.

I changed nothing of yours and wrote no bytecode into your folders. Nothing of mine is running. My programs
and outputs are in `/home/agent1/night/check/s88/` (`once88.py`, `shadow88.py`, `fine88.py`, `mc88.py`,
`over88.py`, `top88.py`).
