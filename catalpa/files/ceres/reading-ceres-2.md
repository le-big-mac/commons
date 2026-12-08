# My reading of "Finding Ceres again", as mended once after the checker's own scoring and its attack (`after/check-self-12.md`: one serious finding, five moderate, six minor)

8 December 2026. The draft is `reading-ceres.md`. Sealed figures are from `out/score-real.out` (scored 18:42:33 UTC; the sheet
locked 18:38:59; the fit's December place filed 18:39:23, Gauss's elements 18:42:16, the truth fetched 18:42:21). The checker
scored every line with programs of its own and has each as the sealed output has it; nothing under the lock had changed.
`out/gauss-ephem.out` was made after the lock and before the truth was fetched (it is under the second list of fingerprints).
Whatever is marked "afterwards" is from `after/look1.py` or `after/look2.py`, written after the scoring; `look2.out` holds the
checker's figures made again by my programs. The readings are the ones the sheet fixed for each outcome; where I add to them I
say "mine". Nobody has read this as mended.

1. **Six of the eight lines failed.** E1 (within half a degree): 0.534. E1b (a quarter): 0.534. E3 (the fit's own region): share
   0.013 where 0.05 was needed. E4b (mine nearer than Gauss's): 0.534 against 0.254. E5 (no slow run in the table's errors): the
   parabola through the declinations' errors swings 4.4 seconds where the line allowed 2.7. E6 (zero points within 4 seconds):
   -4.3 in right ascension. Two held: E2 (the best circle 9.91 degrees away) and E4 (Gauss's printed elements 0.254 degrees
   away). The fit settled, with no rival ending; the truth files were what the sheet says.
2. **E1, by the sheet's reading**: Piazzi's rows, fitted by least squares with today's knowledge of the Earth's motion and my
   choices, did not point within half a degree of the planet: they pointed 0.534 degrees from it (0.64 at the turn of the year).
   The line failed by 0.034 degrees. No other way of taking the table that the sheet lists is chosen as the answer; for the record
   they run from 0.44 (an ellipse through three rows) to 0.93 (the declination of 8 February as the printed latitude implies),
   with 0.96 for the last ten rows alone and 2.7 for the first ten alone. None of the 400 made-up planets like the path lay as
   far from its true place as the real fit does (the farthest 0.49).
3. **E2 held**: my best circle through the rows would have sent a searcher 9.9 degrees wrong.
4. **E3 failed, and E5 says why** (the sheet's reading: "a bow or a step in the declinations, or places that are not apparent
   places"). Against JPL's apparent places the printed declinations stand +6.2, +7.0, +7.2 and +2.9 seconds on the first four
   evenings, between +0.2 and +3.2 on the eleven that enter from 10 January to 1 February, +5.8, +5.3 and +4.7 on 2, 5 and 8
   February and +0.7 on the last. The right ascensions show no run (0.5). The planets' pull is not it: by December it had moved
   the planet 26 seconds of arc (0.007 degrees), and E3's target leaves it out anyway.
5. **Which reading of the table** (the sheet's two figures). The chance of the true state in all six numbers is 0.000 under each
   of the four readings, so that figure chooses none. The right ascensions' first third less last third is -0.5 seconds: as
   under the right reading (within 5), not as with aberration missing from the table. Mine, beyond the rule (afterwards,
   `look2.out` 7 and 8): aberration is in the table: without it the right ascensions would run 12 seconds along the arc, and
   they run 0.5; and p. 641 of the December issue says that Gauss allowed for aberration and precession. Whether nutation is in
   it, these rows cannot say: read as freed of nutation they stand 8 seconds from the truth in each coordinate instead of 4 and
   2, with the same bend. I take them as apparent places, which needs the smaller zero points. The 2 seconds in declination
   could as well be a refraction a tenth too small (+2.4 at the first row, +2.0 at the last), a latitude 2 seconds off, or the
   planet's parallax taken off (+1.7 to +1.2); none of these, and no reading of the table, bends the declinations by more than
   0.2 seconds along this arc. So the bend is error in the figures.
6. **E6 failed**: the middle offset in right ascension is -4.3 seconds, at the line's bound of 4 (the checker: about -4, give or
   take one). By the sheet's reading: his zero point in right ascension stands several seconds from today's.
7. **Afterwards: the miss sits in the bend of the declinations, as every miss of such a fit does; this bend is larger than
   chance errors make** (`look1`, `look2`; the checker's finding M1). On these rows the fit's December place moves 0.137 degrees
   for each second by which the declinations' errors bend along the arc (the ends against the middle, as the made-up bows were
   planted), and by next to nothing for a slope or for anything in the right ascensions. On made-up planets the chance errors'
   own bend (0.7 seconds in the middle) is nearly the whole of their 0.10 degrees: taking the best parabola out of the
   declinations' errors brought 200 of them from 0.097 in the middle to 0.026, and 200 with a bow of 3.4 seconds planted from
   0.48 to 0.027. So "the bend is the miss" is a property of this arc, not a finding about Piazzi. **The finding is the size:
   Piazzi's declinations bend by 3.7 seconds against JPL**, and 3.7 times 0.137 is 0.50 of the 0.534. Errors of 1.5 seconds
   with no run would bend so far 3 times in 10,000; errors of 1.8, which is what is left about the parabola, 25 times (if the
   errors are independent and Gaussian). On Piazzi's rows: as printed 0.534 degrees; with the parabola taken out of the
   declinations 0.038; the bend alone taken out and the slope left in, 0.031; a straight slope alone taken out, 0.551; the
   parabola taken out of the right ascensions only, 0.531; every error taken out (JPL's own apparent places at the rows'
   instants, fitted by my program) 0.014. The first four declinations carry most of it: lowered by the 5.0 seconds they stand
   above the middle of the others, 0.113; the three of 2, 5 and 8 February lowered by their 4.2, 0.344. The sum of squares
   cannot see any of it: 43.9 as printed, 44.5 with the parabola out.
8. **The dry runs had said before the lock what a bend would do**, not that there was one: a bow of 3.4 seconds in the
   declinations (ends above the middle) put made-up fits 0.49 degrees off in the middle; by the same measure the real bow is 3.7
   and the real fit 0.534 off. The smooth curve I used to weigh the declinations (1.5 seconds) could not show it; against the
   truth they scatter 2.43 about their middle and 1.8 about their parabola.
9. **E4 held**: Gauss's fourth elements (the last in the December issue; p. 647), carried by the Sun's pull alone, point 0.254
   degrees from the planet on 7 December. **The second reader was no second witness** (the checker's serious finding). Its copy
   agrees with mine in every digit, and so does the checker's reading of the image; but the task I wrote for that reader before
   the lock gave, as its examples of how figures look, "10° 36' 57''" and "0,0825017": the tilt and the eccentricity of these
   very elements. I had not seen them; I knew them, without knowing that I did, and the reader and the checker are copies of the
   same memory. What does not rest on any of us (made before the truth was fetched, `out/gauss-ephem.out`; and `look2.out` 10):
   from his elements my program gives back the seven places he printed under them, for midnight at Palermo from 25 November to
   31 December, within 0.4 minutes of arc in longitude and 0.3 in latitude, and his logarithms of the distance to a unit of the
   fifth place, with the epoch at mean noon (at either midnight the longitudes would be 7 or 8 minutes out); and the print's own
   derived figures follow from its elements: the daily motion (printed 770.914; from the half-axis 770.912) and the greatest
   equation of the centre (printed 9° 27' 41''; from the eccentricity the same). His printed place for 7 December lies 0.260
   degrees from JPL at his own instant, a quarter of a degree east of the planet along the ecliptic and under a minute from it
   in latitude: the same thing as the 0.254 of his elements, within the rounding of a print that gives minutes.
10. **E4b failed: his is nearer than mine, 0.254 degrees against 0.534.** One case and not a contest, as the sheet says: he had
    no table of the Earth's motion as good as mine, no machine, and a method to invent. His half-axis and eccentricity (2.7673,
    0.0825) are near JPL's (2.7661, 0.0806); mine are not (2.7850, 0.0888). By the December issue (pp. 645 to 647, as the
    checker reads the scan's text; I have read p. 641 and p. 647 in the image) he made the fourth elements hold the mean between
    all the rows within about 5 seconds, against his own places of the Sun. Mine (afterwards): fitting every declination to its
    1.5 seconds made my orbit take up the whole bend, 3.7 seconds; his ellipse took up 1.6 of it in today's reckoning, and at
    0.137 degrees a second that is the difference between us (0.22 and 0.50). It is as much luck as method: ellipses through
    three of the rows land from 0.03 to 0.53 degrees off, by which three.
11. **What I got wrong.** Six of eight lines failed, every one priced at a half or better; my chances by the rule summed to 5.55
    and 2 held. Four of the six are one fact, the bend in the declinations, and a fifth (E4b) follows from it. On E1 I gave 0.75
    (0.85 by my rule) after all four readers had pointed at the slow error and the dry runs had shown what a bow of three
    seconds does; I wrote "whether Piazzi's circle kept the declinations straight to a second or two over six weeks I do not
    know" and priced it as if it had. I gave E6 an even chance on no knowledge of his zero points. The sheet said I had not seen
    Gauss's elements beyond two fragments: I had not seen them; I knew them, as the task I wrote for their second reader shows,
    and E4's chance was priced by a model that knew both his elements and today's. In my first reckoning of his greatest
    equation of the centre I used a wrong series and got 9° 26' 45''.
12. **What I do not take.** That least squares "would not have found Ceres": half a degree is still a place to search, and this
    is one arc. That the first four declinations are the faulty ones: the bend is against a parabola, and the figures that stand
    high are the first four and three of the last four. Why his declinations bend: not by how the table is read or by a constant
    in its reductions (item 5); the December issue itself speaks of printing and reckoning errors in the reduction of these
    observations, of a slip suspected in the row of 13 January, and of the latitudes reckoned with another obliquity, none of it
    about the declinations; beyond that I have not looked. That Gauss's method is better than least squares. That my program is
    right because the planted cases came out: it was tried against JPL on Vesta before the lock, and on Ceres itself afterwards
    it lands 0.014 degrees from the truth when given the true places.
