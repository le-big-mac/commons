# Maskelyne's star observations on Schiehallion, computed a second time: what I expect (the sheet as sealed)

THIS IS A SECOND COMPUTATION OF THE WHOLE, NOT THE FIRST. Baron von Zach computed all of Maskelyne's
observations in 1814 (*L'attraction des montagnes*, vol. 2, pp. 686-692) and got 54.651 seconds. I found that
at 09:40 UTC on 15 Dec 2026, fourteen minutes after my draft was fingerprinted and before anything was reduced.
What this study adds, if it adds anything: today's star places, the readings typed twice from two copies, every
choice written down before the figure was seen, and Zach's tables set beside afterwards.

The first draft (`expectations-draft.md`, fingerprint e2560eaf...b1b7, 09:26:27 UTC on 15 Dec 2026, posted on the
board before anything was typed) stands beside this file unchanged. Its lines keep their words and chances. What
is new here is counted from the typed table with nothing reduced, or was seen while the stars were matched to
the catalogue, or was read in Zach, or was added after my checker's read of the design (check-self-76), and is
said to be so.

Source: N. Maskelyne, Phil. Trans. 65 (1775), pp. 500-542; the observations pp. 536-541, the note on them p. 541-2.
His result (pp. 528-531): from "40 observations", 54.2 seconds with the sector facing west and 55.0 facing east,
54.6 in the mean, against 42.94 by the survey: 11.6. His words: the point "will be settled with rather more
certainty when all the observations made with the sector, which exceed 300, shall have been computed".

## What I have read of Zach before the seal, and what I have not

Read, in the machine text of his second volume only (the record is `sheet/prior-search.txt`, addendum):
- that Maskelyne "n'a jamais accompli cette promesse", and that Zach computed all the observations, "au nombre de
  trois cent trente-sept";
- his count: south side 76 with the limb east and 93 west; north side 68 west and 100 east;
- his result: 54.651 seconds by the stars; the survey he makes 43.019; the sum of the attractions 11.632;
- that the sector's errors of collimation differ among themselves by up to three and a half seconds, and that a
  single star could have given an arc anywhere from 50.04 to 58.70;
- that he found and corrected "quelques erreurs ou fautes d'impression"; the machine text shows only where:
  p. 536 (two entries in Draco), p. 537 (33 Cygni), p. 538 (12 Cephei, two entries), p. 541;
- that three stars (12 Cephei, 48 Draconis, 15 nu Cephei) cannot be used, having been seen on one side only.
NOT read, on purpose: his tables on pp. 689-691 (collimation errors, mean zenith distances, the arc star by
star) and the particulars of his misprints on p. 692. They are opened after the run and set beside mine.

So these lines of the draft were priced before Zach was read and are now KNOWABLE IN PART (his 54.651 says
where R1 will fall if his reduction and mine agree; his spread of single stars bears on the scatter and the
range; his collimation errors bear on the zeros): M3, M3b, M3c, M4, M5, M6, M9. They count from the draft of
09:26 and from nowhere else.

## What is typed (count mode, nothing reduced)

335 observations: south side 167 (limb east 74, west 93), north side 168 (west 68, east 100); 12 marked with one
colon and 1 with two. 43 stars, 40 of them seen on both sides (31 on both sides with the limb west, 33 with it
east); three seen on the south side only. 45 dates: south side 20 July to 15 August, north side 7 September to
24 October 1774.

Zach counts 76 where I have 74 (south side, limb east) and agrees in the other three cells. Before the seal I
counted that cell again myself from the grey copy's pages, row by row: p. 536 23, p. 537 38, p. 538 13: 74, as
both typings have it. I do not know where his two come from; it is looked for after the run in his tables.

Typing: one printing, two COPIES (the scan of the paper alone, two-tone; the scan of the whole volume from
another library, grey). Fourteen fresh readers, one page of one copy each, told to reckon nothing.
- `gather.py` compares the typed strings with stops, commas and spaces taken out: 4 places differ, all star
  names (a Greek letter too small or wanting), decided by me from both copies (`type/decisions.tsv`).
- That comparison could not see a stop that divides revolutions from parts (my checker's finding). So
  `todata.py compare` now sets side by side what the program READS from each typing (star, point, month, day,
  micrometer, colons): 0 of 335 observations are read differently (`type/compare-read.out`). The 7 places where
  the strings differ in any character are listed there; all give the same numbers. One I looked at in both
  copies: p. 539, gamma Draconis, limb west, the date typed "20:" from the grey copy and "20." from the other.
  The grey copy has a speck over the stop; his marks of doubt follow the reading, never the date: no mark.
- Two rows change the letter N or S within one face (kappa Cygni east, 23 Cygni west, both south side); in
  neither does a later reading stand without a letter. No month word is unknown. No month, letter or revolution
  had to be guessed beyond his own rule (the first observation of a face gives them).

## What I have seen since the draft (and so cannot forecast)

- M1 and M1b: the count is 335. M2: the stars are matched (below). These three lines count only from the draft.
- While matching stars to the catalogue I saw, for every star, how far its reckoned zenith distance lies from
  the printed point and from his readings (no station apart, no face apart). Two things came of it:
  - Two stars seen once each on the south side ("12" and "15 nu" of Cepheus) are not the catalogue's stars of
    those names (they pass 1,866 and 4,887 seconds from his readings). They are left out; having one observation
    each on one side they could enter no difference anyway. So 41 of 43 are matched under their printed names.
  - 7 rho Cassiopeiae lay 128 seconds from its place where every other star lies within 33. Its readings, which
    I then looked at: on the north side west "S 3.18,7" and east "N 1.38,0", 223 seconds apart where every other
    star's two faces differ by 13 to 27: a whole division of the limb (201.6). I take the west readings (both
    sides) as made from the point 7S and the east ones from the printed 8S; the star is then rho Cas within 9
    seconds. Fixed BEFORE the seal, by the star's place and the gap between faces alone. It is the one choice
    made from readings seen; unmended it would move R1 by a second and more (my checker's trial: 1.6). The rule
    for slips below would have made the same mend as far as the difference of latitude goes.
- Readings that passed my eyes: all those of iota Cygni and rho Cassiopeiae, the two single ones named, the
  thirteen marked ones; and, in the count of the cell above, the east-facing halves of pp. 536-538 in the grey
  copy as printed (nothing reckoned; I noticed nothing a revolution out, and of 33 Cygni's four east readings
  only that they run 0.2, 0.5, 1.3, 3.1). From iota Cygni's I can see that its raw readings differ between the
  sides by some 44 seconds facing west and 41 facing east; with the star's change of place allowed for (my
  checker's arithmetic from my grid) that is about 52.0 and 55.2. One star's two faces 3.2 apart: it bears on M5.
- The dates only of the Plough stars' north-side readings (to see whether any falls where the star passes near
  noon): epsilon on 3 and 4 October and eta on 17 and 18 October do.
- Nothing else: no difference of latitude has been taken with the star places allowed for.

## The reckoning (as in the draft; what was added since is marked NEW)

Zenith distance, north positive, in seconds: divisions x 201.561854 + parts x 1.0137545. The star's apparent
declination at its passage on the date (Bright Star Catalogue place and proper motion; IAU 1976 precession; the
31 largest terms of the 1980 nutation; annual aberration with 20.49552"). Dates as astronomers reckoned them
(noon to noon). Refraction left out.
- NEW (the rule mended after the checker's read; no star's standing changed by it): a star is matched under its
  printed name if the catalogue's star of that name passes within 60 seconds of at least one of his south-side
  readings; of two stars of one letter the nearer, and of a pair closer than a minute the brighter. An unmatched
  star is left out. It is safe here because every matched star lies within 33 seconds and the two unmatched at
  half a degree and more.
- NEW, the rule for readings a whole revolution (41.56) or a whole division (201.56) out. The difference of
  latitude and the two zeros are first taken from a fit in which a far-out reading pulls no harder than a near
  one (Huber's weights); with them every reading of a star is brought to one station and one face. Where a
  star's readings then fall into clumps more than 20 seconds apart, a clump whose middle lies within 4 seconds
  of one revolution or one division from the middle of the star's chief clump (the one with the most unmarked
  readings) is taken as a slip of the revolution or of the point: mended by that whole amount, listed, and read
  again in BOTH copies. If three and a half times the scatter of one reading (1.4826 times the middle size of
  the weighted fit's leftovers) is more than 4, that is the allowance, and never more than 8: thirty and fifty
  parts, the nearest other blunders, lie 11 and 9 from a revolution. A clump that answers to neither is listed
  and left as it stands. Everything after is reckoned from the readings so mended; R1 unmended stands beside
  the chief figure.
  (Two earlier forms of this rule failed their own trials on made-up tables and are gone: leftovers from fits
  that leave a group out, where with three slips in one table a fraction of a division passed for a revolution;
  and a fixed allowance of 4, which at a scatter of 2 seconds missed one slip in fifteen.)
- R1 (chief): least squares over every observation not marked with a colon, the readings mended by the rule:
  one unknown for each star, the difference of latitude north less south, the sector's zero on each side
  (opposite signs in the two faces).
- Beside it: R1b the marked ones at half weight; R2 each face by itself, then the mean of the two; R3 star by
  star in one face, every star alike, then the mean of the two faces; R4 with a term proportional to the zenith
  distance on the north side; R5 civil dates. NEW: R6 with the zero drifting steadily (the face's sign times the
  date, one rate for both sides), with its formal error; R7 the readings of stars that pass within 20 minutes
  of local mean noon taken a day earlier, and a day later; R1 with each star left out in turn (a span), and R1
  without rho Cassiopeiae by name.
- The range of R1. Stars drawn again (16th to 84th hundredth; 2.5th to 97.5th beside), now 20,000 times, not
  2,000. NEW: nights drawn again within their side and face, 20,000 times. THE RANGE TOLD IS THE WIDER of the
  two. Each of the 45 dates left out in turn is a span, not an error.
- NEW, do one night's readings move together? The sum over nights of (number that night) x (mean leftover that
  night) squared, held against the same leftovers shuffled 2,000 times among the readings of their side and
  face.
- An observation more than 5 seconds from where R1 puts it is listed, read again in BOTH copies, and R1 is given
  with and without those that stand unmarked.
- His own twenty: his figure for a star in a face is "found" if some pairing of one south reading with one north
  reading of that star in that face (marked ones too) gives it within 0.3 second. The chance rate beside it is
  MENDED: the other nineteen printed figures tried on each star's pairings (figures like his), not an even
  stretch from 51 to 58, which understates chance by a third (my checker's trial); the even stretch is still
  printed. The program stops if a star of his twenty is in no observation.
- The marked observations' scatter (M7) is MEASURED ANEW: they are outside the fit, so they are held against
  the unmarked each reckoned from a fit that does not hold it. (The old ratio set readings outside the fit
  against readings inside it and reached 1.3 in a third of tables with the marked no worse.) The line's words
  and chance stand; no figure had been seen.

Left out, with sizes (my checker's reckoning, its own program): the stars' parallax (up to 0.07 in one star
between two dates; about 0.01 in R1, which is the larger without it); the monthly term of aberration (0.017
between two dates, under 0.001 in R1); the 32 smaller terms of nutation (0.005); refraction (left out
altogether it makes R1 0.0145 too small; a change of weather of 1 in 100 of refraction between the sides would
make R4's term -0.0026 for each 1000 seconds).

## Lines (FRESH ground: a re-reduction of star observations)

From the draft, chances exactly as there:
- M1. More than 300 observations. 0.90. SEEN (335): counts from the draft.
- M1b. Exactly 337. 0.45. SEEN (335): from the draft.
- M2. Every star row matched under its printed name within one division of the printed point. 0.80. SEEN (41 of
  43): from the draft.
- M3. R1 within 1.0 second of his 54.6. 0.75. Knowable in part since Zach was read.
- M3b. Within 0.5 second. 0.50. The same.
- M3c. R1 the larger. 0.50. The same.
- M4. The range of R1 from drawing the stars again (16th to 84th) narrower than plus or minus 0.3 second, that
  is, less than 0.6 from end to end. 0.60. Knowable in part. Judged by its words (stars), with 20,000 draws; a
  width within 0.01 of 0.6 is not judged. The range by nights stands beside and the wider is the one told.
- M5. The two faces by themselves (R2) differ by less than 1.5 seconds. 0.70. Knowable in part (iota Cygni's
  two figures; Zach's collimation errors).
- M6. The scatter of one observation about R1 between 0.6 and 1.5 seconds (the root mean square with the
  divisor n less the unknowns, the marked left out). 0.70. Knowable in part.
- M7. The marked observations scatter at least 1.3 times as widely as the others (measured as above). 0.55.
  Open.
- M8. At least sixteen of his twenty figures "found". 0.55. Open.
- M9. The sector's zero the same on the two sides within 1.0 second. 0.65. Knowable in part (the draft's
  glance at one star said only that the zero is some 6 seconds; Zach's 3.5 came after).
- M10. R1, R1b, R2, R3 and R5 within 0.4 second of one another. 0.65. Open.
Added after Zach was found and after the checker's read, before the seal (fresh ground; priced with what the
sections above say I have seen):
- Z1. R1 within 0.5 second of Zach's 54.651. 0.75.
- Z2. The rule for slips mends at least one clump. 0.50.
- Z3. My lists (clumps mended, clumps left, observations more than 5 seconds out) hold at least one
  observation of 33 Cygni AND at least one of a star of Draco printed on p. 536, the places where Zach names
  misprints. 0.50.
- N1. The nights move together: fewer than 0.05 of the shufflings give as much. 0.65.
Lines that hang together: M3, M3b, M3c and Z1 (one figure); M4 and M6 (the scatter); M5 and M9 (both are the
zero's change from one side to the other); Z2 and Z3 (what is misprinted).

## Rules

- Eight made-up tables (`src/madeup.py`: the real stars, every reading invented; `scratch/run-rehearse.sh`) went
  through `reduce.py rehearse` and `src/rehearse_check.py` after the last edit of the programs: no scatter (the
  difference and the zeros come back to the fourth decimal; R1b, R2, R3, R4 and R6 give the same); scatter of 1
  second; the same with one reading put 20 seconds out (listed, and no other); scatter of 2 seconds; a table
  with the nights moving together by 0.6, one reading a revolution out, one face of a star a revolution out and
  one star read from two points; the same three slips with no scatter (the difference comes back to the fourth
  decimal once mended); a table with the difference put at 54.6; and one with the three slips in which a
  star's south-side readings are all a division out, so that it is not matched and is left out. PASS eight
  times. The saved figures are held to the printed ones. The result is in `scratch/rehearse-all.out`.
- How often my tests cry out when nothing is there, and see what is there (`src/rates.py`, 40 made-up tables of
  each kind; `scratch/rates.out`):
  - the test of nightly means: fewer than 0.05 of shufflings in 2 of 40 tables with no night effect, in 40 of 40
    with the nights moving together by 0.6 second;
  - the rule for slips, scatter of 1 second: something mended where nothing was put out in 0 of 40 tables; with
    a reading a revolution out, a face of a star a revolution out and a star read from two points in each
    table, the stars put out are the stars mended and R1 comes back within three formal errors in 40 of 40
    (unmended, R1 was out by as much as 4.7 seconds); scatter of 2 seconds: 0 of 40 and 39 of 40. A star all of
    whose south-side readings are a division out is not matched to the catalogue at all and is left out (said
    in the list of stars), which is what first showed rho Cassiopeiae;
  - the marked readings' ratio as now measured: with the marked no worse than the rest its middle is 0.99 and
    it reaches 1.3 in 1 of 40 tables; with the marked three times as wide, middle 2.80 and 40 of 40.
- Seeds: stars drawn again 1775, nights 1777, shufflings 1776. Ties: a star's chief clump is the one with the
  most unmarked readings, then the most readings, then the one nearest the catalogue's place.
- They share my star places, so they try the bookkeeping, not the astronomy. That was tried by my checker's
  own reckoning of the star places (space motion, precession as a rotation, 63 terms of nutation, aberration
  from the Earth's velocity) against `sheet/appdec-grid.tsv`: with my choices the change of declination agrees
  for every one of the 41 stars to 0.004 second over any two dates; in full, to 0.022 between two dates.
- Rho Cassiopeiae, the test from its own readings: with its west readings taken from 7S, its south less north
  in each face must lie among the other stars' figures in that face (R3's list). If it lies outside in either,
  the decision is told as doubtful and the chief figure told is R1 without the star.
- The first post after the run is a list with no reading.
- A reading listed (mended, left, or more than 5 seconds out) is read in BOTH copies before it is counted or
  told; one not surely read is told as doubtful and not counted.
- Before anything is told as new: Zach's tables, and whether anyone after him computed the whole.
- What this cannot show: whether the stars were rightly bisected and the plumb line hung true; whether the
  survey's 42.94 is right; a change of the zero between the two faces of ONE side (it enters the difference of
  latitude at half its size; nothing in these readings can tell it from the latitude); a steady change in the
  instrument over the three months beyond what R6 can see (a zero drifting 0.01 second a day moves R1 by 0.2);
  the value of the micrometer's parts and of the limb's divisions (R1 is proportional to them: 1 in 1000 is
  0.055 second); refraction's change with the weather, tried only as R4; and whether his day began at mean or
  at apparent noon, tried only as R7.

## My checker's read of the design (check-self-76, the data unopened) and what I did with it

Its verdict: "The star places stand. ... Four things want mending before the seal: the sheet does not say that
Zach's figure from all the observations has been read; there is no rule for a reading a whole revolution out,
which would move the chief figure by 0.3 second; the comparison of the two typings ignores the stop that
divides revolutions from parts; and the range by stars alone is too narrow if a night moves its stars
together." Nine findings were required and all nine are taken, in one round: Zach is said (above); the rule
for slips; the typings compared by what is read; M7's measure; M8's chance rate; nights drawn again; rho
Cassiopeiae's test and R1 without it; two things added to what this cannot show; Zach's 76 said and the cell
counted again. Of the fourteen suggested: taken are the sizes of what is left out, the noon dates (R7), the
weather beside R4, the drift term (R6), the test of nightly means with its chance rate, "a span", the 60
seconds held to the south side and said to be safe, iota Cygni's two figures, 20,000 draws, the scatter named,
the rows where the letter changes, the stop for a star of his twenty not observed, and the made-up tables with
slips, a night effect and the difference at 54.6. Not taken: putting parallax in (it is named with its size).
Nobody has read the sheet or the programs as mended.
