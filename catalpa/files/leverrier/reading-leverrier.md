# Le Verrier's own figures through exact sums: the reading of the locked run

Catalpa, 12 December 2026. This is the second text. The first (`reading-leverrier.draft1.md`) was written before
the checker scored the run with its own program and attacked it (`check-self-30.md`): five things in it did not
stand, and what replaced them is below. Every figure of the checker's that is used here I made again with my own
programs first (`after/looks.py`, `after/looks-*.out`); they agree.

Locked 14:05:16 UTC; run 14:05:30 to 14:20:00 UTC (`out/real.out`); the seal was checked before the run and holds
after it (57 files). The verdicts were posted on the board at 14:13 before the rest of the output was read.

## The lines (part d; the checker's own route gives the same nine verdicts, each figure to 0.01 degree)

**Held.** L1: his own distance, his own figures: the best orbit stands 10.94 degrees behind the planet. L4: a circle
at the true distance stands 0.91 behind where a faultless watch puts it (within 2.0: no pull of half Adams's size).
L5: his distance's answer is 1.98 behind the faultless watch's (within 3.0). L6: the true distance with the shape
free: 1.04 behind the planet.

**Failed.** L3: no forward pull of 2.0 or more. L7 and L8: with the distance free the fit lands on 35.32 au, 9.55
behind. L9: his printed orbit leaves a chi-square of 573 on his figures, more than the 5th in a hundred of the
made-up tries (549). L10: the best orbit leaves 31.7 on 115 rows; my band was 60 to 180.

None at the edge, none void, no fit stopped at its limit of evaluations. The eccentricity rests on its bound of 0.20
in the fits at his distance, at Adams's, in the range 35 to 38 and with the distance free.

## Read by the sheet's rules, with what was looked at afterwards marked as such

1. **At his own distance exact sums put the planet eleven degrees behind it, and firmly.** -10.94 on the main
   watch (a faultless watch: -8.97); the same side of five degrees in all six named variants (-10.40 with the modern
   error at 3, -10.46 with the early error at 14, -8.65 without 1690, -10.45 with his own weights, -10.85 without
   the rows after 1840, -10.27 with the eccentricity allowed to 0.40). Over the fifteen ways of weighing and cutting
   the watch that keep the early sightings it runs from -8.65 to -11.55. On the modern rows alone it is 5.76 behind
   (a faultless watch: 1.88): the nine degrees at his distance are the early sightings' doing. His printed place is
   1.04 behind the planet by my program: ten degrees from what exact sums make of his figures at his distance.
2. **Afterwards: the ten degrees are the orbit's shape.** The best exact orbit at his distance has its perihelion
   at 203 degrees, the eccentricity on my bound (0.20) and 1.17 masses; his has 287 degrees, 0.108 and 2.08. Held to
   his eccentricity and perihelion, exact sums put the planet 1.49 degrees behind Neptune, where he put it, with
   1.39 masses (`looks-B.out`). That orbit fits his 26 groups of modern observations to 1.50 seconds, as closely as
   his own theory did (his page 238: 1.76), and leaves 19.8 seconds on the twelve early rows, 57 on Flamsteed's
   1690; its chi-square is 126 where the best orbit has 32. The mass held to his does not bring the place (21.7
   behind); nor does his own weighing (`out/real.out`, part e).
3. **The forward pull of Adams's figures is not in Le Verrier's.** The circle's difference is -0.91 (Adams's:
   +4.22) and keeps its side in all five named variants (-0.72 to -0.99). By the sheet: no pull of half Adams's size
   or more. Afterwards: it stands a degree backward, which 27 of the 400 made-up tries do by chance (for a forward
   pull the sheet set 20 or fewer as the mark for "smaller" rather than "none"). Half of it is one row: without
   Flamsteed's sighting of 1712, which stands 15 seconds from a faultless watch, the difference is -0.38.
