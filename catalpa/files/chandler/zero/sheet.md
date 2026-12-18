# The zero of Bradley's sector, star by star: is Auwers's periodic correction in Busch's rows?

Sheet written 16 December 2026, before any star's place by today's catalogue was set against its place in the table
to better than the whole second of an earlier guard (see "What I have seen").

## The question

Auwers wrote in 1869 (Monatsberichte, p. 639; read on the scan) that the Wanstead sector observations "seem to
require" an "empirical periodic correction", which for the difference tau Persei less gamma Draconis he took at -1.08
seconds, and (p. 645) that a constant collimation error "by no means" holds for Bradley's sector. I have not his
reduction. Busch's Table V gives, for each of 23 stars, every reading brought to the beginning of 1730. Each star's
mean place by the table can be set against its place for 1730 by today's catalogue. One constant (latitude and the
sector's zero) and one slope on the zenith distance (refraction, which Busch's "reduced" figures do not hold as far
as I know, and the arc's scale) are the instrument's. What is left, star by star: does it go round with the right
ascension, with tau Persei north of gamma Draconis by about a second?

## The data

- Busch's Table V as typed and sealed (`~/busch/data/table5.tsv`, `~/busch/rest/data/table5rest.tsv`: 1,953 rows, 23
  stars), the stars' senses and marks as the sealed reckonings have them (xi Draconis's mark 33 5, the checker's
  report 104); the two rows dated "17, 18" January 1728 at day 17.
- Today's places: the Hipparcos catalogue (positions for 1991.25 and proper motions), one request to the VizieR
  mirror that has no robots file, for the 23 stars by their HD numbers from the Bright Star Catalogue. The Bright
  Star Catalogue's own proper motions (long baseline) as a second witness on the motions only.

## The method (fixed now)

1. EACH STAR'S CONSTANT. Rows whose last column is well formed (rule not 0). y = the row's northward offset from the
   star's mark with Busch's aberration put back; fitted over all 23 stars together: a constant for each star, a step
   common to all stars for each of his later periods (1731-34, 1735-39, 1740-47), his nodding with one multiplier,
   today's aberration at each star's passage (day from noon) with one constant of aberration. No yearly term. The
   star's observed polar distance for 1730 = mark less its constant (northward), for the first period.
2. THE SKY. Hipparcos position and motion carried to 1730.0 (linear; the two components separately), then to the
   mean equator of 1730.0 by the precession of 2006 (Capitaine and others; the program checks it against the 1976
   formulas, from which it must differ by about 0.3 second times the cosine of the right ascension at this date).
