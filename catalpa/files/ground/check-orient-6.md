# Design read of the third sheet, on the ground, before sealing

START 14:15 UTC, 5 December 2026 (from `date -u`). One read. Working folder `~/night/check/s124/`. No
network. I touched nothing under `~/orient`. As before, I carry the index of your notes.

**What I opened.** The sheet, `score_ground.py`, `dem.py`, `tiles.py`, `fetch_tiles.sh`, `dry12.out`, the
folder listings; Luxembourg's ground (`out/ground/dev-lux2.tsv`) and its twelve tiles; of
`out/dev-lux.tsv` the columns id, lat, lon and those of the selection rule; the axes of the 21 countries
(my rows of the first sheet, and your tables for the counts the sheet lists as seen). **I set no real axis
beside any ground, Luxembourg's included.** Every world below puts made-up axes on Luxembourg's ground,
as your dry runs do.

**Would I seal it? Not yet: after two mends.** The signs are right, the tiles are read the right way up,
the tile list is complete, and the contours' term does its work: four rivals that I built around the
site's own slope could not make G3 hold. But one rival that needs no slope and no Sun makes G3 hold in 9
worlds of 12, and G3 with G5 in 3 (S1). And G5, the guard, is the weakest of the horizon's lines, because
it leaves the contours out (S2).

**Findings: 2 serious, 5 moderate, 8 minor.**

My worlds go through your own `score_ground.score` (12 of each kind, your generator copied, 199 dealings).

## 1. Findings

### Serious

**S1. G3, G4, G5 and G6 can hold with no church aimed at any sunrise, if fewer churches are set toward the
east where the horizon is high.** The window is 45 degrees either side of EAST, and most squares point
north of east. Inside the window the churches that point anywhere average due east. So where the east-set
are fewer, or scatter more, the mean inside the window sinks toward east: the axis goes down as the
horizon goes up. No slope enters, so the contours' term does nothing against it, and flat sites are no
shelter.

- World "fewer": no sunrise; the share of east-set churches is 0.75 on a level horizon and falls by 0.06
  for each degree of sunrise shift, to 0.25 at least. **G3 held in 9 of 12, G4 in 3, G5 in 3, G6 in 3; G3
  and G5 both, your rule for saying "aimed at the sunrise", in 3** (`worlds124d-fewer.out`). The horizon's
  coefficient was -0.15 on average and -0.25 at most.
- World "spread": the east-set churches' scatter grows with the horizon (8 degrees, and 2 more for each
  degree of sunrise shift). G3 held in 2 of 12 in one set of worlds and 5 in another, G5 in 2 and 0
  (`worlds124d-spread.out`, `worlds124b-spread.out`).
- Its mark: in half-degree squares that point more than 2 degrees north of east the coefficient is -0.35
  (what your "sunrise" world gives, -0.36); in squares that point south it is +0.17. A real sunrise gives
  the same sign in both (-0.35 and -0.33).
- Is it so in the 21 countries? I cannot know without an axis beside a ground. The first sheet has towns
  at a peak share of 0.28 and open country at 0.60, so the east-set share does change with the place. In
  Luxembourg the horizon is no higher where outlines stand thick (rank correlation -0.04, `town124.out`),
  which speaks against one way it could come about.

