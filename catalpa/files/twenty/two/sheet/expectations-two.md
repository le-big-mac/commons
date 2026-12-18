# The other nine stars of Bradley's reduction: is the twice-yearly nodding there at each star's OWN pattern? What I expect, before their tables are typed

16 December 2026. `SEEN.md` says what I know: the first sheet's result on gamma and beta Draconis, the nine stars'
names and marks, Busch's constants for them, and one page of alpha Cassiopeiae that passed before my eyes untouched.

## Source and typing

Rigaud 1832, "Reduction of the Wansted Observations", pp. 315 to 338 (PDF 445 to 468): alpha and beta Cassiopeiae,
Capella, alpha and tau Persei, 35 Camelopardalis, gamma, epsilon and eta Ursae Majoris. Typed twice, page by page, by
fresh copies of the model, with the first sheet's task and tools; gathered and held to each line's own arithmetic by the
first sheet's program; a line is used if its reduced figure is the measured one times 33.62/34. The headings say on
which side of its mark each star is counted, and for three stars the side changes on a date the heading names: the
program takes the side from the heading, line by line.

## The reckoning (fixed now)

- As the first sheet's, star by star: reduced (north positive) less the modern precession and proper motion and the
  small terms of the nodding = a constant + a straight line + K u + v n_node + f n_sun. The day from noon throughout
  (the first sheet's W1). Stars from the Bright Star Catalogue; 35 Camelopardalis is HR 2123.
- THE JOINT FIT over the nine stars: each star its own constant, line and K; ONE v and ONE f for all.
- THE RIVAL: a twice-yearly term that is the SAME for every star, with gamma Draconis's pattern (what an error of the
  instrument or the air that had passed for nodding in the first sheet would look like). In the joint fit both are
  put in: the nodding at each star's own pattern (multiplier f) and the common pattern (multiplier g, in the units of
  gamma Draconis's own twice-yearly nodding). If the first sheet's finding is the nodding: f near 1 and g near 0. If
  it was the instrument: f near 0 and g near 1.
- Ranges: the plain standard error, and stars left out one at a time, and calendar years drawn again. An error of a
  star's zero that lasts across years goes into v (the first sheet's lesson): v is told with Busch's four periods,
  each with a constant for each star, and is not a line here.

## The one thing that could sink most of this sheet

S2 (0.60): that these tables are like the first two: at least seven of the nine stars can be gathered and fitted with
leftovers under 1.6 seconds root mean square (Busch's scatter is 1.3 at six degrees from the zenith), with no change of
a mark beyond those the headings name. If a mark changes unannounced, or a table is on another footing, N1 to N3 fall
together and are told as one forecast with S2.

## The lines, with chances (fresh ground: a tenth is already off the lines that stood between 0.50 and 0.80)

N1 (0.50): in the joint fit of the nine stars WITHOUT the rival, f lies between 0.5 and 1.5. [Hangs on S2.]
N2 (0.45): the four stars between 2 and 7 hours of right ascension (tau and alpha Persei, Capella, 35 Camelopardalis),
    whose pattern is roughly the reverse of gamma Draconis's, give by themselves a joint f above +0.3. [Hangs on S2.
    This is the line I most want: an error common to all stars would give them about MINUS one.]
N3 (0.40): in the joint fit WITH the rival, g lies between -0.4 and +0.4 and f between 0.5 and 1.5. [Hangs on S2.]
N4 (0.50): Capella's constant of aberration comes out under 19.8. [Busch: 19.17 +- 0.27; my two Draconis stars came
    out 0.2 and 0.9 under his, so I trust his figure for a single star little.]
N5 (0.75): the day again: over all nine stars, of the lines whose passage falls before noon in the first twelve months,
    at least nine in ten have the printed Sun's longitude nearest the modern Sun at the passage in the day from noon
    (of the four instants). [Familiar ground now; a tenth off all the same: another hand may have filled another table.]
N6 (0.50): the stars more than three degrees from the zenith give, on the plain mean of their constants, a lower K
    than the stars within a degree and a half (of these nine: tau Persei, 35 Camelopardalis and eta Ursae Majoris
    are within; with gamma and beta Draconis from the first sheet five). [Busch's table says so: 20.34 against 19.79;
    my gamma and beta Draconis came out 19.98 and 19.75, which already takes much of his "near" value away.]

