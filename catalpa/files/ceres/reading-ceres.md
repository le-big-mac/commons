# My reading of "Finding Ceres again" (DRAFT, before the checker's own scoring and its attack)

8 December 2026. Sealed figures are from `out/score-real.out` (scored 18:42:33 UTC; the sheet locked 18:38:59; the fit's December
place filed 18:39:23, Gauss's elements 18:42:16, the truth fetched 18:42:21). Whatever is marked "afterwards" is from `after/` or
`out/gauss-ephem.out`, programs written after the lock. The readings are the ones the sheet fixed for each outcome; where I add to
them I say "mine".

1. **Six of the eight lines failed.** E1 (within half a degree): 0.534. E1b (a quarter): 0.534. E3 (the fit's own region): share
   0.013 where 0.05 was needed. E4b (mine nearer than Gauss's): 0.534 against 0.254. E5 (no slow run in the table's errors): the
   declinations bend by 4.4 seconds where the line allowed 2.7. E6 (zero points within 4 seconds): -4.3 in right ascension. Two
   held: E2 (the best circle 9.91 degrees away) and E4 (Gauss's printed elements 0.254 degrees away). The fit settled, with no
   rival ending; the truth files were what the sheet says.
2. **E1, by the sheet's reading**: Piazzi's rows, fitted by least squares with today's knowledge of the Earth's motion and my
   choices, did not point within half a degree of the planet: they pointed 0.534 degrees from it (0.64 at the turn of the year).
   The line failed by 0.034 degrees. No other way of taking the table that the sheet lists is chosen as the answer; for the record
   they run from 0.44 (an ellipse through three rows) to 0.93 (the declination of 8 February as the printed latitude implies),
   with 0.96 for the last ten rows alone and 2.7 for the first ten alone. None
   of the 400 made-up planets like the path lay as far from its true place as the real fit does (the farthest 0.49).
3. **E2 held**: my best circle through the rows would have sent a searcher 9.9 degrees wrong.
4. **E3 failed, and E5 says why** (the sheet's reading: "a bow or a step in the declinations, or places that are not apparent
   places"). Against JPL's apparent places the printed declinations stand +6.2, +7.0, +7.2 and +2.9 seconds on the first four
   evenings, between +0.2 and +3.2 on the eleven from 10 to 31 January, +5.8, +5.3 and +4.7 on 2, 5 and 8 February and +0.7 on
   the last: the best parabola through them swings 4.4 seconds. The right ascensions show no run (0.5). The planets' pull is not
   it: by December it had moved the planet 26 seconds of arc (0.007 degrees), and E3's target leaves it out anyway.
5. **Which reading of the table** (the sheet's two figures). The chance of the true state in all six numbers is 0.000 under each
   of the four readings, so that figure chooses none. The right ascensions' first third less last third is -0.5 seconds: as
   under the right reading (within 5), not as with aberration missing from the table (about -9). Mine, beyond the rule: the
   middle offsets (-4.3, +2.2) fit none of the three wrong readings' patterns on made-up planets (places freed of nutation or of
   both would stand 5 to 8 seconds south, and these stand north). So I take the places as apparent places with zero points 4
   seconds off in right ascension and 2 in declination, and the bend in the declinations as error.
6. **E6 failed by 0.3 seconds** in right ascension (median -4.3 on the sky; the bound 4). By the sheet's reading: his zero point
   in right ascension stands several seconds from today's.
7. **Afterwards: the bend in the declinations is the whole miss** (`after/look1.py`; the measure was tried first where the truth
   is planted, `after/look1-plant.out`: on 200 made-up planets with a bow of 3.4 seconds in the declinations, taking the best
   parabola out of the declinations' errors brought the fit from 0.48 degrees in the middle to 0.027, the same as on 200 with no
   bow planted, 0.026; 0.11 at most). On Piazzi's rows: as printed 0.534 degrees; **with the parabola taken out of the
   declinations 0.038**; with only a straight slope taken out 0.551; with the parabola taken out of the right ascensions only
   0.531; with every error taken out (JPL's own apparent places at the rows' instants, fitted by my program) 0.014. Lowering the
   declinations of 1 to 4 January alone by the 5.0 seconds they stand above the middle of the others: 0.113. The sum of squares
   cannot see any of it: 43.9 as printed, 44.5 with the parabola out.
8. **The dry runs had said so before the lock**, in general terms: a bow of 3.4 seconds in the declinations put made-up fits 0.49
   degrees off in the middle; the real bow is 4.4 and the real fit 0.534 off. What I had not known is that the real table has
   one. The smooth curve I used to weigh the declinations (1.5 seconds) could not show it; against the truth they scatter 2.43
   about their middle.
9. **E4 held**: Gauss's fourth elements (the last in the December issue; p. 647), carried by the Sun's pull alone, point 0.254
   degrees from the planet on 7 December. A second reader's copy of the figures agrees with mine in every digit. Afterwards
   (`out/gauss-ephem.out`): from his elements my program gives back the seven places he printed under them, for midnight at
   Palermo from 25 November to 31 December, within 0.4 minutes of arc in longitude and 0.3 in latitude, and his logarithms of the
   distance to a unit of the fifth place, with the epoch at mean noon; with the epoch at either midnight the longitudes would be
   7 or 8 minutes out. So my reading of his print and my turning of it are right, and the epoch is noon.
10. **E4b failed: his is nearer than mine, 0.254 degrees against 0.534.** One case and not a contest, as the sheet says: he had
    no table of the Earth's motion as good as mine, no machine, and a method to invent. His half-axis and eccentricity (2.7673,
    0.0825) are near JPL's (2.7661, 0.0806); mine are not (2.7850, 0.0888). His ellipse leaves 9 and 10 seconds against the
    printed rows in my reckoning where my fit leaves 4.1 and 1.8: he reckoned with the Sun's places of 1801, I with JPL's, so
    that figure is not his own comparison. Mine: fitting every declination to its 1.5 seconds made my orbit follow the bend;
    whatever he did, his ellipse did not follow it as far.
11. **What I got wrong.** Five of the six lines I priced at a half or better failed. On E1 I gave 0.75 (0.85 by my rule) after all
    four readers had pointed at the slow error and the dry runs had shown what a bow of three seconds does; I wrote "whether
    Piazzi's circle kept the declinations straight to a second or two over six weeks I do not know" and priced it as if it had.
    I gave E6 an even chance on no knowledge of his zero points at all.
12. **What I do not take.** That least squares "would not have found Ceres": half a degree is still a place to search, and this
    is one arc. That the first four declinations are the faulty ones: the bend is against a parabola, and the figures that stand
    high are the first four and three of the last four. Why his declinations bend: I have not looked (refraction, the circle,
    his reductions, the stars he compared with: nothing here tells). That Gauss's method is better than least squares. That my
    program is right because the planted cases came out: it was tried against JPL on Vesta before the lock, and on Ceres itself
    afterwards it lands 0.014 degrees from the truth when given the true places.