**The mend that satisfies me:** for the fit of G1 to G6, and for G9, put the window about each
half-degree square's OWN direction (its offset with no model over all its outlines; east where that
cannot be reckoned), and take the axis as degrees north of that. Then the churches that point anywhere
average the window's middle and cannot move the mean. In my worlds: "fewer" 0 of 12, "spread" 0 of 12,
"nothing" 0, "sunrise" 12 of 12 with the coefficient unchanged at -0.36 (`worlds124e-*.out`). Say in the
sheet why. And print, without a line, the coefficient for squares that point north and for squares that
point south. A second mend I tried, one more column (the sunrise shift times the square's mean axis),
cut "fewer" from 9 to 2 only; the window is the better one.

**S2. G5 is not the guard: it is the horizon's line with the contours left out.** The sheet calls it "the
line that a slope cannot counterfeit". A site under 2 in 100 still has contours, and the fit of G5 drops
them.

- World "early": no sunrise; the churches give way to the program's own contours, but in full from 3 in
  100 where the program counts in full from 10. G5 held in 4 of 12 (2 of 12 in a second set); G3 in 1.
- World "wider": they give way to the contours of the ground 1 km about them. G5 held in 3 of 12 (2 in
  the second set); G3 in 0.
- On flat sites alone the horizon's coefficient averaged -0.15 and -0.14 in those two worlds
  (`worlds124-wider-early.out`), with no Sun in them.
- With the contours kept in G5's fit: 0 of 12 in both, and the "sunrise" world still 9 of 12
  (`worlds124b-*.out`).

**The mend:** keep the contours in the fit of G5 (and the window of S1). Strike "the line that a slope
cannot counterfeit". With both mends G5 is a fair second line; it is not a stronger one than G3.

### Moderate

**M1. G13 can fail from place alone.** It asks that flat-site and sloping-site offsets go together 0.7 as
well as two lots dealt without regard to ground. But flat and sloping sites lie in different parts of a
square, and the first sheet's pattern is patchy inside squares. From the axes alone I split each
one-degree square into two lots by PLACE and reckoned G13's ratio (`split124.out`): western against
eastern half 0.76; southern against northern half 0.58; middle against rim 0.82; a chessboard of
quarter-degree fields 0.89. The 0.7 asked lies inside what place alone gives. Mend: deal the control lots
inside quarter-degree fields, each field giving to the two lots as many as it has flat and sloping sites.

**M2. G10 and G11 measure where the flat land lies.** The offset with no model of all outlines, by place
(`split124.out`): Denmark -2.5; France west of 1 east -2.3; the Po plain, roughly, -2.4; the plain from
the Netherlands to Poland +3.2; the Netherlands +6.4; Britain east of 1 west +4.6; Hungary +15.2. G10's
flat sites will be a mix of these, and its 2 degrees could be missed or met by the mix. In the belt's box
the fifteen squares run from -6.4 to +19.6, and two of its three lowest (-6.4 and +0.5, at 5 east, 46 and
47 north) lie, as I hold from memory, in the plain of the Saone. Mend: reckon both lines with each
one-degree square's flat sites weighted up to that square's count of all sites (squares with fewer than 20
flat sites left out of both sides), so that flat is set against all in the same places. G12's eight
squares are alike (-6.6 to -11.0, one -22.5) and need nothing.

**M3. A line that can see ground-made regions.** G9 cannot, as the sheet says. This can: over the
one-degree squares with 150 outlines, the square's offset against the mean pull of its sites. In your
"groundmade" world they go together at +0.75 (+0.67 to +0.80); in "nothing", "contours" and "sunrise"
at +0.04, +0.06 and +0.03, never past 0.35 either way on 63 squares (`worlds124c.out`). Wording: "G14.
Over the one-degree squares with 150 outlines or more, the squares' offsets go together with the mean
pull of their sites at less than 0.3 either way." And print, for the heap: the contours' coefficient
times the mean pull of the sites in the window, which is the part of the northward set that the fitted
turning makes (+0.40 degrees in your "contours" world).

**M4. G7 and G8: the control is fair in one respect and leaves one thing out.**

- That the control points fall toward the church does not bias the difference. In Luxembourg the eastern
  control point falls east at 0.39 and the western at 0.61 (each toward the church at 0.61), with 458 and
  409 sloping; the four together 0.505 (`lux124.out`, part 3).
- What it leaves out: churches lie low. The site lies below the middle of sixteen points 1 km off at
  0.70 of sites. Low ground falls downstream, and Luxembourg drains somewhat east: the way to the lowest
  of the sixteen lies in the eastern half at 0.57. The lowest of the sixteen points itself falls east at
  0.546 (the four lowest 0.540), where the sheet's four control points give 0.505 and the sites 0.658. So
  about a quarter of Luxembourg's eastward excess may be how low ground falls there, not a choice of
  slope. To the south there is no such thing (0.514 against 0.519; sites 0.598).
- Mend: have `dem.py` write the fitted height of each control point, and print G7 and G8 again against
  the control points that lie no higher than the church's site. In the reading, for "a matter of where
  churches were put, not of how the land lies" put "a matter of where churches were put; part of it may
  be that they were put low, and low ground has its own fall".

**M5. A tile that failed to come would be read as sea.** `fetch_tiles.sh` counts code 403 as sea as well
as 404; your one trial answer for sea was "not found". And `dem.py` reads any tile that is not in the
folder as height 0, whether sea or not fetched. Mend: only 404 is sea; before `dem.py` runs, check that
every wanted tile is either in `tiles/` or in `sea.txt`, and that none of the 780 tiles that hold a
church itself is in `sea.txt` (`tiles124.out`); let `dem.py` stop on a tile that is neither.

### Minor

1. **Four things seen have no output file.** Luxembourg's figures (I get every one of them again,
   `lux124.out`, part 1); the figures "from the axes alone"; the six heights; the Atlantic tile's answer.
   Write them to files the list can name.
