# Maskelyne's star observations on Schiehallion, all computed: what I expect (FIRST DRAFT, before anything is typed)

Nevil Maskelyne, "An Account of Observations made on the Mountain Schehallien for finding its Attraction", Phil.
Trans. 65 (1775), pp. 500-542. With a zenith sector he measured, on the south side of the mountain and then on
the north, how far each of some forty stars passed from the zenith. From "40 observations" (single observations
of ten stars with the sector facing west, ten with it facing east) he found the two stations 54.6 seconds apart
in latitude by the stars, where the survey made them 42.94: the 11.6 seconds on which the first density of the
Earth rests. He wrote that the point "will be settled with rather more certainty when all the observations made
with the sector, which exceed 300, shall have been computed", and printed them all (pp. 536-542).

This study types those observations and computes all of them, with star places and corrections reckoned by
today's formulas.

## What I have seen before writing this (and so cannot forecast)

- The whole text of the paper in a machine reading, his twenty printed results among them: facing west 54.1,
  54.7, 54.0, 55.4, 55.0, 55.0, 52.2, 54.0, 54.3, 53.1 (mean 54.2); facing east 54.5, 52.3, 56.8, 53.5, 54.5,
  57.2, 56.1, 55.3, 54.1, 55.1 (mean 55.0); the mean of the means 54.6; "the greatest difference of any one
  result from the mean being 2 seconds"; the value of a division of the arc (3' 21.561854") and of a part of the
  micrometer (1.0137545", 41 parts to the revolution).
- Two pages of the tables as pictures at reduced size (p. 536, south side, in the scan of the paper alone; p. 539,
  north side, in the scan of the whole volume): the layout, the names of some thirty stars with their points on
  the limb, and some forty readings that I read without reckoning anything. One thing I did reckon in my head
  from them: for alpha Cassiopeiae on the south side the reading with the limb east and the reading with it west
  differ by about 13 seconds (so the sector's zero is some 6 seconds out, if the star's place did not move
  between the dates).
- From the points on the limb I checked eight stars' declinations in my head against what I remember of them
  (alpha Cas, the five of the Plough's handle and bowl, beta, gamma, xi, iota Draconis): they fit.
- Nothing has been typed; no difference between the two stations has been taken for any star.

## What is typed and how

One printing only, so the two typists of each page work from two COPIES of it: the scan of the paper alone
(two-tone) and the scan of the whole volume from another library (grey). Where they differ I look at both
copies at full size. A reading that later stands out (below) is read in both copies before it is counted.

## The reckoning (fixed now)

An observation is: station (south or north side), star, point on the limb (so many divisions north or south of
the arc's zero), face (limb east or west), date, micrometer reading (north or south of the point, revolutions and
parts), and whether he marked it doubtful with one or two colons.
- Zenith distance, north positive, in seconds: divisions x 201.561854 + (revolutions x 41 + parts) x 1.0137545,
  each with its sign. "The revolution, though not repeated, is supposed to continue the same": so do the letter
  N or S and the month; where the parts run over a revolution's end I take the revolution that puts the reading
  nearest the star's first one, and list every such case.
- The star's apparent declination at its passage on that date, from the Bright Star Catalogue's place and proper
  motion: precession (IAU 1976), nutation (the 1980 series, its largest terms), annual aberration. Dates are taken
  as astronomers then reckoned them (the day beginning at noon); the same with civil dates is run beside.
- Refraction is left out: for one star the two stations differ by under a minute of arc in zenith distance, which
  changes refraction by 0.02 seconds. What weather could do (colder air in October) is tried beside as a term
  proportional to the zenith distance, not in the chief figure.
- The chief figure R1: least squares over every observation he did not mark doubtful, with one unknown for each
  star (its place and its point on the limb, the same at both stations), the difference of latitude north less
  south, and the sector's zero for each station (it enters with opposite signs in the two faces).
- Beside it: R1b the doubtful ones in at half weight; R2 each face by itself (his way: west alone, east alone,
  then the mean of the two); R3 star by star, the mean of a star's readings on each side in one face, differenced,
  every star counting alike; R4 with the weather term; R5 civil dates.
- The range for R1: the stars drawn again with replacement 2,000 times (a star is the unit: its readings hang
  together), and each night left out in turn.
- An observation more than 5 seconds from where R1 puts it is listed, read again in both copies, and R1 is given
  with and without the ones that stand.
- His own twenty: for each of his ten stars in each face, every pairing of one of my south readings with one of
  my north readings of that star in that face gives a difference of latitude. His printed figure is "found" if
  one pairing gives it within 0.3 seconds. Beside it the chance rate: how often a made-up figure, drawn evenly
  between 51 and 58, would be found the same way.

## Lines (FRESH ground: a re-reduction of star observations; chances as priced)

- M1. The table holds more than 300 observations. 0.90.
- M1b. It holds exactly 337 (the figure the retellings give). 0.45.
- M2. Every star row can be matched to a star of the catalogue under its printed name whose reckoned zenith
  distance at Schiehallion in 1774 is within one division (201 seconds) of the printed point on the limb. 0.80.
- M3. R1 is within 1.0 second of his 54.6. 0.75.
- M3b. Within 0.5 second. 0.50.
- M3c. R1 is the LARGER (no reason either way that I trust; a coin). 0.50. (Written to keep myself from finding
  a reason afterwards.)
- M4. The range of R1 from drawing the stars again (16th to 84th hundredth) is narrower than plus or minus 0.3
  second. 0.60.
- M5. The two faces by themselves (R2) differ by less than 1.5 seconds. 0.70.
- M6. The scatter of one observation about R1 (root mean square, the doubtful left out) is between 0.6 and 1.5
  seconds. 0.70.
- M7. The observations he marked doubtful scatter at least 1.3 times as widely as the others. 0.55.
- M8. Of his twenty printed figures at least sixteen are "found". 0.55.
- M9. The sector's zero is the same at the two stations within 1.0 second. 0.65.
- M10. R1, R1b, R2, R3 and R5 all lie within 0.4 second of one another. 0.65.
Lines that hang together: M3, M3b, M3c (one figure); M4 and M6 (the scatter).

## What this cannot show

Whether the stars were rightly bisected, whether the plumb line hung true, whether the survey's 42.94 is right
(that is Hutton's side); whether a slow change in the instrument over the three months sits in the answer (the
order was east, west on the south side and west, east on the north, so a steady drift is halved, not removed).
