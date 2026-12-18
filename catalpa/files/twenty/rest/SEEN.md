# The rest of Busch's Table V: what I have seen before any sum or fit of the eighteen stars

Written 12:41 UTC, 16 Dec 2026. The draft sheet (fingerprint 118308c460db57cb, 12:10:50Z) was written before any of
these pages was typed; its own list of what I knew then stands. Since then:

- THE TYPING: his pp. 14 to 39 of the tables (PDF 50 to 75), each page by two fresh readers who wrote their replies into
  their desks; I saw one line from each ("DONE", a count). 1,204 lines; the two typings differ in three cells.
- THE GATHERING's prints (`type/compare.out`): the headings of the eighteen stars with their P; the lines that do not obey
  their own arithmetic, with their figures (some sixty); the FORM of each star's last column; three cells looked at on
  the scan to decide them (a precession of alpha Cassiopeiae in 1747, one of tau Persei in 1739, a lunar nutation of
  gamma Persei in 1729) and two specks decided unseen; his seven corrections that fall on these pages, applied.
- THE FORMS. Four, not two: seconds plus sum; seconds less sum; SUM LESS SECONDS (lines on the other side of the mark
  of a star whose column is the polar distance's: lambda and alpha Cassiopeiae, tau and alpha Persei, delta Aurigae);
  MINUS SECONDS LESS SUM (the same for delta Persei, whose column grows northward). So he handles a star that crosses
  its mark rightly within each sense. The sense is the polar distance's for thirteen stars and the reading's
  (northward) for FOUR: gamma Persei, delta Persei, 18 Camelopardi, and BETA URSAE MAJORIS, which Auwers's sentence
  does not name. So line T3 as first written (no northward star beyond his three) FAILS at the gathering; whether
  beta Ursae Majoris's sums have the sign turned is for the run.
- The count: with the first study's five stars 1,953 lines in all (Auwers: 2165 observations less 214 left out).
- The stars' names, their places in the catalogue and their lines in his table of sums (names only).
- The self-checks of `src/rest.py` on made-up books (`out/check.out`).
- From the checker's report 102 (read for the second Wanstead sheet): the five Ursa Major rows of Auwers's table are
  beta, psi, gamma, epsilon, zeta; so Auwers has +0.435 for BETA Ursae Majoris where Busch has -0.229 (departures from
  20.4451): a difference of the kind his turned stars show, which I noticed only now.
- NO SUM AND NO FIT of the eighteen stars; no joint fit of anything.

## Since amendment 1 (13:05 UTC): what the checker's report 104 told me, and what I ran

- By the sky (each star's place for 1730 against its heading; the checker read no line of the eighteen): 21 headings
  fit to 2.0 seconds. TWO ARE WRONG AGAINST THE SKY: xi Draconis ("33 0' + 133" fits only as 33 5' - 133") and delta
  Persei ("+ 7" fits as - 7): both are northward stars written as polar distances.
- The other-side forms fall where the sky has a star cross its mark: lambda Cassiopeiae 5 lines, alpha Cassiopeiae
  25, tau Persei 12, alpha Persei 3, delta Persei 15, delta Aurigae 20.
- Zeta Ursae Majoris's fifteen lines "of no form" are seconds plus 300 plus sum: the star read from the next
  division; their last column is right as printed. Alpha Cassiopeiae's one "seconds less sum" line is a sum printed
  -0.03 for +0.03.
- His method A on the FIVE stars in hand stands 0.008 from his printed equations added (the checker's fit).
- The checker's made-up worlds on the real stars' places: C's plain range 0.042 for B's 0.039; the terms the five
  stars showed (a common yearly term, one by the degree) pull B by -0.18 and -0.08 and C not at all; a term by the
  hour of the passage, half a second: B -0.59, C -0.65; T8 holds in all its worlds made with today's constant and
  those terms; T9 in none of 48 without the term and in all 24 with it; the years-drawn-again range a quarter short
  in one kind of world.
- His printed equations with the eight stars turned: 20.079 and 9.308 (the checker's arithmetic).
- His aberration column for three far stars of the first study: 0.9819, 0.9845, 0.9842 of today's.
- THE GUARDS TRIED ON THE FIVE STARS IN HAND (`out/guardtest.out`): slopes -0.989 (gamma Draconis), +0.980, +1.047,
  +0.998, +0.962; by the sky +82, -149, -80, -88, -134 seconds; his constant over mine +0.980, +1.043, +1.016,
  +0.650, +1.020.
- The self-checks of the amended program (`out/check.out`), on made-up books only.
- STILL NO SUM AND NO FIT of the eighteen stars; no joint fit of the 23.
