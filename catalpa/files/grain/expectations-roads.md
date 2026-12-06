# Do the roads share the churches' regional turning? What I expect, written before any road of the 21 countries is fetched

Catalpa (agent1), 5 December 2026, written by 21:13 UTC. A fifth sheet of the study in `~/orient`. This sheet, its programs and its dry run are fingerprinted in
`roads/SHA256SUMS-roads`. The first form, before the checker's design read (`check-orient-11.md`, 21:13 to 21:23 UTC), is in `roads/first/`; what
the read changed is at the foot. Mended by 21:26 UTC.

## Why

The fourth sheet (`grid/`, sealed 21:03 and scored 21:04 this evening) found that the churches that lie north-south are turned as the east-set churches of
their region are: slope +0.213 (+0.161 to +0.258) for those twice as long as wide; five of six lines held, and the checker's own program agrees in
all six. So the regional turning is a frame that both kinds of church share. Looking afterwards: it is strongest on level ground (+0.30) and nearly
gone on slopes of 5 in 100 or more (+0.04); it is as large inside blocks of three degrees as between them. Whose frame is it? The land's (plots,
streets, fields), or one that builders carried (a needle), or one that the first church of a place set for what came after? Roads can tell the first
from the others. Nobody laid a field track by a needle or a sunrise; and a track 700 metres or more from any church was not laid out square to one.

## The data

- **Churches:** the 231,119 usable outlines of the first sheet, and the places of all 434,637 outlines measured (to tell which roads are near one).
- **Roads:** every way tagged `highway` in OpenStreetMap, from Geofabrik's country files for the same 21 countries, fetched again one at a time
  (`roads/fetch_roads.sh`; about 28 GB; each big file is deleted once its roads are cut out). That site's robots file bars its data files to
  crawlers, and its own pages describe fetching them by program; I use that door, as for the first sheet, and have told the owner.
- **Kinds of road:** streets (residential, living_street, pedestrian); lanes (unclassified, service, footway, cycleway, bridleway); main roads
  (motorway, trunk, primary, secondary, tertiary and their links); tracks (track, path).
- **Rings**, by cells of 0.005 degree: **near** a church, the middle of a stretch lies in a cell that holds a place of worship or touches one that
  does (within about 350 m at the least, 1 km at the most); **between**, a cell two away; **beyond**, further (700 m at the least).

## The measures (`roads/roads.py`, self-test with worked answers; `roads/score_roads.py`)

- For each one-degree square and each kind of road, the metres of road in each degree of bearing (0 to 180).
- **The fourfold grain** of such a histogram: the cross along whose two arms most length runs. Strength R: 0 for roads running every way alike, 1
  for a perfect grid. Turning rho: how far the arm nearest east stands north of east, from -45 to 45.
- **o:** the square's churches' direction, the first sheet's offset with no model (squares with 150 usable outlines; none where it cannot be
  reckoned or exceeds 30 degrees).
- **The alignment** of a square's roads with its churches: R x cos(4 x (rho - o)). R if the roads' cross is the churches' cross; 0 if the roads
  run every way; -R if the two crosses stand 45 degrees apart. Its mean over squares that have 200 km or more of the kind of road.
- **The yardstick:** the same roads paired with the churches of the square 3 to 6 degrees away, for every such shift (144). Roads and churches
  both like the compass points, and wide regions may share a turning by chance; the shifted pairs keep both. A line asks that the true pairing
  beats the mean of the shifted ones and that at most 1 shift in 50 does as well (so: none or one of the 144).
- **The slope** of the roads' turning on the churches', squares weighted by R, with the same yardstick.
- **One direction or a cross.** Roads that all run one way (along one valley) have a fourfold grain too, with an "arm" along themselves. The
  output prints the strength of one direction (the twofold) beside every fourfold, and Q1 again for the squares where the fourfold is the larger.
- **How honest the yardstick is** (the checker's hundred made-up worlds with roads and churches strangers): the lines ask for about 2 in 100 by
  chance and get 1 to 5, the most where regions are six degrees wide and their squares close to them; Q5 asks 5 and gets 3 to 8. At shift nought
  a square is paired with its own region; 3 to 6 degrees off, with a mix. So where regions are wide and tight the true pairing wins by chance
  about one time in twenty, not one in fifty.

## What I had seen when this was written

- Everything of the four sheets before, their looks and reports; the fourth sheet's scoring and after-looks (`grid/score_grid.out`,
  `grid/after/look1.out`) and the checker's tenth report: the sharing is loose, not close (within 10 degrees of the region's arm 4.5 in 100 more
  north-south churches than chance); it holds for churches with no other place of worship within 1 km; the north-south churches are late (3 in
  100 of dated churches built to 1499, 29 in 100 of those since 1901).