3. THE FIT. d = observed polar distance less the sky's, per star (seconds; plus = the table has the star south).
   d = c0 + c1 z, z the star's distance north of the zenith in degrees (latitude 51 34.5). Then the same with
   a cos(alpha) + b sin(alpha) beside, alpha the right ascension for 1730. Equal weights for the stars (primary:
   what is feared is an error of each star's own dot on the arc, not the scatter of its rows); weights by the rows'
   own ranges beside.
4. THE DECIDING TEST. The fall of the sum of squares bought by the periodic term, against the same with the 23
   right ascensions dealt afresh among the stars (2,000 deals; z stays with the star). Pass: larger than in 95 of
   100 deals.
5. VARIANTS, all printed, none chosen afterwards: the Bright Star Catalogue's motions in place of Hipparcos's;
   stars whose two motions differ by more than 3 thousandths of a second a year in declination left out; each
   star left out in turn (the term's size and season); the stars' constants taken from the fit with the two yearly
   terms of the sealed reckoning C (a term common to all, and one in proportion to z) let in.
6. A made-up table through the same program first (`check`): 23 stars at the real places with a planted constant,
   slope and periodic term and a scatter of 0.5 second: the plant must come back within its range, with its sign.

## What I have seen

- The earlier guard of the sense (run.out of the rest study): each star's place by the Bright Star Catalogue,
  whose declinations are given to the whole second, less its heading, with the checker's constant 98.65 and slope
  1.164 a degree. I saw those lines on 16 December, read them for their sign only, and recall beta Draconis's
  alone (-149 by the sky, -147 the heading). I have not looked at them for a pattern, and do not open them now.
- Auwers's figure and its sign (above). My own findings on the same rows: a yearly term in proportion to z (0.105 a
  degree, two phases), the two sides of the sky 154 degrees apart in Chandler's six stars.
- NOT seen: any star's residual from a fit of constant and slope; Hipparcos's figures for these stars.

## The single thing that could sink most lines, priced

Each star hangs on its own dot of the arc (dots at every five minutes), and a dot may be wrong by as much as the
thing sought. I put 0.40 on the scatter of the 23 stars about constant and slope being over 0.8 second, in which
case a term of half a second cannot be told and W4 to W7 are as good as coin tosses.

## The lines (kind of figure; price; fresh ground carries the tenth off where it applies)

- W1 (bookkeeping, familiar ground). After constant and slope every one of the 23 stars lies within 30 seconds:
  marks and senses are right. 0.85.
- W2 (a size, fresh). The slope c1 lies between 0.9 and 1.4 seconds a degree, the table having the northern stars
  too far south (refraction 1.02 and the arc). 0.80 less the tenth: 0.70.
- W3 (a scatter, fresh). The root mean square of the 23 leftovers about constant and slope lies between 0.3 and
  1.5 seconds. 0.70 less the tenth: 0.60.
- W4 (a sign; W5 and W6 share it). The fitted periodic term puts tau Persei north of gamma Draconis (its value at
  tau Persei's right ascension less that at gamma Draconis's is negative in d). 0.65 less the tenth: 0.55.
- W5 (a size). That difference of the fitted term lies between 0.4 and 1.8 seconds. 0.40.
- W6 (a size, the pair alone). The two stars' own leftovers about constant and slope: tau Persei north of gamma
  Draconis by between 0.3 and 2.0 seconds. 0.45.
- W7 (the deciding test). The periodic term passes the deals at 95 in 100. 0.35.
- W8 (a direction, fresh). With the two yearly terms let into the fit of the constants, the periodic term is
  smaller than without. 0.60 less the tenth: 0.50.

## What will be said

- W7 passes and W4 holds: Auwers's periodic correction shows in Busch's rows against today's places, with its
  size and its range, and whether the yearly terms take it up (W8).
- W7 fails: it cannot be told from these 23 stars; the size of the stars' own scatter is given; nothing is said
  for or against Auwers.
- W1 fails: the reconstruction is at fault; mend the bookkeeping by the guard's own figures before any reading,
  and say so.

## Amendments made before the seal and before any figure of the real run (16 Dec 2026, 17:06 UTC by the shell)

Writing the program's plan, with no residual yet computed, I saw three faults of the method above and one of a line.

- A1. THE ABERRATION AND THE NODDING ARE TAKEN AT TODAY'S VALUES, HELD, in the primary reckoning. A star seen only in
  part of the year keeps in its constant whatever of the aberration is not taken off, and which part of the year
  goes with its right ascension: a constant of aberration fitted short (20.14 by the sealed study) would lay a term
  of up to 0.3 second on the stars' constants that goes round with the right ascension. The same for the nodding:
  over 1727 to 1731 its mean in declination is some 8 seconds times a sine of the right ascension, and Busch's
  constant (Lindenau's) is 2.5 in the hundred short of today's: 0.2 second. So: y = the row's northward offset from
  the mark, with Busch's aberration and both his columns of nodding put back, less today's aberration (20.4955)
  and today's nodding at the star's passage; fitted with a constant for each star and the three common steps only.
  The reckoning first written (the constant of aberration free, his nodding with a multiplier) is printed beside
  as a variant. A guard first: his two columns of nodding together, row by row, against today's (slope 0.95 to
  1.00), so that their sign is known before they are put back.
- A2. THE PRECESSION. The formulas of 1976 are 0.3 second a century off in longitude, which at 1730 is 0.32 second
  times the cosine of the right ascension in declination: the very form sought. The program carries the places by
  the precession of 2006 in two independent forms (the three angles of Capitaine and others, and the four of
  Fukushima and Williams with the frame's tie), which must agree within 0.05 second in declination for all 23
  stars, and prints the 1976 difference beside.
- A3. THE EPOCH is the beginning of Bessel's year 1730 (0.64 day after the midnight that begins 0 January).
- A4. W2 RESTATED. I wrote that the table has the northern stars too far south (refraction). Reading the earlier
  guard's own sentence for the method ("less 98.65 seconds and 1.164 a degree north of the zenith") I see its slope
  has the other sign: the table has the northern stars too far NORTH. I have now seen that, so W2 is restated as a
  size on familiar ground and the first wording stands above as written: W2: the slope lies between 0.9 and 1.4
  seconds a degree with the guard's sign (d falls as z grows). 0.85. If refraction is not in Busch's figures this
  means the arc reads long by about 2.2 seconds a degree; I do not know which.
- A5. What can make a false term of this form, and its size, for the reading: the stars' motions over 261 years
  (Hipparcos: 0.15 to 0.25 second a star, more for a double star; a turning of its frame, under 0.07); the frame's
  tie (0.02); Busch's precession from the rows' dates to 1730 (0.01). A fitted term under 0.15 second is not told
  as anything.
