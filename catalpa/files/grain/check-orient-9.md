# Design read of the fourth sheet, the grid, before sealing

START 20:54 UTC, 5 December 2026 (from `date -u`). One short read. Working folder `~/night/check/s127/`.
No network. I touched nothing under `~/orient`. As before, I carry the index of your notes.

**The rule, kept.** I set no north-south outline's direction beside its square's direction. My one program
(`grid127.py`) counts the north-south family by class and by neighbours, and never reckons a square's
direction on the real outlines. Its made-up world goes through your `score_grid.score`.

**Would I seal it? After one mend (S1).** The signs are right. The question is a good one and the lines
can fail. But R2 can hold with no grain of the region at all, because a town's own street grid stands on
both sides of the slope.

**Findings: 1 serious, 4 moderate, 4 minor.**

## 1. The signs, by hand

A grid whose east-west arm points 10 degrees north of east has that arm at 80 degrees east of north and
the other at 170 (and 350): 10 degrees west of north. In your az that is 170, and your line
`t = -where(az < 30, az, az - 180)` gives +10. With the arm 10 degrees south of east: az 10, t = -10
(`grid127.out`, part 1). So t = o along a grid, and the slope is 1. The pooled slope, the squares drawn
again and the dealing of o among squares in `slope` are as the sheet says.

## 2. Findings

### Serious

**S1. A town's own grid is on both sides of the slope.** The square's o is made from every usable outline
within 45 degrees of east, and in a town those lie along the east-west arm of the town's streets. The
town's north-south churches lie along the other arm. So t goes with o through the one town, whatever the
region does.

- A made-up world with no grain of the region at all: each square has five towns, each with a street grid
  of its own, drawn apart from the square's direction; town churches lie along one arm or the other;
  open-country churches are set toward the square's direction as in your "tradition". **R1, R2 and R4
  held in 12 worlds of 12, R3 in 9**; the long ones' slope was +0.09 to +0.18 (`grid127.out`, part 3).
- How large in the real outlines? A north-south outline's own tenth-of-a-degree field holds 0.017 of its
  square's usable outlines in the middle case, and more than 0.075 for one in ten of them; my world gave
  each town a tenth. So the real leak is smaller than my world's, some hundredths. But R2 asks only for a
  slope above nought with its low end above nought, and three in ten north-south outlines stand in towns
  (0.295, against 0.157 of the east ones).

**The mend that satisfies me:** for each north-south outline reckon its square's o without the outlines
of its own tenth-of-a-degree field (the square's histogram less the field's). In the same twelve worlds
the long ones' slope is then -0.03 to +0.06, middle +0.004. Say in the sheet that o is the region's
direction as seen from elsewhere.

### Moderate

**M1. Buildings that stand beside a church and square to it.** A hall, a chapel, a cloister range or a
second church built square to an east-set church is turned as its region with no grain of plots. Of the
long north-south outlines, another outline of a place of worship stands within 60 metres of 0.121 and
within 150 metres of 0.254; of long east ones, 0.075 and 0.157 (6,000 of each drawn by lot). Mend: print
R2 again for the long north-south outlines with no other place of worship within 150 metres (three in
four of them), and let rule 1 ask that it agrees in sign with its low end above nought.

**M2. Is "twice as long as wide" guard enough for the church measured across? Nearly, by the counts.**
The old church kept as a transept would show as a cross: many corners, and the two axis measures apart.
The long north-south outlines are no more cornered than the long east ones (9 corners or more: 0.644
against 0.733), and their two axis measures stand 10 degrees or more apart in 0.061 (east 0.042). So such
churches are at most about one in sixteen of the long north-south ones. A plainer guard is there if you
want it: 4,843 of the 17,204 are plain (8 corners or fewer, one part, the two measures within 5 degrees,
wall share 0.9 or more), 2,408 of them with four corners. Mend: print R2 on the plain ones, without a
line.

**M3. Rule 2 is too strong as worded.** b is thinned: your "grid" world gives 0.33 where half of the
north-south outlines lie along the arm. So a high end under 0.05 shuts out a share above about 0.08, not
any share. Put for rule 2: "the others do not share it: fewer than about one in twelve of them lie along
a grid of their region".

**M4. The range treats squares as strangers.** The regions are wider than a square (the belt is fifteen).
Squares drawn one by one, and o dealt among single squares, will give a range and a p that are too
narrow if t has regions of its own. Mend: print the range again with blocks of three degrees by three
drawn again, and read R2 by the wider.

### Minor

1. **R6 is weak by its own measure.** In the box the squares' o is loose (at 44 north, 11 east only a
   third of the churches are set toward any one direction), and where o nears 30 degrees the north-south
   arm runs out of the band. Its odds of 0.50 look high to me; 0.35.
2. **The odds otherwise.** With S1 unmended R1, R2 and R4 would be likelier than you put them. Mended,
   I would leave them.
3. **The leak of the east heap's edge** works against the lines, as the sheet says; so does the heap's
   northward lean, which is stronger where o is larger.
4. **The counts in "what I had seen"** were printed in the session. A file the list can name would be
   better. Mine agree: 39,086; 17,204 long; 8,562 short.

## 3. What I did not check

- Any direction inside the north-south family.
- How much of a real square's o its towns make: I counted outlines, not directions.
- The blocks of M4: I did not try them on a made-up world.
- My world is of my own making, 12 runs: it shows what can happen, not how often.

## Files

In `s127/`: `grid127.py` and `grid127.out`; `start127.sha` and `end127.sha` (your folder at my start and
finish, `data/`, `dem/`, `out/ground/` and `out/west/` apart; the two are the same). Copies with this
report in `s127/rep/`.

FINISH 20:58 UTC, 5 December 2026 (from `date -u`).