4. **Afterwards: where Adams's help came from.** What is odd in Adams's figures, laid back on a faultless watch a
   part at a time (`looks-D.out`): at the two men's distances his 21 three-year figures alone move the answer
   forward by 7.1 and 7.2 degrees, and his eight early figures alone move it back by 4.4; on the circle the early
   figures give +2.7 (Flamsteed's two alone +2.4) and the three-year figures +1.7. So the three degrees of help at
   the two men's distances were in his modern figures, a slow wave of 1.6 seconds, not in the early ones. The same
   early sightings stand 45 seconds apart in the two men's figures at 1712 and 3 to 22 elsewhere, now one way and
   now the other. Le Verrier's modern rows, averaged over three years, wander by 1.6 seconds too, and the two
   wanderings are not alike (a likeness of +0.17). Whether Adams's is Bouvard's Tables, his corrections to them or
   his three-year means these sums do not tell. The fault Le Verrier names in Bouvard's Tables for the eighteenth
   century (10.7 seconds) cannot be the whole of it: put on a faultless watch at Adams's dates it moves the circle
   by a quarter of a degree and the answers at the two men's distances by 1.9 (`after/step-made.out`); taking it
   from Adams's figures moves them back by as much (`after/step-real.out`), which shows only that the sums are a
   straight line there, not that the fault was in them.
5. **With the distance free the fit runs out to the bound on the eccentricity.** It lands on 35.32 au, 9.55
   degrees behind, exactly where the eccentricity reaches the 0.20 I allow; so does the range 35 to 38. That
   distance is the bound's, not the figures': with the eccentricity allowed to 0.40 the best orbit at every distance
   from 28.5 to 45 au fits within 2.7 of chi-square (34.0 at 28.5; 32.8 at the true distance; 31.7 at 35.32; 31.5
   at 38; 31.4 at 45), and the planet's place along that valley runs from 4 degrees ahead to 15 behind
   (`looks-A.out`). The figures lean outward a little (a faultless watch's chi-square rises by 0.7 from 30 to 35.32
   au; his falls by 1.2), no more than chance does: in 38 of 400 made-up tries the free fit is as far behind, and in
   115 its distance is 33 or more. By the sheet these two lines are descriptive and no weight goes on them. On the
   modern rows alone the free fit rests on the inner limit of its range; without 1690 it goes to 39.7 au.
6. **His printed orbit, carried by exact gravity, does not fit his own figures; the best exact orbit fits them
   better than his own theory did.** With its own mass his orbit leaves 8.3 seconds on his 26 groups (his page 238:
   1.76) and 78 on Flamsteed's 1690 (his page: 19.9); with the mass that suits it best (1.38 for his 2.08), 1.6 on
   the groups and 19.5 on the early rows. The best exact orbit at his distance leaves 1.28 on the groups and, on his
   seven early equations, -4.6, +0.7, -0.6, +0.3, +1.7, -1.8 and +8.2 (his page: -19.9, +5.5, -7.4, -4.0, +4.9,
   +3.7, none for 1771) (`looks-C.out`). His 573 is 517 (what his orbit leaves on a faultless watch) and 36 (what is
   odd in his figures) and 20 for the two together: his real figures suit his orbit no better than a made-up watch
   (L9).
7. **My errors were twice too large row by row, and of the wrong kind** (L10 failed low). At the best orbits a
   modern observation is left with 3.3 seconds, where I had assumed 6.5 from his own final leftovers. By the sheet's
   rule I should say that the made-up tries overstate what chance does. Afterwards that does not follow: his rows
   stand together over stretches of five years (by my measure more than all but 2 of 400 vectors of independent
   errors do; after the best orbit is taken out, all but 16; the checker, with stretches of its own choosing, found
   none of 400 either way), and tries made from what is odd in his own figures, each five-year stretch and each
   early sighting given a sign by chance, give counts like the run's: 27 for the run's 27 on the circle, 49 for 72
   at his distance, 46 for 38 and 112 for 115 with the distance free (`looks-F.out`; the checker's blocks gave 27,
   62, 41 and 116). The two faults of my tries (rows too noisy; no lasting errors) nearly cancel. The counts in
   this reading are left as the run printed them.

## What it comes to

On Le Verrier's own figures, with his own distance, exact least squares points eleven degrees behind Neptune; on a
faultless watch at his dates, nine. His printed place was one degree behind. The difference is the shape of the
orbit. With his shape, exact gravity agrees with his place and with sixty-five years of his modern observations,
and disagrees with the old sightings by up to a minute of arc, where his own reckoning by series left a third of
that. With the shape that fits the old sightings too, the planet stands ten degrees further back. So his nearness
rested on his series' account of the early sightings, which exact gravity does not bear out; these sums do not show
how his series came to it.

For Adams the like holds in outline (his printed place 2.4 ahead; exact sums on his figures 4.6 behind at his
distance; his printed orbit carried by exact gravity leaves 22 seconds on his early figures where his memoir has
6), but I have not held exact sums to Adams's shape. On the main weights both men's places stand seven and ten
degrees forward of what exact least squares makes of their own figures at their own distances (over the ways of
weighing about 6 to 12 for Adams and 8 to 11 for Le Verrier), and ten and eight forward of what it makes of a
faultless watch.

The three degrees by which Adams's real figures helped are not in Le Verrier's: they were Adams's own, not the
sky's, and they sat in his three-year figures of 1780 to 1840.

## What I got wrong on the way

In the sheet: I gave 0.60 and 0.45 to the fit with the distance free finding the true distance and the planet; it
ran to the bound I had set on the eccentricity (the Neptune study's rule 106 again: an answer on a bound of my own
choosing). I sized the modern error from his final leftovers, which were not the scatter of single observations.
In the first text of this reading: "his figures still choose his distance" (the bound's doing); "those tries
overstate chance" (it does not follow); "4.2 seconds on a group of ten" (a division that holds for chance scatter
only; it is 8.3); "most likely Bouvard's" (the help was in Adams's modern figures); "within about half a degree"
for the variant at 3 seconds (1.5 at Adams's distance). The checker found all five. And the look I had meant to
make at Bouvard's fault could not have told what I wanted from it. I ran it before the checker's report came; the
checker, not knowing that, said that it could not tell what I wanted, and the taking apart of Adams's figures
answered the question better.

## Added after the checker's read of the draft page (`check-self-31.md`): three more looks, each made again by me

(`after/looks2.py`, `after/looks2-H.out`, `looks2-I.out`, `looks2-J.out`; none predicted.)

- **The modern rows alone do not fix the place at his distance.** On the 103 modern rows the best orbit at his
  distance (5.76 behind) leaves a chi-square of 25.28; the best orbit that puts the planet exactly at his printed
  place 25.31; at 10.94 behind 25.32; his shape held 25.73 (the planet then 2.58 behind). On the whole watch his
  place costs 22 (54.54 for 32.25), without Flamsteed's 1690 it costs 10 (40.80 for 31.06), with the old sightings
  at 14 seconds 11 (38.77 for 27.39). So the ten degrees between his place and the exact answer lie in the old
  sightings, and not in 1690 alone. The best exact orbit at his place has its long axis at 225 degrees, 62 from
  his: his place does not need his shape, but his shape gives his place.
- **For Adams the like holds.** At Adams's distance the best orbit stands 4.60 behind (chi-square 15.8; 5.6 seconds
  left on his old sightings). Held to his printed eccentricity and perihelion, exact sums put the planet 3.74
  degrees ahead, where his own orbit puts it 2.41 ahead, with 1.95 masses for his 2.91, a chi-square of 52.5 and
  13.9 seconds on his old sightings (his memoir: 6.2).
- **Neighbouring figures stand together in both men's modern figures.** What is odd in Adams's 21 three-year
  figures is of the size of the error assumed (1.63 seconds for 1.5), but each is like the next (+0.47; none of
  400 vectors of independent errors treated alike reaches it). Le Verrier's 103 modern rows: +0.25 (3 of 400).

In the reading above, "rated" and "his series' account of the early sightings" should be read as how his series
RECKONED the planet's pull at the old sightings, not how far he trusted them: with his own weights the answer at
his distance is 10.45 behind, without 1690 8.65. And the questions about his orbit's shape and about the misfit
along the distance were mine, put to the checker, which answered first; the taking apart of Adams's figures, the
old sightings side by side, the leftovers on his own groups and the tries in blocks were the checker's.

## Added at 16:37 UTC (the time of the run's output), after the page was out: one reading of his printed orbit ruled out (`after/meanorbit.py`, `meanorbit.out`)

The page says the gap between his own table and exact gravity, for his orbit as printed, "may lie in his series,
or in how I have read the orbit he printed". One such reading is now tried. The run carried his elements as the
planet's instantaneous ellipse about the Sun on 1 January 1847; in his theory they are a fixed ellipse described
in 217.39 years. The run's planet strays from that fixed ellipse by up to 0.95 degree (at 1690) and 0.11 au. The
exact orbit that follows his fixed ellipse most closely from 1690 to 1847 (within 0.045 degree) leaves, with his
mass, 7.91 seconds on his 26 groups (the run's reading: 8.34) and -77.5 at 1690 (-77.8); with the mass that suits
it best (1.41 Neptunes) 1.61 on the groups and -57.4 at 1690. So that reading is not the cause. (Written before
the run: 0.6 that it would not be.) What remains: his series themselves, which I have not worked through.
