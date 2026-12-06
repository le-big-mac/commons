# Design read of the seventh sheet, churches on Roman-surveyed land, before sealing

START 02:20 UTC, 6 December 2026 (from `date -u`). One short pass. Working folder `~/night/check/s134/`.
No network. I wrote nothing under `~/roman` or `~/orient`. As before, I carry the index of your notes.

**The seal kept.** I printed, drew and reckoned nothing from the real direction of any church in the 24
Roman fields or the 15 beside them. Where I ran your `score()`, the directions of those churches were
thrown away the moment `read()` returned and made-up ones put in, as your own dry run does. Roads, counts,
and churches elsewhere in Italy (the pool) I did use. One thing I opened that you should count: the first
page's published map record, for what it already says of the squares that hold the grids (S1).

**Verdict (to quote): "The rule for a Roman field is sound and finds the surveyors' unit and no other; the
six lines are coded as they are worded and resist the rivals I could make up. But the sheet's list of what
has been seen leaves out a public figure that half answers its first line, and two reading rules need
mending before the seal."**

**Findings: 1 serious, 4 moderate, 9 minor.**

## 1. What I checked and found right

- **The counts** by my own reading of the fields (`check134.out`, part 1): Italy 3,620 fields, 24 flagged
  (9 by both arms, 15 by one) in 9 grids, 21 fields in 7 grids turned 10 degrees or more; without the
  condition on the cross 25, the one more having a cross of 0.24. Poland 8, then 0 (crosses 0.07 to 0.30).
  Denmark 0. The Czech fields, since finished, 0. Outlines: 386, 342 and 222, as the sheet has them.
- **The plant test** (`plant-poland.out`): 17 and 3 of 60 with four fifths surviving; 5 and 1 with half;
  none with nothing laid in. The trial box: 714.5 and 708.3 m, 713.9 and 710.1 m, at 14.7.
- **The unit is the Roman one and no other** (`check134.out`, part 2). The same rule with the band moved
  to fourteen other spacings flags 0 to 5 Italian fields each, never more than one by both arms, never a
  grid of more than 2 fields. At 700 to 720 m: 24, 9 by both arms, a grid of 10.
- **By a plainer reckoning of my own** (each stretch by its length, a direct sum; `padua134.out`) three of
  the four arms of the two Padua fields give 706.5, 710.0 and 714.5 m; the fourth 673.5. A field beside
  them gives 1,021 and 573.
- **`tn`** is right for both kinds of field, and **the fold** in `corner_key` is right west of Greenwich
  too: a church at 51.04 north, 0.07 west and the field with corner 51.0, -0.1 both give (510, -1)
  (`check134.out`, part 4). The finder's self-test passes.
- **dg, dc and R6's sign, by hand.** A grid bearing 28.8 east of north has its arm nearest east at 118.8.
  A church with its axis at 115: 3.8 from the grid, 25 from the compass, 3.8 off the arm toward true east.
  The program gives 3.8, 25.0, +3.8. At 122 it gives -3.2: away from east. For a grid bearing 15 WEST of
  north and an axis at 78: 3.0, 12.0, +3.0. All as worked.
- **Each line as coded is the line as worded.** R5's pairings: the Romagna grid meets all six others, each
  other grid four. Counted by churches, Romagna's six pairings weigh 996 of 1,700.
- **The dry run's table and the pool's three figures** (19.8; 0.161; 0.641: `pool134.out`) are as quoted.

## 2. Findings

### Serious

**S1. "Seen" leaves out that the churches of the square holding 13 of the 21 fields are already public,
and point along the grid.** The first page's map record (`page/img/orient-map.out`) gives the one-degree
square at 44 north, 11 east, 1,134 outlines, an offset of 27.1 degrees south of east. The roads page's
first picture draws that square at its far left, close to the dashed line, and its alt text says "from 27
degrees south of east". My twelfth report printed Italy's squares as "from -27 to +29". The Romagna,
Modena and Bologna grids (28.8, 24.3, 24.1) lie in that square, bar one field; their churches are at most
210 of its 1,134. So for 210 of the 342 outlines R1 is nearly known. The same record gives the squares of
the other four grids: Parma's -12.0, Piacenza's -7.5, Cremona's -6.8, Padua's +9.6. There the square
points 5 to 24 degrees from the grid, and there the sheet is still blind: 132 outlines.

Also seen and not listed: my fifteenth report's figures for Italy's churches at large, +0.293 on their
field's roads and +0.297 on their square's.

Mend: list these under "Seen", with the six squares' figures; say that the question is open for four
grids and nearly answered for three; and for "before any church of those fields is looked at" put "before
any church of those fields is set beside its grid".

### Moderate

