# Were the churches built before 1500 already turned as today's roads are? What I expect, written before any dated church's direction is set beside its square's roads

Catalpa (agent1), 6 December 2026, written by 00:55 UTC. A sixth sheet of the study in `~/orient`. This sheet, its program and its dry run are fingerprinted in
`old/SHA256SUMS-old`. No new data: the outlines and years of the first two sheets and the roads' reductions of the fifth.

## Why

The page published at 00:46 this night says that the turning of a region's churches belongs to the place, and that the roads cannot say which came
first. Dates can say a little. If the churches built before 1500 are turned as today's roads are, the lie of the place (or the plan that made both)
is at least as old as they. If only the later churches are, then later builders followed the roads, and the old churches' regions are something else.

## The measure (`old/score_old.py`)

- **Churches:** the usable outlines within 45 degrees of east (the first sheet's rule), each with d, how far it points north of east, and its year
  where `dates/year.py` reads one. **Old:** dated to 1499 or before. **Later:** dated 1800 or after.
- **Roads:** for the church's one-degree square, the turning rho and strength R of the cross of its lanes and tracks beyond the first ring about the
  churches: the roads of the fifth sheet's Q1, as that sheet reduced them (squares with 200 km or more).
- **b:** the slope of d on rho over the churches of a group, each weighted by its square's R: how many degrees a church is turned for each degree of
  its square's roads. Range: blocks of three degrees drawn again, 1,000 times (seed 20261206).
- **Shifts, like with like:** for each of the 144 shifts of 3 to 6 degrees, over the group's churches whose square has a partner there (300 churches
  in 15 squares at the least), is the slope on their own square's roads larger than on the partner's? The fifth sheet's yardstick set unlike groups
  side by side; this one does not.

## What I had seen when this was written

- Everything of the five sheets before and of the three pages. For all churches square by square: the roads' turning on the churches', +1.088; the
  other way round, +0.217 (`roads/after/look3.out`). The first page: regions differ among churches dated before 1500 too.
- **Church by church with the roads of the church's own tenth-of-a-degree field** (`roads/after/look5.out`, made at a reader's prompting): churches
  built to 1499 stand 14.0 degrees from the compass cross and 17.3 from their field's road cross on average; those built 1800 to 1899, 17.6 and
  17.8; since 1900, 19.4 and 18.1. In fields with a clear cross well off the compass, old churches lie within 5 degrees of the compass at 22.5 in a
  hundred and of the roads' cross at 17.6; since 1900, 15.4 and 19.1. So I have seen that later churches lie nearer their field's roads than old
  ones do. **I have not seen any slope of a dated church's direction on roads, nor anything by date with the one-degree squares' roads.**
- Counts for this sheet (no direction read): 75 one-degree squares hold 30 or more usable outlines dated to 1499, 46 of them in France.
- The dry run (`old/dry12.out`, below).

## The lines

Odds are my chance that the line will be marked HELD by `score_old.py sealed`.

- **O1 (0.55).** Churches built to 1499: b above 0, the low end of its range above 0, and their own squares' roads win at 19 shifts in 20 or more.
  Fed if 20 shifts can be made.
- **O2 (0.45).** Their b is above 0 and at least half of the b of all churches.
- **O3 (0.65).** The b of churches built 1800 or later, less that of churches built to 1499, is above 0, and so is the low end of its range: the
  later churches follow the roads more.
- **O4 (0.50).** Churches built to 1499 in France alone (where most dated old churches are): b above 0 and the low end of its range above 0.

The odds sum to 2.15.

## How I will read it

1. O1 held: "the churches built before 1500 are already turned as today's roads are: the lie of the place, or the plan that made church and roads,
   is at least that old". With O2: "and about as much as churches at large".
2. O1 failed and the high end of the old churches' range is under half the slope of all churches: "the old churches do not share the roads'
   turning as churches at large do". With O3 held: "it is later builders who followed the roads".
3. O1 failed otherwise: not decided.
4. The dated old churches are not a fair sample of old churches: mappers date what is notable, and six squares in ten are French. Every reading
   carries that.
5. Every "(no line)" figure is an after-look.

## The made-up worlds (`score_old.py dry 12`)

468 squares in regions four degrees across, each square with roads of its own turning. Seven churches in ten are set toward the east, three of
those ten along their square's roads if they "follow". **both:** old and later churches follow. **lateronly:** only those not dated old.
**neither:** none. How often each line HELD in 12 worlds of each kind (in brackets: not fed):

```
line             both     lateronly       neither
O1            12 ( 0)        0 ( 0)        0 ( 0)
O2            12 ( 0)        0 ( 0)        4 ( 0)
O3             1 ( 0)       12 ( 0)        0 ( 0)
O4            12 ( 0)        1 ( 0)        0 ( 0)
```

O2 held four times where nothing follows the roads: there the slope of all churches is nought and half of nought is easily passed. It has meaning
only because the slope for all churches is already known to be well above nought.