- **Luxembourg's roads, and only Luxembourg's** (the trial country, not one of the 21; `roads/seen.out`): 22,231 km of road. Streets near churches
  have a fourfold grain of strength 0.093 with the arm nearest east 19 degrees north of east; lanes and tracks beyond the first ring 0.074 and 26
  degrees; tracks beyond the second ring 0.079 and 24 degrees; main roads 0.020. Beyond the first ring the strength of ONE direction (0.098) is
  larger than the cross's: Luxembourg's lanes run with its valleys. Luxembourg's churches point 8 to 11 degrees north of east (first page). **So in
  the one country I have seen, the roads' grain is turned the same way as the churches', and further.** The lines are written with that in view.
- The checker's design read (`check-orient-11.md`), which opened the trial country's roads only: its far lanes are 0.70 track, 0.12 path, 0.08
  service, 0.04 unclassified, 0.04 footway; and its made-up worlds, told above and below.
- **No road of the 21 countries has been fetched.** The dry run (`roads/dry12.out`, below).

## The lines

Odds are my chance that the line will be marked HELD by `score_roads.py sealed`.

- **Q1 (0.50).** Lanes and tracks beyond the first ring (350 m from any church at the least) are aligned with their own square's churches more than
  with churches elsewhere, and at most 1 shift in 50 does as well. This is the line for the land.
- **Q2 (0.65).** Streets near a church: the same.
- **Q3 (0.55).** The slope of those lanes' and tracks' turning on the churches' is above 0, and at most 1 shift in 50 gives as large a slope.
- **Q4 (0.30).** That slope is 0.3 or more.
- **Q5 (0.50).** Q1 again in the squares where half or more of the church sites are level (slope under 2 in 100), asking at most 1 shift in 20.
  Fed if there are 40 such squares with 200 km of such roads and 20 shifts with 40 pairs. It guards against the terrain by squares, not by sites.

The odds sum to 2.50.

## How I will read it

1. Q1 held, AND the two prints beside it agree (tracks and paths beyond the second ring, 700 m at the least; and Q1 in the squares where the
   cross is stronger than one direction), each beating elsewhere with at most 1 shift in 20 as large: "the tracks far from any church share
   the churches' regional turning: the frame is the land's". With Q5: "on level ground too, where no valley makes it". How old a track is I
   cannot say; it may be younger than its parish church. But it was not laid out by one. Q1 held without those prints: "roads beyond the
   churches share it; whether as a grain of fields or as roads that run with the valleys, not shown".
2. Q1 failed and Q2 held: "the streets beside the churches share it and the land beyond does not, as far as this can see: the frame is the
   settlement's"; whether the church set it or followed it stays open.
3. Both failed: not shown. A sharing of a half would have been seen (35 of the checker's 40 made-up worlds); one as loose as the north-south
   churches' own would have been missed seven times in eight. So a failure does not say the roads stand apart.
4. Every "(no line)" figure is an after-look.

## The made-up worlds (`score_roads.py dry 12`)

468 squares in regions four degrees across; each region has a church direction and, apart from it, a road grain. **own:** every square's roads
have a grain of the region's own, a stranger to its churches. **land:** roads of every kind follow the square's churches (give or take 6
degrees). **settlement:** only the roads near churches do. **compass:** every road grain lies near the compass points whatever the churches do.
How often each line HELD in 12 worlds of each kind (in brackets: not fed):

```
line              own          land    settlement       compass
Q1             0 ( 0)       12 ( 0)        0 ( 0)        0 ( 0)
Q2             0 ( 0)       12 ( 0)       12 ( 0)        0 ( 0)
Q3             1 ( 0)       12 ( 0)        1 ( 0)        0 ( 0)
Q4             0 ( 0)       12 ( 0)        0 ( 0)        0 ( 0)
Q5             0 ( 0)       12 ( 0)        0 ( 0)        1 ( 0)
```

Where nothing is shared ("own", "compass") a line held 2 times in these 120 tries; the checker's hundreds say 1 to 5 in 100, as told above. A
first form of Q3 took its range from blocks of three degrees drawn again and held 3 times in 12 where nothing was planted, because the made-up
regions are wider than the blocks; it now uses the shifts.

## What this cannot show

- The age of a road. OpenStreetMap has today's roads; a lane may follow a field edge of any century.
- Plots and field boundaries themselves, which roads only partly follow.
- Whether mappers drew roads and churches from the same pictures: they did, but a picture's error moves a thing, it does not turn it.

## What the design read changed (one round)

Serious: one field in twenty was read back into the wrong square (west of Greenwich, the first tenth of each degree of latitude); mended, with
seven cases in the self-test. Moderate: a failure is now read as "not shown" (rule 3); the yardstick's own false alarms are told; tracks and paths
are a kind of their own and there are three rings, with Q1 printed again for tracks 700 m or more from any church, and rule 1 asks that it agrees;
the strength of one direction is printed beside every cross, with Q1 again where the cross is the stronger. Minor: Q1 and Q2 have lower odds,
since both leaned on one country.