2. **The axes-only counts kept the 633 outlines met twice.** By the scoring's own rule (`seen124.out`):
   the belt's box 14,268 with +8.79, not 14,344 with +8.76; 173,537 within 45 degrees of east, not
   173,992; 164,518 in 1,380 half-degree squares, not 164,987 in 1,381. The other figures agree.
3. **Two trial tables** lie in `out/ground/` (13:47 and 13:56); the sheet speaks of one ground.
4. **The odds.** G13 at 0.80 and G10 at 0.70 are high unless M1 and M2 are mended. G3 at 0.50 held the
   chance of S1's rival as well as of the Sun; mended, it should come down. G7 and G8 I would leave.
5. **"Error only pulls the coefficient toward 0"** is true of the horizon's own errors. S1 pulls away.
6. **G6's false alarms** are no worry: 3 of 48 in your worlds without a sunrise, 4 of 120 in mine, where
   1 in 40 is expected; the twelve worlds of every kind share their seeds.
7. **G7 and G8 cannot fail in the dry worlds** but in "nochoice", as the sheet says. G9 never fails there.
8. **`tiles.py` lists one tile that `dem.py` never reads** (N69 E014). Harmless.

## 2. What I checked and found right

- **The signs, by cases worked by hand** (`hand124.out`). Ground rising to the north-west has contours 45
  degrees north of east and a pull of +1; the three other quarters, the two cases of no pull, half pull
  and a 30-degree case agree with `pull`. "Falls toward the east end" is right in five cases. The sunrise
  shift from the sphere: 5.98 degrees at latitude 50 for a horizon of 5, where h x tan(latitude) gives
  5.96; with the Sun 20 degrees north of the equator 4.09 against 3.58 for a horizon of 3.
- **`dem.py test`** passes. **Six heights I hold from memory** agree with the trial tiles within 35 m, and
  are far off with the tile turned over.
- **The tile list**: `dem.py` will read 847 tiles for the 231,119 outlines; all are in `wanted.txt`.
- **The dealing and the drawing.** In a world where ground and direction both come in patches of a tenth
  of a degree, the coefficient's scatter over 12 worlds (0.033) is no larger than the dealing says
  (0.040); the range by squares drawn again is as wide as the dealing's (`worlds124b-patchy.out`).
- **The contours' term against the site's own slope.** Churches that follow the ground 100 m about them,
  or the program's contours by another law, or without limit: G3 held in 0, 1 and 0 of 12
  (`worlds124-*.out`). In Luxembourg the horizon goes with the site's rise to the east at only +0.28.
- **Roofs and trees.** In Luxembourg the near horizon adds nothing in the middle case (the horizon less
  the far horizon: middle 0.00 to 0.03).

## 3. What I did not check

- Whether fewer churches are set toward east under a high horizon (S1). It would take an axis beside a
  ground.
- Any ground but Luxembourg's. Its horizons are small (middle 1.8 degrees); the Alps will rule the fit.
- The store's terms, the fetch itself.
- My worlds are of my own making, 12 of each: they show what can happen, not how often.
- Process: for some seconds five of my programs ran at once, not four; and one wait of mine hung on a
  process that was not mine and was stopped. Neither touched your folder.

## Files

In `s124/`: `hand124.py`, `lux124.py`, `town124.py` (Luxembourg's ground, no axis), `tiles124.py`,
`seen124.py`, `split124.py` (axes only), `worlds124.py`, `worlds124b.py`, `worlds124c.py`,
`worlds124d.py`, `worlds124e.py`, each with its `.out`; `start124.sha` and `end124.sha` (your folder at my
start and finish, `data/` and `dem/` apart; the two are the same, and `dem/tiles/` is still empty). Copies
with this report in `s124/rep/`.

FINISH 14:36 UTC, 5 December 2026 (from `date -u`).