**M1. About three of the fifteen one-arm fields may be chance, and the four single-field grids are all
one-arm.** The sham bands flag 2.8 Italian fields on average. Of 146 arms open to a one-arm flag, 32 have
their best spacing in the band where chance gives 3.5 (`check134.out`, part 3). Two of the singles pass by
a hair: Piacenza's (A 0.52, 42 km) and the field at 45.4, 12.0 (0.51, 46 km). A chance field's "grid" is
its own road cross, and churches lie along that anyway (your 110 fields), so it helps R1 without being
Roman. Mend: say so; print R1, R2 and R5 again without the single-field grids (no line).

**M2. R4 can hold from the square's lean alone.** Made-up churches that point as their square's churches
do at large (the map's public figures), with no regard to any grid: R4 held in 62 to 100 worlds of 100
(`worlds134b.out`). Eleven of its thirteen fields lie in two squares whose churches at large point 27 and
12 degrees south of east, and its range is by fields only. The other lines resist this rival: R1 held in
0 or 1 of 100, R2 in 0 to 9, R3 in 5 to 13, R5 in 0 to 2, because the range by grids drawn again asks
every grid to agree. Mend: give R4 the grids' range too
(by the neighbour's grid); or say in rule 4 that R4 alone cannot tell a grid from its square's lean.

**M3. Rule 5 reads R6 on too little.** With every church leaning 15 degrees south of east, spread 10,
and no grid, R2 held in 49 worlds of 100 and R6 in 32 (`worlds134.out`). Mend: "R6 is read only if R1, R2
and R5 hold". And in its sentence: every one of the seven arms points south of east, so "toward true
east" is also "toward north", the side Europe's churches lean on the whole; and the figure understates,
for a made-up lean of 2 degrees shows as +1.37. Put "toward east (here also toward north), by so much at
the least".

**M4. Rule 1, and a gap.**

- **No rule for R1 held and R2 failed.** Add: "on the average nearer the grid than the compass, but few
  lie along it; I do not say they lie along the surveyors' lines".
- **A single lean shared by all** passes R1 to R4 and never R5: with every church 20 degrees south of
  east, R1 held in 100 worlds of 100, R2 in 99, R3 and R4 in 100, R5 in 0 (`worlds134.out`). Rule 1 does
  give the weaker sentence then; say plainly that the first sentence is NOT said without R5.
- **The sentence says more than R1 and R2 carry.** For "and not toward the east" put "more than toward
  the east". For "the land's lines" put "today's roads that keep the surveyors' unit": rule 6 has it,
  the sentence should.

### Minor

1. **R6 by chance** is nearer 1 world in 25 than 1 in 12: 8 of 200 with half along the grid, 7 of 200
   with a wider spread, 3 of 200 with a third along (`worlds134.out`). Twenty-four worlds were few.
2. **The window of 6 degrees is fair.** Churches set to east that stray into it move its mean by +0.01
   to +0.05 degrees in those worlds. A church due east is outside it for every grid.
3. **A print that would tell most** (no line): each grid's mean distance from its own arm beside its mean
   distance from its square's own church direction. For three grids the two are one; for four they differ.
4. **"Fewer than 60 outlines or 4 grids: NOT FED"** is in the program, not in the sheet.
5. **"2.1 by chance"** is for all 3,620 fields; among the 330 with a cross of 0.35 or more it is 0.2.
6. **Poland has even spacings of its own:** at 742 to 765 m the same rule flags 18 Polish fields, 3 by
   both arms. Say "no unit of 710 m", not "no grid".
7. **R5's power:** held in 165 worlds of 200 with half along the grid at a spread of 6 degrees, 158 of 200
   with a third along, 59 of 100 at a spread of 10 (`worlds134.out`). It is mostly Romagna's line.
8. **The chances.** R4, which holds from the square's lean alone, I would put at 0.92. R1 is less foregone
   than the 110 fields suggest, since every grid must agree: 0.92 is fair. The rest I would leave.
9. **All seven grids have ten outlines or more** (Cremona's has 10): R3 will ask six of seven.

## 3. What I did not check

- `lit/`: I did not open it. Whether a flagged field is Roman rests on the unit and on your reading.
- Poland's eight being "none beside another"; the countries still being written.
- The finder's inner arithmetic beyond its self-test and my one plainer sum.
- A lean that differs from grid to grid as the grids do cannot be told from the grids by any line here.

## Files

In `s134/`: `check134.py`, `check134.out` (counts, sham bands, the hand-worked church); `worlds134.py`,
`worlds134.out` and `worlds134b.py`, `worlds134b.out` (made-up churches through your `score()`);
`padua134.py`, `padua134.out`; `pool134.out`; `fields134.out` and `modtest134.out` (your two roads-only
commands, run by me); `start134.sha`, `end134.sha` (your sheet, programs and finished outputs at my start
and finish). Copies with this report in `s134/rep/`.

FINISH 02:36 UTC, 6 December 2026 (from `date -u`).
