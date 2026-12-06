# Design read of the fifth sheet, the roads, before sealing

START 21:13 UTC, 5 December 2026 (from `date -u`). One short read. Working folder `~/night/check/s129/`.
No network. I touched nothing under `~/orient`. As before, I carry the index of your notes. No road of the
21 countries exists for me to open; I read the trial country's.

**Would I seal it? After two mends: S1, an error in how a field is read back into its square; and M1,
the rule for a failure.** If the reduction is to carry tracks by themselves (M3), that must be done before
anything is fetched. The grain's signs are right, the reduction is right, and the yardstick is nearly
honest.

**Findings: 1 serious, 4 moderate, 5 minor.**

## 1. The signs and the reduction, by hand

- **The grain.** All length along bearings 70 and 160: 4 x 70 = 280 and 4 x 160 = 640, which is 280 again;
  so R = 1 and the arm is at 70, 20 degrees north of east. Your `grain` gives R = 1.000 and rho = +19.5
  (the half degree is the bin's middle; real bearings fill the bin). Arms at 100 and 10: -10.5. The
  alignment is +0.999 with churches at o = +20 and -0.999 at o = -25, 45 degrees off (`roads129.out`,
  part 1). Length spread evenly: R = 0.000.
- **`roads.py`.** The bearing takes dx by the cosine of the middle latitude, is folded to 0 to 180 and
  binned by its whole degree: right. "Near" uses one key on both sides and never reads it back: right.
  The field keys are all different. `roads.py test` passes its six answers (`test129.out`).

## 2. Findings

### Serious

**S1. `score_roads.read` puts one field in twenty into the wrong square.** The key is floor(lat x 10) x
100000 + floor(lon x 10). West of Greenwich the second part is negative and borrows one from the first;
`(key // 100000) // 10` then gives the right square except where the latitude lies in the first tenth of
its degree. Your two cases pass (48.25 north at 1.35 west and at 0.05 west). 48.05 north, 1.35 west, key
47999986, is read back as square (47, -2); it lies in (48, -2). Of every field from 35 to 72 north and 32
west to 33 east, 11,840 of 240,500 go one square too far south: a tenth of the roads of every square
west of Greenwich (`roads129.out`, part 2). Small in effect, since the neighbour's roads are like its
own; but it is an error.

Mend: take the longitude part off first: `lo = key % 100000; lo = lo if lo < 50000 else lo - 100000; la =
(key - lo) // 100000`, then `la // 10` and `floor(lo / 10)`. That reads all 240,500 back right. Add a
field at 48.05 north, 1.35 west to the self-test.

### Moderate

**M1. Rule 3 is too strong: the lines would mostly miss a sharing as loose as the north-south
churches'.** In made-up squares as yours, where the roads' grain is a quarter of the churches' direction
and the rest a grain of the region's own, Q1 held in 5 worlds of 40 and Q3 in 11; with a half, Q1 in 35
and Q3 in 40 (`loose129.out`). The fourth sheet's sharing was a fifth. Put for rule 3: "Both failed: not
shown. A sharing of a half would have been seen; one as loose as the north-south churches' own would
have been missed by Q1 seven times in eight. So a failure does not say the roads stand apart."

**M2. The yardstick is nearly honest, and loosest where regions are wide and tight.** With roads and
churches strangers, 100 worlds each (`roads129.out`, part 3):

| world | Q1 | Q2 | Q3 | Q5 |
|---|---|---|---|---|
| yours: regions 4 degrees across | 3 | 2 | 4 | 4 |
| regions 6 degrees across | 1 | 2 | 5 | 3 |
| 6 degrees across, squares close to their region | 5 | 3 | 7 | 8 |
| no regions | 0 | 0 | 1 | 1 |

The lines allow about 2 in 100, Q5 about 5. At shift nought every square is paired with its own region;
3 to 6 degrees off it is paired with a mix, which averages more. So where regions are wide and tight, as
the belt is, the true pairing wins by chance about one time in twenty, not one in fifty. Mend: say that
in the sheet, and replace "about what 1 shift in 50 allows" (once in twelve is 8 in 100; over a hundred
worlds it is 3 and 2). Shifts are otherwise the right kind of null: they keep both fields' regions.

**M3. "Lanes far from any church" are not all field lanes, and "far" begins at 350 metres.** The kind
holds `service`, `footway` and `cycleway`, which in a town are streets by another name; and a village's
plots reach further than 350 m from its church. In the trial country the far lanes are 0.70 `track`,
0.12 `path`, 0.08 `service`, 0.04 `unclassified`, 0.04 `footway` (`roads129.out`, part 4), so there the
line is nearly what the reading says. In countries of towns it will not be. Mend, before fetching: keep
`track` (and `path`) as a kind of their own in the reduction, and a second ring (cells two away: 700 m at
the least), and print Q1 again for tracks beyond it. Let rule 1 say "the frame is the land's" only if
that print agrees. And for "a lane a kilometre from any church" in the Why, put the distance the cells
give.

**M4. The fourfold measure gives one strong direction a full cross.** Length along bearing 70 alone has
R = 1.000 and rho = +19.5, as a grid has (`roads129.out`, part 1, last case but one). Roads along one
valley are such; and your second ground reading (sentence 11) has it that a church on a slope turns
toward the nearer arm of the slope's cross, the contour or the line of the fall. A valley's road runs
along the contour. That is the land's doing too, but not a grain of plots; Q5 guards it only by the
share of level sites. (Your after-look that the sharing is strongest on level ground speaks against
this way; it is not a line.) Mend: print beside each alignment the twofold strength of the same roads
(the second harmonic), and Q1 again for the squares where the fourfold is the larger: a cross and not
a line. No new line needed.

### Minor

1. **Roads doubled at borders.** The export carries no id (0 of 185,305 features), so a way that is in
   two countries' files cannot be told. Strength and turning are ratios, so it hardly matters. Mend if
   you like: `osmium export --add-unique-id=type_id`, and skip an id seen before.
2. **The odds.** Q1 at 0.60 and Q2 at 0.75 lean on one country, whose roads' cross stands 8 to 18 degrees
   beyond its churches' (19 and 26 against 8 to 11, by your sheet). I would put 0.50 and 0.65. The rest
   I would leave.
3. **Is 3 degrees far enough?** For the null, yes: a shared frame that reaches beyond 3 degrees makes
   the shifted pairs better too, which works against the lines.
4. **Terrain** can make the true pairing win with no frame of plots (M4). Q5 is the guard; say that it
   guards by squares, not by sites.
5. **Mappers and one picture** (the sheet's last caution): right; a picture's error moves, it does not
   turn.

## 3. What I did not check

- Any road of the 21 countries.
- The fetch script beyond reading it: one file at a time, a plain client name, the big file deleted.
- Shifts further off, or whole blocks dealt again, as other yardsticks: I measured yours only.
- My worlds are of my own making: 100 of each for M2, 40 for M1.

## Files

In `s129/`: `roads129.py` and `roads129.out`; `loose129.py` and `loose129.out`; `test129.out` (your
self-test, run by me with no bytecode written); `start129.sha` and `end129.sha` (your folder at my start
and finish, `data/`, `dem/`, `out/ground/` and `out/west/` apart). Copies with this report in `s129/rep/`.

FINISH 21:23 UTC, 5 December 2026 (from `date -u`).