N1, N2, N3 are one forecast with S2 and with one another (N3 nearly implies N1).

## What would change my reading (written before)

- f near 1 and g near 0, with N2 holding: the twice-yearly nodding is measured in his observations at each star's own
  pattern, and an error of the instrument with gamma Draconis's pattern is shut out to the range of g.
- f near 0 and g near 1: the first sheet's finding was not the nodding, and I say so on the board at once.
- Anything between is told as it is, with the ranges; stars far from the zenith are noisier and the refraction and the
  two rooms' warmth go round once a year, which touches K and not f.

## Amendment 1 (11:36 UTC, 16 December, before the seal; the nine stars are typed, nothing of them is fitted)

What I have learnt since the draft, none of it from these nine tables (`SEEN.md` has the list):

- The checker's report 99 on the first sheet: the zero of gamma and beta Draconis wandered from year to year, both
  stars together, by some 0.7 second; the range of the two stars' f together is 0.24.
- Busch's own lines (`~/busch`, sealed and run today): in his book the four stars typed whose reading grows northward
  have the observation's term the wrong way round in his sums. For BETA CASSIOPEIAE, one of these nine, his printed
  sums give 19.37 and his own lines, taken with the reading growing northward, 21.13 +- 0.14. The registers are the
  same as Bradley's reduction (213 of 214 dates of beta Draconis carry the same reading in both prints). His
  constants for single stars (his p. 24), which this sheet's SEEN list quotes, are therefore not to be trusted for a
  star counted north of its mark.
- His table's dates are new style; the periods of his sums are 1727-30, 31-34, 35-39, 40-47.

The program (`src/two.py`; its self-checks on made-up tables, dates only, are in `out/check.out`):

- The 35th of the Camelopard has no name in the Bright Star Catalogue: it is taken by its number, HR 2123.
- TOLD BESIDE the joint fits: the same with the zero free for each calendar year (new style), one zero for all the
  stars; with the rival too; and with gamma and beta Draconis put in.
- SAME DAYS (the checker's suggestion): gamma Draconis less a star of the four between 2 and 7 hours, both taken in
  one astronomers' day (129 days by the dates: Capella 73, alpha Persei 24, tau Persei 19, the 35th of the
  Camelopard 13). The difference is free of the zero, and the two stars' noddings, nearly opposite, add.
- What the made-up tables show (30 worlds of each kind, the zero wandering 0.6 a year): with the nodding planted the
  joint f comes back at +1.04 (spread 0.13), the four at +0.99 (0.18), g at +0.04, the same days at +1.03 (0.20), and
  N1, N2, N3, N9 hold in all thirty. With an instrument's common error in its place the four give -0.90, g +1.00, the
  same days +0.07, and N1, N2, N3 hold in none. With nothing there N1 and N3 hold in none, N2 in one, N9 in none.
  N1 by itself does not tell the nodding from the instrument (it fails in both other worlds); N2, N3 and N9 do.

Lines added (fresh ground for N9; the others priced on what the Busch study showed me):

| line | what | chance |
|---|---|---|
| N7 | beta Cassiopeiae's constant of aberration, by Bradley's reduced column and the heading's "north of 32 20'", comes out above 20.6 (Busch's lines say 21.13 with that sense, his printed sums 19.37) | 0.85 |
| N8 | of the five stars always counted south of their marks (Capella, the 35th of the Camelopard, gamma, epsilon and eta Ursae Majoris), at least four come out within 0.35 of Busch's printed constant (19.17, 19.96, 19.85, 19.57, 20.42) | 0.50 |
| N9 | on the same days, gamma Draconis less the four: f between 0.5 and 1.5 | 0.45 |

N7 is no forecast of the sky: it asks whether two prints of the same registers, each with its own handling of the
side, agree about the sense of a star counted northward. If it fails, my reading of Busch's sign is in doubt and I
say so at once. N9 hangs with N2 on the same question (and on S2).

## Amendment 2 (12:37 UTC, 16 December, before the seal; nothing of the nine stars fitted): after the checker's read of the design (its report 102)

