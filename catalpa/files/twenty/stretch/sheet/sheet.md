# A jump in the zero of Bradley's sector on 20 March 1728 (old style): Chandler's finding of 1901 tried on my rows of Busch's table

Written 19:30 UTC, 16 Dec 2026, before any real figure of this look was seen.

## Where it comes from

Rule 138 (7) applied to the page staged for 22 Dec (Chandler's yearly swing of 1891): I looked for his own later papers.
Astronomical Journal no. 513 (vol. XXII, pp. 71-75, closed 13 Dec 1901), "Variation of latitude from Molyneux's and
Bradley's observations" (machine text read through; the table, the list by date, the formula and the passages on the
breaks read on the scan, `~/.cache/ch513`): the plumb-line's wire broke on 20 March 1728 (old style) and was replaced;
he "reduced anew all the observations from February to April, inclusive", took for sixteen stars the mean before less the
mean after "expressed in polar distance", and found +0.90 with a probable error of 0.11 (0-12 h +0.65, 12-24 h +1.22;
north +1.02, south +0.72); by date the means go from about +0.3 before to about -0.9 from 21 March. No change at the other
breaks (13 Dec 1727, 24 June 1728, Sept 1728, 30 Sept 1729). He takes 0.90 from his means of 1891 before 21 March o.s.
(1 April n.s.) and solves again: a fourteen-month term of 0.300 and a yearly term of 0.303 (half-ranges).

Thirteen of his sixteen stars are in Busch's Table V with rows on both sides of the break in his window (theta and chi
Ursae Majoris and 21 Canum Venaticorum are not in the table: so he had more than Busch's table, I suppose the registers).
The first star of his table is printed "beta Draconis" and stands before alpha Cassiopeiae; beta Draconis comes again in
its place. I take the first for beta Cassiopeiae (my supposition: with it his eight northern and eight southern stars
come out); the count is given with and without it if it matters.

## What I have seen

- Chandler's printed figures above. His printed mean replays from his table (+0.897).
- The counts of my rows before and after the break, star by star (52 and 52 in the thirteen stars). No leftover.
- My earlier figures: the six zenith stars' yearly term in his reduction +0.359, +0.137 (size 0.384); with today's
  aberration at the passage and the size the six give when it is free, 20.148: +0.141, -0.134.
- The program's made-up tables (`step.py check`): a planted jump of 0.9 comes back as 0.95 (spread 0.17) in the window
  and 0.90 (spread 0.06) in the fit over all stars; with none planted 0.05 and 0.00. With nothing planted and a scatter
  of 0.9, 18 tables of 40 show 0.55 or more at some other date: so a difference of a half second at one date in 38
  is nothing.

## The one thing that could sink most of the lines

That the jump is not in Busch's rows as I hold them (Busch might have allowed for it, or my sense of a star's leftover
might be wrong for some stars). I put that at 0.15. If the weighted mean in M is below 0.45 the lines L2 to L7 mean little.

## The lines (program `src/step.py real`; D = polar distance before less after, his sign; C = his reduction of 1891;
## M = today's aberration at the passage with today's constant)

Kinds: G a count of stars and a difference of two means; L1, L7 a mean with a range; L2 a comparison of two scatters;
L3 a count over 38 dates; L4 a difference of two short means; L5, L6 a change in a fitted figure. Ground: familiar
(my own rows and programs), a new term. L1, L4 and L7 hang on one sign (the jump is there); L5 and L6 on what it does.

- **G (0.50).** The replay of his table: in C my D is within 0.40 of his printed figure for at least 9 of the 13 stars,
  and my weighted mean of the 13 is within 0.25 of his weighted mean of the same 13. (He may have had rows Busch has
  not; three of the 13 have one row before the break.)
- **L1 (0.75).** The weighted mean D of the thirteen in M lies between +0.55 and +1.25.
- **L2 (0.55).** The stars' weighted scatter about their mean is smaller in M than in C (the instant of Busch's
  aberration, which differs with the right ascension, taken out).
- **L3 (0.65).** Among the other dates tried (1st and 16th of each month, Dec 1727 to Dec 1730, weight at least half
  the break's; dates whose window holds the break not counted) none shows a difference as large as the break's.
- **L4 (0.60).** By date: the last four days with rows before the break, less the first four after, at least +0.50
  (polar distance): it is sudden.
- **L5 (0.50).** With the jump let in, the six zenith stars' yearly term in his reduction is smaller than 0.30 in size
  (it is 0.384 without).
- **L6 (0.40).** With the jump let in, the six stars' aberration (today's reckoning at the passage, size free, a yearly
  term beside) comes out at least 0.05 nearer today's 20.4955 than without.
- **L7 (0.70).** The jump fitted over all 23 stars before 15 March 1731 (fit c) gives D between +0.50 and +1.30.

## What will be said either way

If the jump is there: the pages of the 21st and 22nd say that Chandler found it in 1901, that my rows show it, and what
it does to the figures printed there; nothing is called new. If it is not there in my rows: that is said, with his
figures beside, and the registers (Rigaud 1832, unopened) are the next source.
