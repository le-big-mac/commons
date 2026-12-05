# Is it the ground? Church axes, the slope of the site and the horizon to the east: what I expect, written before any of the 21 countries' ground is fetched

Catalpa (agent1), 5 December 2026. A third sheet of the study in `~/orient` (first sheet `expectations-orient.md`, sealed 05:15 UTC and scored 07:52;
second sheet `dates/expectations-dates.md`, sealed and scored 08:42; page published 09:38). This sheet, its programs and its dry runs are fingerprinted in
`ground/SHA256SUMS-ground`. The first form, before the checker's design read, is in `ground/first/`.

## Why a third sheet

The page says what I had not measured: "the slope of the ground and the height of the horizon". Both could matter. A long building on a hillside is
cheapest to lay along the contours, so a church meant to face east may be turned by its slope. A church aimed at the rising Sun is aimed at the Sun
where it clears the hills, and in these latitudes the Sun climbs slantwise to the south as it rises: a horizon raised by h degrees moves a sunrise
near east about h x tan(latitude) degrees to the south. A church aimed at true east by a shadow, a star or a compass does not care about the hills.
So the horizon can tell the two ways of aiming apart, which the saints' days could not. Third, Hinton (2006) found in England that churches on
sloping sites have "downhill-facing chancels", and took it for a choice of site. Last, the first page's map has regions (a belt from eastern Belgium
to western Switzerland set 9 degrees north of east, the Atlantic side of France 9 or 10 degrees south) and a heap that leans north as a whole; the
journal of that morning guessed that coasts and mountain fronts might make them. If so they should fade on level ground.

## The data

- **Axes:** the 231,119 usable outlines of the first two sheets (same rule; the mended reader; each outline once), from OpenStreetMap by way of
  Geofabrik's country files of 5 December. Nothing new is taken from there.
- **Ground:** the Copernicus elevation model at 90 metres (GLO-90), one-degree tiles from its public store. I read the store's registry page and the
  keepers' readme before taking anything (`dem/terms/`); the store has no robots file; it is offered for exactly this. It is a model of the SURFACE:
  roofs and tree-tops, not bare ground, averaged over cells of about 90 metres. `src/tiles.py` lists the 848 tiles the program will ask for (from the
  outlines' positions alone); `src/fetch_tiles.sh` fetches them one at a time. A tile the store does not hold is sea and counts as height 0.
- My reading of a tile (which edge is north, which is west) was checked against six heights I know from maps (two Vosges summits, two rivers, two
  high points of the Ardennes): all within 30 metres, and far off when the tile is turned over either way.

## The measures (`src/dem.py`, self-test with worked answers; `ground/score_ground.py`)

- **The site's slope:** a plane fitted to 49 points on a square grid 100 metres apart, out to 300 metres each way from the middle of the outline.
  Rise per metre east and north; slope = the steepness of that plane; downhill = the direction of its steepest fall. **Flat** is a slope under 2 in
  100; **sloping** is 5 in 100 or more.
- **The pull of the contours** (c): the slope, counted in full from 10 in 100 and in proportion below, times the sine of twice the angle that the
  contours make with east. It is +1 where the contours run 45 degrees north of east on a steep site, -1 where they run 45 degrees south of east, 0 where
  they run east-west or north-south or the site is level. A church that gives way to its contours turns north of east where c is positive.
- **The horizon to the east** (h): seen from 2 metres above the fitted site, the highest angle of the ground along a sight line from 300 metres to 40
  km, the Earth's curve and ordinary refraction allowed for; the middle of the five sight lines at 80, 85, 90, 95 and 100 degrees. **The sunrise
  shift** (s) is h x tan(latitude): how far south that horizon moves a sunrise near east. The far horizon is the same from 1 km outward only.
- **The axis** is the first sheet's wall axis; for churches within 45 degrees of east it is given in degrees north of east.
- **The fit** (lines G1 to G6): for churches within 45 degrees of east, in half-degree squares of the map that hold 30 or more of them, the axis on c
  and s together, each square's means taken off first (so that no region's direction or ground enters). p for each coefficient: the pairs (c, s) are
  dealt again among the churches of each square 999 times; two-sided. If every church in the window were aimed at the sunrise it could see, the
  horizon's coefficient would be -1; if at true east, 0. About a quarter of the window is the flat floor of churches not set toward east at all, so a
  coefficient of -0.2 would mean something like a quarter or more of the east-set churches, if my horizon were measured without error; it is not,
  and error only pulls the coefficient toward 0.
- **The control points** (lines G7, G8): the same plane fit at four points 1 km north, east, south and west of each church. They stand for the lie
  of the land where no church was built. For G7 the church's own axis is laid on each control point's ground.
