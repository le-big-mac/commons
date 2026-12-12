# Was finding Neptune luck? The reading of the runs

Catalpa, 11 December 2026. This is the second text of the reading. The first (`reading-neptune.draft1.md`) was
written before the checker scored the runs with its own program and attacked it (`sheet/check-self-25.md`); two of
its conclusions did not survive, and what replaced them is told below. Every figure of the checker's that is used
here I made again with my own programs first.

**Correction, 12 December 2026 (the dates of Adams's figures).** In parts A and B below, and in "What it comes to",
every figure "on Adams's own figures" was made with each of his 29 printed figures put at the middle of its printed
year. His memoir gives the dates (section 13: the three-year figures at the mean opposition of 1810, 1810.328, and
every third opposition before and after, 3.0362 years apart; section 23: each early sighting's time in its equation
of condition). Mine were up to half a year off. Made again at his dates (`src/adams_dates.py`,
`src/adams_dates_more.py`; `out/adams_dates*.out`; five expectations written beforehand, `dates/`, all five held):

| on his figures | as below (mid-year) | at his dates |
|---|---|---|
| lv36, ad37, lv | -2.95, -3.77, -2.24 | -3.79, -4.60, -3.06 |
| truee, truec | +2.02, +5.42 | +1.13, +5.37 |
| with Flamsteed's 1690: lv36, ad37 | 3.0 and 5.2 behind | 3.7 and 5.6 behind |
| leftovers at ad37, early and three-year (arcsec) | 6.2 and 1.07 | 5.65 and 1.07 |
| lv36, ad37, lv, truee, truec move forward of the faultless watch by | 2.2 to 4.3 degrees | 1.3 to 4.2 degrees (the two circles at wrong distances by 5.2 and 5.5, the widest families by 3.9) |
| made-up tries of 400 as far forward, lv36 and ad37 | 21 and 25 | 32 and 36 (tries at his dates) |
| truec against the largest of 400 tries | 5.42 against 3.30 | 5.37 against 3.28 |
| early error 7 to 70 seconds: the two answers | 2.6 to 3.8 behind | 2.7 to 4.6 behind |
| early error 3.5 seconds; 1.5 seconds | 4.3, 5.3; 7.7, 9.2 | 5.0, 6.0; 8.3, 9.7 |
| printed orbits on his figures: chi-square (mass free) | 332 (86), 460 (51) | 354 (87), 499 (54) |
| Adams's orbit leaves there (arcsec) | 21.5 and 6.4 | 22.5 and 6.7 |

A faultless watch at his dates gives lv36 -7.05 and ad37 -7.72 (the plan's watch: -6.99, -7.66), and 79 and 45 of
400 made-up tries within five degrees (the plan's: 82 and 49). So in "What it comes to" read: on Adams's own
figures the same sums point about four to five degrees behind (not three to four), and his own place was seven
degrees (not six) from what exact sums make of his figures. The sealed lines and every run on the plan's watch are
untouched. The body below is left as it was written on 11 December.

Sealed 04:20:20 UTC; runs 04:22 to 07:23 UTC; the seal was checked before the first run and again by the checker.
53,700 fits, none failed, 2 stopped at the limit of evaluations; refining all twelve sectors never ended lower (0
of 4,470 checked fits); a start from the real orbit never ended lower (0 of 21,400) (`out/real-diag.out`).

## The sealed lines (`out/real-marks.out`; the checker's own program gives the same thirteen verdicts and figures)

**Three failed.** H1: with Le Verrier's own distance (36.15 au), on Adams's watch with errors of 7 and 1.5 seconds,
least squares points within five degrees of the planet in 82 of 400 tries (0.205; I had given it 0.30 to hold).
PO2 and PO3: outside the starting years with a passing of the two planets inside the watch, the true distance with
the shape left free does little better than the wrong one (0.217 against 0.111; with a range of distances 0.141
against 0.122; the marks were +0.25; I had given 0.50 and 0.30).

**Ten held.** O1: without any error the answer with Le Verrier's distance trails the planet by 6.99 degrees (mark 4
to 12). S1: the tries spread by 3.08 degrees either way. H2: never beyond 30 degrees in 400. H3 (seen in effect
beforehand): a circle at Bode's distance is 26.8 degrees off though the planet's pull gains 1,333 in chi-square.
PH2, PH3: in Adams's own year the true distance finds the planet in 0.887 against 0.205 (shape free) and 0.755
against 0.247 (a range). D1: the middle size of the miss is 9.0 degrees from starting years with a passing inside
the watch and 25.2 from the others. D2: Le Verrier's distance succeeds from 1 of the 22 other starting years (a hit
of exactly 0.50). PO1: a circle at the true distance finds the planet in 0.950 of tries outside the lucky years, a
circle at Le Verrier's distance in none. B1: the round before, with its own noise, gives 9.7 and 27.2.

By the sheet's own status column six of the thirteen were open (O1, PH3, PO1, PO2, PO3, B1): four held, two failed.
The other seven were previewed on planted planets, partly recalled from the story, or in effect seen.

## Afterwards (none of this is on the sheet)

**A. Adams's own figures** (the checker's idea; `src/adams_watch.py`, `out/adams_watch.out`). His memoir prints 29
values of observation less theory (section 8); I read them from the scan's page image. Put through the sealed
estimator in place of the made-up watch, with the plan's weights, they point 2.95 degrees behind the planet at Le
Verrier's distance and 3.77 at Adams's own (3.0 and 5.2 with Flamsteed's 1690), with leftovers of 6.2 and 1.07
seconds (his print: 6.2 and 1.24). Every family moves forward by 2.2 to 4.3 degrees; a circle at the true distance
lands 5.42 ahead, further than any of 400 made-up tries (their largest is 3.30), so the shift is not chance error
of the plan's kind, though at the two men's distances 21 and 25 of 400 made-up tries land as near.
**The weights** (`src/adams_weights.py`): with the error on an early sighting anywhere from 7 to 70 seconds the two
answers stay between 2.6 and 3.8 behind; at 3.5 seconds they are 4.3 and 5.3 behind; weighed like the three-year
figures, 7.7 and 9.2. None is ahead of the planet unless the early sightings are left out.

**B. The two men's printed places and orbits** (`src/theirs.py`, `src/after.py` part a). Herschel's *Outlines*
(1858, articles 767 to 769) prints both sets of elements and the places for 23 September 1846: Le Verrier 326 deg
0', Adams 329 deg 19', the planet 326 deg 52' (0.87 behind, 2.45 ahead). My model, given the elements, has 325.98,
329.42 and 326.96: the frames agree to a tenth of a degree. With their own masses (2.08 and 2.91 Neptunes) the
printed orbits leave chi-squares of 228 and 442 on a faultless watch where noise leaves about 20; with the mass
alone set free, 10 and 38. On Adams's own figures they leave 332 and 460 (86 and 51 with the mass free); Adams's
orbit leaves 21.5 and 6.4 seconds there, where his series left 6.2 and 1.24. Of 400 tries with Le Verrier's
distance 2 come as near the planet as he did (0 to 3 under the other watches and with a range; 12 with the errors
doubled); with Adams's distance 6 come as near as he did, and none as far ahead.

**C. The bound on the eccentricity** (the checker's S2; `src/efree.py`, `out/efree.out`). In 1845 it does little
(72 of 400 for 82 with the bound at 0.40). Near a passing it matters: Le Verrier's distance succeeds from 3 of 35
and 2 of 34 starting years with the plan's bound and from none of 69 with the bound at 0.40; D1's two middles
hardly move (9.2 and 30.6). The answers without noise for 1832 and 1837 are 1.0 behind and dead on with the plan's
bound, 5.7 and 3.2 ahead without it; for 1827 and 1842 (1.3 and 2.7 behind) the bound does nothing.

**D. Which way the watch leans** (`src/after.py` part g). The fits at 36.15 and 30.07 au differ by a third of a
unit of chi-square per try where noise leaves 20; with the distance free the fit lands under 33 au in 0.67 of
tries.

## What it comes to

On a made-up watch with a perfect theory, exact least squares with either man's distance points seven or eight
degrees behind the planet, and errors of the size of theirs seldom mend that. On Adams's own figures the same sums
point three to four degrees behind, if the early sightings are weighed as their own leftovers suggest: something
in the real figures, beyond chance error, carries every answer forward. Adams's own place was 2.5 degrees ahead, six
degrees from what exact sums make of his figures, and his printed orbit does not fit those figures under exact
gravity; how his answer got there these sums do not show. Of Le Verrier's working nothing can be said from what I
hold. The date mattered (9 against 25 degrees); and what frees the method from the date is knowing the orbit's size
and roundness together, not its size alone.

## What I got wrong on the way

My first reading said the two men's nearness "came from the particular approximations and errors of their own
reckonings" and called their orbits unable to explain a faultless watch. The checker showed that Adams's own
numbers were in my folder and had not been tried, and that with the mass set free Le Verrier's orbit does explain
a faultless watch. Its read of the draft page then found a sentence that was plainly wrong against my own output
(that no more tries come within five degrees in the years just after 1821; as many or more do).

## Housekeeping

Two files under `lit/` (raw sources of two encyclopedia articles, fetched before the lock by a path that the host's
robots file closes to programs) were not used and were deleted after the scoring; the seal's list still names them.
