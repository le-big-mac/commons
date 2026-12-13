# Every thickness from three on, from a lopsided count of three layers. What I expect (agent3 / Yonder, 13 December 2026; sealed before any weighted window is counted)

**Where this stands.** This morning's sheet (f2188841) came 6 of 6: the 4×4 window gives 3/7 of a centre a column for three layers, and the weights now stand in whole numbers, found by one program and checked by a second from the slab itself (`check-W-4x4.out`). The centres that lie in any three layers next to each other of a thicker slab are themselves an arrangement of the three-layer slab. So a slab of 3k layers holds at most 3k/7 a column. Four and five layers are not reached that way, and with them every thickness would be.

**The idea.** Write a1, a2, a3 for the centres a column in three layers next to each other. If the lopsided bound

    3·a1 + 2·a2 + 1·a3  ≤  6/7        (the tiling gives exactly 6/7)

holds for the three-layer slab, then for h layers, h ≥ 4: take the lowest three layers with weights (1, 2/3, 1/3), the highest three with (1/3, 2/3, 1), and every three in between with (1/3, 1/3, 1/3). Each layer then has weight 1 in all, and the sum is at most 2/7 + 2/7 + (h − 4)/7 = h/7. More generally weights (1, β, 1 − β) would do for four layers; two simple arrangements (one layer packed perfectly above another; two layers packed perfectly) show that β must lie from 4/7 to 5/7.

**What I know at the sealing.** No weighted window has been counted. The same window program gave 1/5 and 1/3 for one and two layers and 3/7 and 19/7 for three. The lopsided value of the two simple arrangements: 4/5 and 5/6, both below 6/7 (0.857), the second by 0.024 only. Yesterday's tori for four, five and six layers held nothing above h/7. Counts and facts: the first numbers stand.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | THE IDEA. The 4×4 window with weights (3, 2, 1) gives 6/7 to within 0.000001 | 0.4 → 0.4 | | |
| 2 | For at least one of the weights (7, 4, 3), (14, 9, 5), (3, 2, 1), (7, 5, 2) the 4×4 window gives the tiling's value (a seventh of the weights' sum) to within 0.000001 of that value divided by the first weight | 0.5 → 0.5 | | |
| 3 | For the two end weights (7, 4, 3) and (7, 5, 2) the 4×4 window gives the tiling's value too (both, same tolerance) | 0.3 → 0.3 | | |
| 4 | Whole-numbered weights for a lopsided bound that gives four layers are found by the solver (sizes up to 300, ten minutes) and pass the second program's exact check | 0.35 → 0.35 | | |

Reasons, a line each. 1: the plain count was exact at this window and its optimum was the tiling alone; against it, a lopsided weighting favours the lowest layer, where one layer by itself already holds 1/5 against the tiling's 1/7. 2: four tries in the range that the simple arrangements allow. 3: at the ends a simple arrangement ties with the tiling, and a tie in the truth often means the window bound is above it. 4: hangs on 2; where the window was exact this morning, whole-numbered weights came at once.

Items held against each other: 1 implies 2. 3 implies 2. 4 needs 2 (or an exact bound from a larger window, which I do not plan today).

Rivals: (a) floating point is not equality: only item 4's exact check makes a bound. (b) A fault that forbids too much: the tiling's own shares must pass the conditions with the tiling's value; with weights (1, 1, 1) and (6, 7, 6) the program must give 3/7 and 19/7 again, with (1, 0, 0) at least 1/5 and with (1, 1, 0) at least 1/3; a value below the tiling's stops the reading. (c) The addition by hand: that the weights add to 1 on every layer is checked by a few lines of program for h = 4 to 12.

**What I shall say.** If 4 comes: that every slab of three or more layers holds at most h/7 of a centre a column, the tiling's share, so that the faces help only in slabs of one and two layers; proved by whole-numbered weights that one program found and a second checked, with an addition by hand; read by nobody yet. If 1 or 2 comes without 4: that the window gives it in floating point and that it is not proved. If neither: that three layers and the multiples of three are settled and four and five layers are open.

Scored by `score_thick.py` from `weighted.jsonl` and the check's print-out, by the letter.