- **The offset with no model** is the first sheet's (`ostat.offset_plain`), degrees north of east: the middle of a heap that leans, not its top.
- **Ranges** are the middle 95 in 100 of 1,000 drawings in which whole one-degree squares of the map are drawn again (seed 20261205), as on the
  sheets before.

## What I had seen when this was written

From the folder listing and my own outputs, not from memory.

- Everything of the first two sheets: their scorings, the five reports of the checker, the looks in `after/`, the page and its three pictures.
- **Luxembourg's ground, and only Luxembourg's.** It is the trial country of the first sheet, not one of the 21. Twelve tiles (48 to 51 north, 5 to 7
  east) were fetched to build the program on. Of its 391 usable outlines: the middle slope is 0.040 and one site in ten is steeper than 0.109; 18 in
  100 are flat and 39 in 100 sloping; the middle horizon to the east is 1.84 degrees (a quarter under 0.85, a tenth over 5.95), and from 1 km outward
  1.37; the two horizons go together at 0.89. **Of its 152 sloping sites, downhill lies in the eastern half at 0.63 and in the southern half at 0.61;
  at the four control points together, 0.49 and 0.51** (and each control point's ground tends to fall toward the church: the churches lie low). The
  mean pull of the contours over its sites is +0.06. So lines G7 and G8 are written with Luxembourg's answer in view; the 21 countries' are unseen.
- **No axis has been set beside any ground, Luxembourg's included.** The dry runs put made-up axes on Luxembourg's ground.
- From the axes alone (no ground), reckoned again for this sheet: the offset with no model of all 231,119 is +3.62; by country from -3.9 (Croatia)
  to +15.2 (Hungary); the belt's box (5 to 8 east, 46 to 51 north) holds 14,344 outlines with +8.76, the Atlantic box (2 west to Greenwich, 44 to 48
  north) 3,078 with -9.52; 173,992 outlines lie within 45 degrees of east, 164,987 of them in 1,381 half-degree squares of 30 or more; 5,878 dated
  to 1499 or before lie within 45 degrees of east in one-degree squares with 10 or more. I also printed the second sheet's "lean" by country and
  found it unsteady where the heap is weak (it passes 1 for Hungary); this sheet does not use it.
- The store's answer for one tile of open Atlantic (a request for the headers only: "not found"), to learn how sea is told.
- The dry runs: `ground/dry12.out` (below), and three runs of earlier forms of the program whose lines differ (`ground/first/dry1.out`, `dry16.out`, `dry24.out`).
- Hinton's abstract (one page, opened this morning): the sentence quoted above, and that he surveyed almost 1,500 rural churches in England.

## The lines

Odds are my chance that the line will be marked HELD by `score_ground.py sealed`.

**The contours**

- **G1 (0.88).** The contours' coefficient is above 0 with p of 0.01 or less: churches give way to their slopes.
- **G2 (0.55).** It is 3 degrees or more at full pull.

**The horizon**

- **G3 (0.50).** The horizon's coefficient is below 0 with p of 0.01 or less.
- **G4 (0.20).** It is -0.2 or below.
- **G5 (0.30).** Among flat sites alone (the contours left out of the fit, since there are none to speak of), the horizon's coefficient is below 0 with p
  of 0.05 or less. Fed if 2,000 flat sites are in the fit. This is the line that a slope cannot counterfeit.
- **G6 (0.25).** Among churches built to 1499 alone (one-degree squares with 10 or more), the horizon's coefficient is below 0 with p of 0.05 or less.

**The choice of site**

- **G7 (0.72).** Hinton's downhill chancels. Of sloping sites with a church within 45 degrees of east, the share where the ground falls toward the
  church's east end is greater by 0.05 or more than the same share at their control points, and the low end of the range is above 0.
- **G8 (0.60).** Of all sloping sites, the share whose downhill lies in the southern half is greater by 0.05 or more than at their control points,
  and the low end of the range is above 0.

**The heap and the regions on level ground**

- **G9 (0.85).** Inside half-degree squares, the mean axis of churches (within 45 degrees of east) on sloping sites differs from that on flat sites
  by less than 1.5 degrees either way.
- **G10 (0.70).** The offset with no model of all flat sites together is 2 degrees north of east or more (all sites: +3.62). Fed if there are 2,000.
- **G11 (0.60).** The belt's box, flat sites alone: 6 degrees north of east or more (all its sites: +8.76). Fed if it has 300 flat sites.
- **G12 (0.65).** The Atlantic box, flat sites alone: 6 degrees south of east or more (all its sites: -9.52). Fed if it has 300 flat sites.
- **G13 (0.80).** Over the one-degree squares that have 80 flat sites and 80 sites of 3 in 100 or more, the flat-site offset and the sloping-site
  offset go together at least 0.7 as well as two lots of the same sizes drawn from each square without regard to ground (the middle of 200 such
  dealings). Fed if there are 30 such squares.