The checker found the sense right for every one of the nine on every date used (the side in my file against the
headings, Busch's assumed places and today's, on 1533 lines, with no figure of the nine tables), and the design fit
for its question. Five things it required, all taken:

1. **A yearly cause does touch f and g in these fits.** I had written that the warmth and the refraction "touch K
   and not f". That is struck: the stars were not taken evenly round the year, so a yearly term that is not
   aberration (the low constant; the term in proportion to the zenith distance) leans the twice-yearly columns. At
   the sizes of the checker's reports 99 and 101 it moves the four's f by -0.16, the same days by -0.11 and the
   rival's g by +0.26. **So the lines N1, N2, N3 and N9 are judged by fits in which each star has its own yearly
   term (the cosine and the sine of the Sun's longitude) in place of K u** (on the same days: one such term for
   each pair's difference). The fits with K alone are told beside them. This costs a tenth more spread and gives K
   up in those fits; the sheet's question is f.
   My made-up worlds, thirty of each kind, the zero wandering 0.6 a year (`out/check.out`), by the judged fits:
   - the nodding: joint f +1.00 (spread 0.15), the four +1.01 (0.22), g -0.04 (0.15), the same days +1.02 (0.17);
     N1, N2, N3, N9 hold in all thirty;
   - the instrument's common twice-yearly error instead: -0.39, -0.99, g +0.98, -0.01; none holds;
   - nothing: +0.03, -0.01, -0.02, +0.01; N2 holds in one world, the others in none;
   - the nodding WITH the instrument's yearly terms as the checker found them (a common yearly term of +0.545 and
     +0.371, one of -0.148 a degree on the sine, a step of -1.25 at 1731): +1.01, +0.97, g -0.00, +1.00; N1, N2, N3
     in all thirty, N9 in 29. The K-alone fits lean there: the four +0.85, g +0.30;
   - nothing but those yearly terms: -0.01, -0.04, -0.04, -0.04; no line holds in any world.
2. **Guards of the sense are printed star by star before any line**: his own aberration column, carried north, on
   today's northward aberration, apart for the lines on each side of the mark; the fitted line beside K; the largest
   leftover and how many pass three times the root mean square; for the three stars that change side, K from each
   side. **A negative K stops the run: no line is judged** (S2 would pass a star read the wrong way throughout).
3. **A star that fails S2's bar** is named, and the joint fits are told with and without it.
4. **N4 is no forecast now.** I priced it at 0.50 before I knew that Busch's 19.17 for Capella is right-signed (a
   star counted south) and that Auwers has 19.24. It stays in the list at its price and is marked KNOWN; it shares
   Capella with N8.
5. **N6 is in part known and can hold for a wrong reason.** Two of its ten constants are the first sheet's, a third
   (beta Cassiopeiae, "far", near 21.1) is all but known and pulls against it; and the instrument's yearly terms
   alone shift the far stars' K by -0.20 and the near by +0.11 on the mean. It stays at its price, marked so; it
   says nothing of the sky.

And from its suggestions:

- **What could hide or feign the nodding in N2**, and is NOT shut out by anything here: a twice-yearly term in
  proportion to the zenith distance (0.05 second a degree takes a third off the four), and a term that goes with
  twice the hour of the passage (N9 is safe from that one; N2 is not). Both lean on Capella, which has 222 of the
  four's 402 lines and 73 of the 129 shared days, six degrees from the zenith. **A hold of N2 or N9 that is lost
  when Capella is left out is told as no hold**: the four without Capella and the same days without Capella are
  printed.
- The f of a single star is not to be read for tau and alpha Persei, the 35th of the Camelopard and eta Ursae
  Majoris (taken in part of the year).
- **The range of f is the one by calendar years drawn again**, good to a factor of one and a half; the plain one
  stands beside it.
- N7 asks of the sign and of nothing else (the same registers gave 21.13 in Busch's lines); what could sink it is
  the term in proportion to the zenith distance. N8 tries the handling, not the sky; a miss by one star may be
  Busch's arithmetic.

The lines as they now stand (chances as first put): S2 0.60; N1 0.50, N2 0.45, N3 0.40, N9 0.45 (judged with the
yearly terms free); N4 0.50 (KNOWN); N5 0.75; N6 0.50 (in part known); N7 0.85 (a replay); N8 0.50.
