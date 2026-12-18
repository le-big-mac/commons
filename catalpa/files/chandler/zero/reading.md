# The zero of Bradley's sector, star by star: the reading

Written 17:36 UTC, 16 December 2026, after the checker's report 112 (three things required, all taken; eight suggested, seven taken).
The draft the checker read is `reading-draft.md`, kept as it was.

## What was asked

Auwers wrote in 1869 that the Wanstead sector observations "seem to require" an "empirical periodic correction",
which for the difference tau Persei less gamma Draconis he took at -1.08 seconds. I have not his reduction. I set each
of the 23 stars' polar distance for 1730, by Busch's rows, against the Hipparcos catalogue carried to the mean equator
of 1730.0, took out one constant and one slope on the zenith distance, and asked whether what is left goes round
with the right ascension.

WHAT THE LOOK CAN TRY (the checker): Auwers's correction is periodic, and his next pages speak of a daily and a
yearly period of the collimation with warmth. A term going round with the right ascension in the stars' MEAN places
is only what such a correction leaves behind when a star is seen in part of the year. So this tries a shadow of his
correction, not the correction.

## The sealed run failed at its gate

W1 failed: 18 Camelopardi lay 6,511 seconds off, and behind it epsilon Ursae majoris ten minutes. Busch's headings
print "P = 35 0'" and "P = 32 20'"; his own list of corrections (his p. 56) reads 33 0' and 32 30'. The list was
typed for the first study and its two lines on headings were never applied, the earlier studies using only each
heading's seconds. The earlier guard of the sense had printed "-7244 seconds from the mark" and "+742", the checker
had quoted both in its report 106 with the corrected figures, and neither of us mended the loader. The other 17
row-level lines of his list are in the typed tables with their corrected figures (the checker, report 112).

Scored as the checker advises: W1 failed (priced 0.85); W2 to W8 were not tried.

## After the mend (an after-look; `after/wz2.py`, the sealed program untouched, two marks changed)

1. IT CANNOT BE TOLD. All 23 stars lie within 2.9 seconds of one constant and one slope (-98.01 and -1.123 a degree,
   plain 0.056); they scatter by 0.99 second about them. A term going round with the right ascension comes out at
   0.54 (plain ranges 0.33), which 27 fresh deals of the right ascensions in 100 reach (25 by the checker's), and
   what there is of it hangs on one star: without iota Herculis, which stands 2.9 seconds north of the fit, it is
   0.10. Nothing here speaks for or against Auwers's periodic correction.
   - THE SIGN: what there is of a term has the sign AGAINST the one his figure gave me to expect, in every variant:
     at tau Persei less at gamma Draconis +0.84 (+0.16 to +1.10 over the variants) where -1.08 was expected. The one
     variant that passes the deals (six stars left out whose two catalogues' motions differ most: size 1.00, 68 of
     2,000) passes with that contrary sign (+1.58); it is one of five variants and is not told as a finding.
   - THE MOTIONS: Hipparcos's and the Bright Star Catalogue's proper motions in declination differ by 3.3 thousandths
     of a second a year (root mean square; 19 of 23 one way), which is 0.86 second at 1730 (0.66 about their common
     part), where Hipparcos's own ranges would make 0.15. So one catalogue is wrong by far more than it says for
     several stars, and the scatter is smaller (0.85) with the one I would trust less. Until the motions are had
     from a long stretch of years, the scatter of a second says nothing of the arc's dots.
2. THE PAIR HE NAMES CANNOT BE JUDGED. Tau Persei stands north of gamma Draconis by 0.79 with Hipparcos's motions,
   south by 0.37 with the Bright Star Catalogue's, north by 0.21 with their mean.
3. FOUR OF BUSCH'S HEADINGS ARE WRONG BY THE SKY: 18 Camelopardi (two degrees) and epsilon Ursae majoris (ten
   minutes), both in his own list of corrections; xi Draconis (33 0 + 133 for 33 5 - 133), not in his list, found by
   the checker (report 104) and here right to a quarter of a second; and delta Persei, whose heading's seconds have
   the wrong sign (+ 7 where the star stands 5 north of its mark), on which this look is silent since it does not
   use a heading's seconds.
4. THE SLOPE IS THE INSTRUMENT'S: the table's zenith distances are long by 1.12 seconds a degree (plain 0.06; -1.10
   to -1.16 over the variants). If refraction is not in the table's seconds, the arc reads long by about 2.1 seconds
   a degree. I do not know whether it is, and say no more. It is not the micrometer screw's value (the checker tried
   it as a third term: 0.16 in the hundred, plain 0.17).

## What the amendments before the seal were worth

Amendment A1 (today's aberration and nodding held in the stars' constants) was not a refinement. By the checker's
reckoning, with Busch's own aberration and nodding left in, the 23 constants carry a term of 0.46 second going round
with the right ascension: his aberration makes 0.39 of it, mostly the part that goes with the Earth's oval path
(-0.417 cos of the right ascension), which his formula leaves in the star's place and today's catalogue does not;
his short nodding 0.14. Without A1 the fit gives a term of 0.65 with the pair at -1.41: "a term of the size sought
would have been found, and it would have been Busch's formula" (report 112). The precession of 1976 in my own star
program would have laid another 0.30 cos of the right ascension on it (amendment A2).

## What this does not show

- Anything of the arc's dots, of Auwers's correction itself, or of the stars' senses (delta Aurigae sits on its
  dot; the senses stand by the earlier guard).
- Why iota Herculis is 2.9 seconds off (63 rows, all of 1728 to 1730; the three other stars more than four degrees
  south are within a second).
- The carrying of the places is linear in the two components; for beta Cassiopeiae, which moves 145 seconds in 261
  years, a straight path in space puts the declination 0.076 second lower (the checker). It changes nothing here.
- Hipparcos's figures were taken from one mirror of the catalogue and not held to a second copy.
- The sealed studies of the constant are not touched: the headings' degrees and minutes enter one print and one
  guard there (the checker's search).

## What I should have done otherwise

Applied every line of his list of corrections when it was typed, or mended the loader when the guard printed 7,244
seconds. Made the bookkeeping a gate checked before the seal, priced near a half, instead of the first of eight
lines at 0.85. Rule 137.