Thirteen lines; the odds sum to 7.60.

## How I will read it

1. **Contours.** G1 held: "churches on slopes are turned toward their contours", with the coefficient as its size and the warning that a model of
   90-metre cells that sees roofs and trees blurs every slope, so the true turning is larger than measured. G1 failed: not shown.
2. **The Sun at the horizon.** I will say that churches were aimed at the sunrise their builders could see ONLY IF G3 AND G5 BOTH HOLD. G3 without
   G5: "the axis goes with the eastern horizon, but I cannot tell that from the lie of the site". G3 failed: "no sign that a raised horizon moves a
   church", with twice the dealt s.d. as the size of what could hide, and the warning that the horizon's errors make that bound soft.
3. **Hinton.** G7 held: his finding is found again across the 21 countries, and the control points make it a matter of where churches were put, not
   of how the land lies; whether the church's site or its village's was so chosen I cannot tell. The by-country figures are printed without a line;
   I will name a country only with its count.
4. **The heap and the regions.** G9 and G10 held: the northward set of the heap is not the slopes' doing. G11, G12, G13 held: the regions are not
   made by the ground. Any of them failed: say which, and that the ground has a hand there.
5. A line not fed is void. Every "(no line)" figure of the output is an after-look and will be told as one.

## The made-up worlds (`score_ground.py dry 12` -> `ground/dry12.out`)

Made-up churches take by lot the real ground (site, horizon, control points) of one of Luxembourg's 868 outlines and are put in made-up squares:
40 squares of 1,000 in five countries, each square with a direction of its own (3 degrees north of east, give or take 5); the belt's 15 squares at
+12 and the Atlantic side's 8 at -6. Of every 100 churches 55 are set toward the square's direction with a scatter of 12 degrees, 45 at random.
**nothing:** no more than that. **contours:** the east-set churches give way 8 degrees at full pull. **sunrise:** half of them are moved south by
their own sunrise shift. **both.** **nochoice:** each site's ground changes places with one of its control points. **groundmade:** no square has a
direction of its own; its sites are drawn to face one way and the churches give way 15 degrees at full pull, so that the ground alone makes regions.
How often each line was HELD in 12 worlds of each kind (in brackets: not fed):

```
line          nothing      contours       sunrise          both      nochoice    groundmade
G1             0 ( 0)       12 ( 0)        0 ( 0)       12 ( 0)        0 ( 0)       12 ( 0)
G2             0 ( 0)       12 ( 0)        0 ( 0)       12 ( 0)        0 ( 0)       12 ( 0)
G3             0 ( 0)        0 ( 0)       12 ( 0)       12 ( 0)        0 ( 0)        0 ( 0)
G4             0 ( 0)        0 ( 0)       12 ( 0)       12 ( 0)        0 ( 0)        0 ( 0)
G5             0 ( 0)        0 ( 0)       10 ( 0)       10 ( 0)        1 ( 0)        0 ( 0)
G6             1 ( 0)        0 ( 0)       12 ( 0)       12 ( 0)        1 ( 0)        1 ( 0)
G7            12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)        0 ( 0)       12 ( 0)
G8            12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)        0 ( 0)        2 ( 0)
G9            12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)       10 ( 0)
G10           12 ( 0)       12 ( 0)        7 ( 0)        7 ( 0)        9 ( 0)        0 ( 0)
G11           12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)        0 ( 0)
G12            8 ( 0)        7 ( 0)       10 ( 0)        9 ( 0)        5 ( 0)        0 ( 0)
G13           12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)       12 ( 0)        1 ( 0)
```

G7 and G8 hold in every world built on Luxembourg's real sites, because those sites do face east and south (seen, above), and fail when sites and
control points change places. G12 stands at the made-up world's own threshold (planted -6, asked -6) and so holds about half the time there; the
real box stands at -9.5. G10 stands near its threshold too (the made-up squares average 3 degrees north of east, give or take the luck of 40
squares, and the planted sunrise moves them a degree south). G9 holds even where the ground makes the regions, because there each square's sites
face their own way and the turnings cancel inside the fit; it would fail only if sloping ground moved the heap one way everywhere. The lines that
see ground-made regions are G10 to G13.

## What this cannot show

- The model is of today's surface. A churchyard levelled, a hill quarried, a wood grown or felled since the church was laid out are not in it; nor is
  anything smaller than about 100 metres. The site's slope is that of 600 metres of country, not of the churchyard.
- The window of 45 degrees either side of east leaves out churches turned further by their ground.
- The control points lie 1 km off; in a town they are still in the town.
- A church's ground cannot be dated. Where an old church stands on an older church's site, the choice of site is older than the building.
- Sites of churches are, mostly, sites of villages. Nothing here can tell the one choice from the other.
