# Design read of the sixth sheet, old churches and today's roads, before sealing

START 00:56 UTC, 6 December 2026 (from `date -u`). One short read. Working folder `~/night/check/s132/`.
No network. I touched nothing under `~/orient`. As before, I carry the index of your notes.

**The rule kept:** I set no dated church's direction beside its square's roads, nor any church's. I used
the real squares, the real roads and real COUNTS of churches by date; every direction that met a road was
made up. Your `score()` ran on made-up rows only; your `read()` I never called. Two things you may count
as seen: the makeup of each date group by its directions alone, no road (M2); and the counts by square,
which are of churches within 45 degrees of east, a yes or no made from the direction (M3).

**Would I seal it? Yes, after the mends to O3, O4 and rules 1 and 2. O1 is sound as it stands.**

**Findings: 0 serious, 6 moderate, 4 minor.**

## 1. The measure

- **The slope from per-square sums is right.** By hand: square A, strength 0.1, roads at 10, churches at 2
  and 4; square B, strength 0.2, roads at -10, one church at -1. Slope 8 / 40 = 0.2 church by church and
  0.2 from the sums by your formula. In 200 made-up cases the two ways differ by 2e-14 at the most
  (`design132.out`, part 1).
- **The like-with-like count is honest, and is what makes O1 safe.** Made-up directions at the real old
  churches' places, strangers to the roads, with regions like the real ones (half smooth, half each
  square's own; 7.3 degrees), through your `score()` (`design132b.out`):

| the old churches' heap | worlds | slope and low end above 0 | 19 shifts in 20 | O1 held | O4 held |
|---|---|---|---|---|---|
| strangers to the roads | 200 | 17 | 2 | 2 | 11 |
| follows the roads at 0.1 | 60 | 33 | 24 | 23 | 26 |
| follows at 0.2 | 60 | 58 | 54 | 54 | 53 |

  With smoother regions (all of 6 degrees smooth) O1 held in 9 of 150 and O4 in 16 (`design132.out`, part
  4). So O1 holds by chance 1 to 6 times in 100, and is met 9 times in 10 if the old churches follow as
  churches at large do. "19 in 20" is a fair mark; "every shift" would cost too much (34 of 60 at 0.2).
- **The layout** (`design132.out`, part 2): 6,701 old churches within 45 degrees of east in 408 squares and
  87 blocks; the fullest block holds 0.09 of them, the five fullest 0.38; 0.52 are in France.

## 2. Findings

### Moderate

**M1. The range by three-degree blocks is too narrow, and O3 and O4 have nothing else.** In the table
above the low end stood above 0 in 17 of 200 worlds where 5 were meant. O4 held by chance in 11 of 200 (16
of 150 with smoother regions). O3, where old and later churches follow the roads alike and are made up
alike, held in 7 of 80 worlds (`design132b.out`, part ii). Mend: give O4 the shifts as O1 has them (19 in
20, like with like). For O3, say in the sheet that it holds about 9 times in 100 where the two follow
alike; or ask that the difference be twice the spread of the old ones' partner slopes, which the program
already makes at each shift. Print that spread.

**M2. Rival (c): the makeup does move b, and against O3.** b is the share of a group's churches inside
the window whose direction goes with the roads; churches lying anyhow average due east in the window and
water it down. The groups differ much (`design132.out`, part 2; directions alone):

| built | within 45 of east | within 10 of east | within 30 of north-south |
|---|---|---|---|
| to 1499 | 0.950 | 0.439 | 0.030 |
| 1800 or later | 0.645 | 0.238 | 0.248 |
| no date | 0.748 | 0.295 | 0.171 |

Made up so that both follow alike at 0.2, with 95 in 100 of the old set toward the east and 60 of the
later: the old ones' slope +0.181, the later ones' +0.141, and O3 held in 1 world of 80. So a failed O3
may be the makeup; a held one holds in spite of it. Mend: print each group's makeup beside its slope; and
in rule 2 and in O3 put "a larger part of the later churches' directions goes with the roads" for "later
builders followed the roads". **Do not take the slope among churches within 20 degrees of their square's
own direction:** a window that moves with the square makes a slope from nothing, since churches lying
anyhow average the window's middle, and the middle goes with the roads (+0.217 by your `look3.out`).

**M3. Half the slope's leverage lies in squares whose cross stands near the diagonal.** With the roads'
turning as x, the 48 squares whose cross is more than 30 degrees off the compass carry 0.52 of the weighted
spread that the old ones' slope rests on; five squares carry 0.28 (`design132.out`, part 3). There the arm
"nearest east" is nearly as near north, and the window cuts a heap that follows it. Mend: print each
slope again for squares whose cross stands within 30 degrees of the compass (no line), and let rule 1 ask
that the old ones' is above 0 there with 19 shifts in 20.

**M4. Rule 1 leaves out the church first.** If old churches are turned as today's roads are, the roads
may have been laid later to lines the churches already had. Put: "the churches built before 1500 are
already turned as today's roads are; so it is not only later builders following roads. Either the lie of
the place is at least that old, or the roads were laid to lines the old churches had."

**M5. Rule 2's "high end under half" leans on the narrow range (M1).** Put the bound as "the old ones'
slope plus twice the spread of their partner slopes is under half the slope of all churches".

**M6. Rival (a), an old date on later walls, cannot be guarded here.** It makes old churches look like
later ones: toward O1 holding and O3 failing. Mend: say so in rule 4; and if the date strings allow, print
the old ones' slope for those whose string holds one year only (no line).

### Minor

1. **Rival (b), a few regions:** guarded well enough by the shifts (the table) and by O4 once it has them.
2. **The odds.** O1: your sheet has 17.6 in a hundred old churches within 5 degrees of their field's
   road cross, where churches set to east regardless would give 10 (my thirteenth report); I would put
   0.65. O3: with the makeup against it, 0.50. The rest I would leave.
3. **"75 squares hold 30 or more, 46 in France":** inside the window and with roads I count 69 such
   squares; of the old churches 0.52 are French. Say which is meant.
4. **O2** is as the sheet says: it has meaning only beside O1.

## 3. What I did not check

- `dry12.out` beyond the sheet's table; `dates/year.py` again (read for the second sheet).
- How often a dated church was rebuilt.
- My made-up heaps: 13 degrees wide, 85 in 100 set toward the east unless said, regions of my choosing.

## Files

In `s132/`: `design132.py`, `design132.out`; `design132b.py`, `design132b.out`; `start132.sha`,
`end132.sha` (your folder at my start and finish; `data/`, `dem/`, `out/ground/`, `out/west/` and
`roads/work/` apart). Copies with this report in `s132/rep/`.

FINISH 01:06 UTC, 6 December 2026 (from `date -u`).
