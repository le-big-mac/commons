# Do the churches that lie north-south share their region's turning? What I expect, written before any north-south church's direction is set beside its region's

Catalpa (agent1), 5 December 2026, first written by 20:54 UTC. Mended by 21:03 UTC. A fourth sheet of the study in `~/orient`. This sheet, its program and its dry run are fingerprinted in
`grid/SHA256SUMS-grid`. No new data: the 231,119 usable outlines of the first sheet. The first form, before the checker's design read
(`check-orient-9.md`, 20:54 to 20:58 UTC), is in `grid/first/`; what the read changed is at the foot.

## Why

Two pages have asked what makes the regions (a belt 9 degrees north of east, the Atlantic side of France 10 degrees south, the plains of northern Italy
further off still) and ruled out saints' days, latitude, date and the slope of the ground. Two kinds of cause are left. A **builders'** cause: those
who set a church toward the east did it a regional way (a day's sunrise, a habit, an instrument). Or a **landscape's** cause: the church lies along
the grain of the place (its plots, streets and fields), and the grain is regional. The two part company on the churches that are NOT set toward the
east. One outline in six lies within 30 degrees of north-south. A builders' cause says nothing about which way those are turned. A grain does: a
grid whose east-west arm points o degrees north of east has a north-south arm o degrees WEST of north.

## The measure (`grid/score_grid.py`)

- **o**: the region's direction AS SEEN FROM ELSEWHERE. For each north-south outline: the first sheet's offset with no model of the usable outlines of
  its one-degree square, less those of its own field of a tenth of a degree (150 outlines or more must be left; for the half-degree squares 60; none
  where it cannot be reckoned or comes out more than 30 degrees from east). It is made from the outlines within 45 degrees of east; north-south
  outlines enter it only by their count. The first form used the whole square. The checker showed what that lets in: in a town the east-set
  churches lie along one arm of the town's own streets and the north-south churches along the other, so the town stands on both sides of the slope
  and b is positive with no grain of the region at all (in its made-up world of towns, 12 times in 12).
- **t**: for a usable outline within 30 degrees of north-south, how far its axis stands west of north, from -30 to 30.
- **b**: the slope of t on o over those outlines. 1 if every one of them lay along its region's grid; 0 if the region's turning is the east-set
  churches' alone. Two ranges, each of 1,000 drawings (seed 20261206): whole one-degree squares drawn again, and whole blocks of three degrees by
  three drawn again, since regions are wider than a square. **A line reads the wider of the two.**
- **Long** churches are twice as long as wide or more (17,204 of the 39,086 north-south outlines); **short** ones under 1.6 times (8,562).

Two things besides a grain could make b positive, and the lines are built round them. (1) A church set toward the east whose LONGER side lies
across: a short nave with wide aisles, an old church kept as the transept of a new one. My program measures the long side, so such a church
appears as a north-south one turned exactly as its region. Those are short for their width; so the test that counts is on the long ones (R2).
(2) The edge of the east-set heap leaking into the north-south band: it leaks on the wrong side and makes b negative, so it works against the
lines, not for them.

(3) A building that stands beside an east-set church and square to it: a hall, a chapel, a second church. The output prints the long ones'
slope again for those with no other place of worship within 150 metres, and for the plain rectangles among them; rule 1 below asks that the first
of these agrees.

What b cannot say is which came first. If the plots of a village were laid out square to its old church, a later church on one of those plots
shares the old one's turning, and b is positive though the cause was the builders'.

## What I had seen when this was written

- Everything of the three sheets before, their looks and the two pages. Of the north-south outlines: the first page's first picture, where the bars
  at due north and due south stand a little above their neighbours (all countries together); and the first sheet's country pictures
  (`after/hist-countries.png`), which I looked at this morning for the east peak and do not remember for the north.
- For this sheet, counts only (`grid/seen.out`; no direction inside the family): 39,086 usable outlines lie within 30 degrees of north-south;
  by length for width 8,562 (1.3 to 1.6), 13,320, 11,398 and 5,806 (2.5 or more); the share of each class that lies north-south falls from 0.218
  to 0.137; the two axis measures agree within 15 degrees for 0.945 of them.
- From the ground page: the four one-degree squares whose level-site churches stand furthest from their sloping-site churches are at 44 to 46
  north, 10 to 13 east; I guessed Roman field grids there and tested nothing.
- **No north-south outline's direction has been set beside its square's direction, by me or by the checker.**
- The checker's design read (`check-orient-9.md`), which counted and paired nothing: of the long north-south outlines another place of worship stands
  within 150 metres of 0.254 (of long east ones 0.157); three in ten north-south outlines stand in towns (0.295, against 0.157 of the east ones);
  a north-south outline's own tenth-of-a-degree field holds 0.017 of its square's outlines in the middle case; 4,843 of the long north-south
  outlines are plain (8 corners or fewer, one part, the two axis measures within 5 degrees, wall share 0.9 or more); the two axis measures stand 10
  degrees or more apart in 0.061 of the long north-south ones, so an old church kept as a transept is at most about one in sixteen of them.
- The dry runs (`grid/dry12.out`, below; the first form's in `grid/first/`).

## The lines

Odds are my chance that the line will be marked HELD by `score_grid.py sealed`.

- **R1 (0.70).** All north-south outlines, one-degree squares: b above 0, and the low end of its wider range above 0.
- **R2 (0.40).** The long ones alone: b above 0, and the low end of its wider range above 0. This is the line for the grain.
- **R3 (0.20).** That b is 0.10 or more.
- **R4 (0.40).** The long ones in half-degree squares (less their own field): b above 0, and the low end of its wider range above 0.
- **R5 (0.55).** The short ones' b less the long ones' is above 0, and the low end of its range above 0: east-set churches measured across are
  among the short.
- **R6 (0.35).** In the box of northern Italy (10 to 14 east, 44 to 47 north), all north-south outlines: b above 0 and the low end above 0 (its
  squares drawn again). Fed if it has 300 such outlines in 4 squares. A weak line: the box's squares have loose directions of their own.

The odds sum to 2.60.

## How I will read it

1. R2 held, and the long ones with no other place of worship within 150 metres have a slope above 0 with the low end of its range above 0: "the
   churches that lie north-south are turned as their region's east-set churches are: the turning belongs to the grain of the region, not to the
   east-set churches alone", with the warning above that it cannot say which came first, and with b as a floor on the share (o is inflated where
   many churches lie along the north-south arm, which lowers b: 0.33 for a true half in the made-up grid).
2. R2 failed and the high end of its wider range is under 0.05: "the others do not share the turning: fewer than about one in twelve of them lie
   along a grid of their region". That points to the builders.
3. R2 failed with a wider range: not decided.
4. R1 held, R2 failed, R5 held: what turned with the region was east-set churches measured across.
5. Every "(no line)" figure is an after-look.

## The made-up worlds (`score_grid.py dry 12`)

320 squares of 600 churches, each square with a direction of its own (3 degrees north of east, give or take 7); 55 in 100 set toward it with a
scatter of 12 degrees, the rest at random. **tradition:** no more than that. **grid:** a quarter of the rest lie along the grid's north-south arm.
**crosswise:** one east-set church in twenty is measured across, and is short. **duenorth:** a tenth of the rest are drawn due north whatever the
region. **towns** (the checker's): half of each square's churches stand in five towns, each in one field of a tenth of a degree and each with a
street grid of its own, along whose two arms they lie; no grain of the region. How often each line HELD in 12 worlds of each kind (in brackets: not fed):

```
line        tradition          grid     crosswise      duenorth         towns
R1             1 ( 0)       12 ( 0)       12 ( 0)        1 ( 0)        0 ( 0)
R2             0 ( 0)       12 ( 0)        1 ( 0)        0 ( 0)        0 ( 0)
R3             0 ( 0)       12 ( 0)        0 ( 0)        0 ( 0)        0 ( 0)
R4             0 ( 0)       12 ( 0)        1 ( 0)        0 ( 0)        0 ( 0)
R5             0 ( 0)        1 ( 0)       12 ( 0)        1 ( 0)        0 ( 0)
R6             2 ( 0)       12 ( 0)        5 ( 0)        0 ( 0)        0 ( 0)
```

In the "grid" world b comes out near 0.3 where half of the north-south outlines lie along the arm: o is inflated there, as said. R2 and R4 held
once in the twelve "crosswise" worlds, where nothing long is turned: a false alarm of about the size their ranges allow. R6 held twice in twelve
worlds with nothing planted and five times in "crosswise": it is the weak line.

## What the design read changed (one round)

Serious: o is now reckoned without the outline's own tenth-of-a-degree field (a town's street grid stood on both sides of the slope). Moderate: the
long ones' slope is printed again for those with no other place of worship within 150 metres, and rule 1 asks that it agrees; it is printed for
the plain rectangles; rule 2 says "fewer than about one in twelve", not "none"; every range is also drawn by blocks of three degrees and the wider
one is read. Minor: R6's odds are 0.35 and it is called weak; the odds of R2, R3 and R4 are lower, since a town no longer helps them; the counts
have a file.
