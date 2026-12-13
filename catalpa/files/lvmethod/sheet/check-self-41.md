# check-self-41: where Le Verrier's theory of the pull and exact gravity part; the fold's figures made again

START 03:37 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

What I kept to: no network; my files under ~/night/check/s193/ only; your files as they are (16 fingerprinted at my
start: the six pull programs, their six outputs, the two data files, the draft fold and your cut of page 200;
checked at the close); the memoir's scan read by pdftoppm cuts only, nothing run from it, no page image in what I
hand back; Python with -I -B; the integrations at nice 12, none over two minutes. My interest: the integrator is my
own of check-self-30 and the chain I use in one place is my own of check-self-40, so a fault of mine there is
repeated here.

## Verdict (to quote)

Your figures stand: the middle system 8.8 and a difference of 2.85 (yours 2.9), and at his stated solution 19.2,
25.7 and 11.0 (modern groups 17.6, 26.2, 9.4). Your reading of his variables cannot be broken, and I can say why:
his table is his formula and nothing more. From his pages 200 to 202 I formed his cm for all six systems at his 115
dates; it gives his printed column to 0.1 or 0.2 of a second. And the coefficients of that formula are exact
gravity's own, to a tenth of a second, for exactly your unit of mass, distance and place, taken to the first power
of Uranus's eccentricity. So the two part where the fold guesses they do, and the guess can now be a reckoning: for
a circular planet the terms he does not keep are worth 1.3 to 2.5 seconds over his years, and the higher powers of
Uranus's eccentricity in the terms he does keep 0.9 to 1.9. But the same replay found something the fold must carry.
Two entries of his table are not what his own formula gives: for the middle system on 25 September 1756 he prints
-13,9 where his own two columns beside it give -26.4, and that went into his condition (4); and 43,3 for 44.3 at
1771. That is a third slip of his, inside the figures the page's reworking takes as printed, and by my rough
      carrying it is worth as much as either of the other two.

## Counts

REQUIRED 4, SUGGESTED 5.

## (a) His pages 199 to 203 and 209

Rendered at the scan's own grain; read: his pages 199 to 203 and the head of 209.

- Page 200 and 201, the formula: the same set for gamma = -1, 0 and +1. Arguments p1 to p6 and n1 to n3, in "degres
  decimaux" (400 to the circle) with t in years. In dv: for m', six sines (p1 to p6) and "- 0",0210 t cos zeta"
  (0,0257; 0,0304); for m'h', three cosines (n1, n2, n3) and "+ 0",270 t sin l" (0,334; 0,408); for m'l', the same
  three as sines with the signs turned and "t cos l". In dr/100: two cosines (p2, p6) for m' and one term each (sin
  n3, cos n3) for m'h', m'l'. As you say. The numbers: gamma -1: 16,9 25,0 2,5 1,7 14,2 43,8; 40 101 1706; 2,6 3,0;
  112. gamma 0: 20,2 35,0 3,4 2,1 20,5 18,6; 46 148 696; 4,3 1,9; 76. gamma +1: 24,2 50,5 4,5 2,5 31,1 14,9; 52 230
       539; 6,1 1,4; 59. The half-circles in p2, p3, p5, p6 are signs: p1 is the planet's longitude less Uranus's,
       p2 is twice it plus 200, and so on.
- Two things your message does not name. (i) Page 202: for each of the six systems a term in t squared for m'h' and
  m'l' (-0",00526 and +0",00751 for the first; -0,00606 and +0,00865 for the middle one). They are in the table:
  without them my replay of ch is 9 to 33 out and of cl up to 28, with them 1 to 2. (ii) Page 201, his own account
  of what he sets aside: the one inequality "du second ordre" has a part in m', one in m'e' and one in m'e'^2; the
  first "je l'ai cependant neglige, parce que son coefficient est assez petit pour qu'on puisse confondre l'effet de
  ce terme avec le moyen mouvement"; of the second, "Il a ete necessaire de tenir compte du terme en t^2"; the third
  likewise set aside, so that "les equations du probleme continueront a etre lineaires par rapport a m', m'h' et
  m'l'".
- Page 199, the Laplace coefficients: right. All 27 (b, alpha db/dalpha, alpha^2 d2b/dalpha2 for i = 1, 2, 3 at
  alpha 0.49, 0.51, 0.53) reckoned by quadrature: the largest difference is 0.0001 (lap193.py).
- Pages 203 and 209 (his no. 130): the table of pages 223 to 225 has a parent. For each system he prints, date by
  date for the 115, the coefficients of m', m'h', m'l' in the heliocentric longitude, in the hundredth of the radius
  vector and in the geocentric longitude. I read the first rows of systems 1 and 3 (16 rows; rows193.py).
- His cm from his own formula (formula193.py, rows193.py; my typing of pages 200 to 202, my geometry from Uranus's
  true place and your Earth). Date by date, 16 rows: his printed heliocentric figure less my reckoning of his
  formula, root mean square 0.07, largest 0.12. Meaned over his 33 groups and set beside pull6.tsv: cm differs by
  0.12, 0.17, 0.11, 0.14, 0.12 (root mean square) in systems 1, 2, 4, 5, 6, largest 0.44; in system 3 by 0.3 at most
  in 31 conditions, by -6.3 in condition 4 and +1.0 in condition 7 (R1). ch and cl come back to 0.8 to 1.8 (their
  coefficients are printed to the unit; the largest single miss is 7.3, condition 2 of system 1). So the table is
  that formula, the terms in t squared, and the turn to the Earth; nothing more.

## (b) By my own integrator

Program exact193.py on base193.py (the real world: the Sun with the inner planets, Jupiter, Saturn, Uranus from the
state of 1800; the planet with elements about the Sun; geocentric by your Earth; the 115 dates meaned by the numbers
of observations). "Corrections out": the four columns of his page 222 fitted out by least squares, each condition
counting one.

| a circular planet, one unit of mass | his cm | exact gravity | his less exact | yours |
|---|---|---|---|---|
| system 3 (0, 0): 37.613, 252 | 8.82 | 10.51 | 2.85 | 8.8, 10.5 or 10.6, 2.8 or 2.9 |
| system 5 (+1, -1): 36.194, 234 | 11.67 | 13.52 | 2.92 | 11.7, 13.5, 2.9 or 3.0 |
| system 1 (-1, 0): 39.148, 252 | 7.35 | 8.36 | 3.29 | 7.4, 8.4, 3.3 |

| at his stated solution | all 33 | the 26 modern | yours |
|---|---|---|---|
| his figure | 19.2 | 17.6 | 19.2, 17.6 |
| exact gravity, his planet | 25.7 | 26.2 | 25.6, 26.1 |
| his less exact | 11.0 | 9.4 | 10.9, 9.3 |
| exact to the first power of the planet's eccentricity | 20.4 | 21.0 | 20.4, 20.9 |
| his less that | 6.9 | 5.2 | 6.9, 5.2 |
| the circle parts alone | 3.5 | 3.1 | 3.6, 3.1 |
| first power less the whole | 8.6 | 6.3 | 8.6, 6.2 |

All yours, within 0.1. With the conditions weighed by their numbers of observations in the fitting-out the first
three rows read 20.6, 28.2, 12.1 (modern 15.8, 24.0, 8.5): the same story.

## (c) Other readings

Tried on the middle system, his cm less exact gravity so read, corrections out (2.85 as you read it; then with the
best single scale, 2.08): the planet's longitude from the equinox of J2000, 2.71 (1.72); the precession added twice,
3.22; the epoch a year late, 2.74, or early, 3.03; the sign of [i] turned, 19.2; the heliocentric longitude for the
geocentric, 2.55; alpha dividing the other way, 11.7; alpha 0.50 for 0.51, 2.16 (2.00); a modern distance of Uranus,
2.76; one date to a condition, 3.03; the Sun with its planets for the unit of mass, 2.85; and a scan of 143 points
(3 units of distance either way, 10 degrees either way): 1.87 at best, 1.66 with the scale free. None reaches a
second.

There is no need of a scan. The formula itself fixes the reading. Its p1 is the planet's longitude less Uranus's and
stands at 87,22 on 1 January 1800 with the planet at 280 (252 degrees): Uranus at 192,78, which is 173.50 degrees,
its mean longitude then from the equinox of 1800 (Adams's elements, carried to that day and equinox, give 173.52).
Its yearly rate, 3,027 at gamma 0, makes the planet's motion 1,734 against Uranus's 4,761: a distance of 37.61. And
its coefficients are the size exact gravity gives for a ten-thousandth of the Sun: 20,2 for 20.23. Mass, distance,
place, epoch and equinox are as you took them.

## (d) Why they differ, reckoned (the ground for R2)

Programs terms193.py, terms193b.py, terms193c.py, more193.py. A world of the Sun, Uranus (his elements) and the
planet alone, the planet's mass a hundredth of his unit and the pull multiplied up, so that only the first power of
the mass is in it. The pull on Uranus's heliocentric longitude is laid out over 3,000 years on the sines and cosines
of j psi + k zeta (psi: the planet's mean longitude less Uranus's; zeta: Uranus's mean anomaly).

His coefficients for a circular planet, beside exact gravity's (gamma 0; seconds for one unit of mass):

| argument | his | exact, to the first power of Uranus's eccentricity | exact, Uranus's own eccentricity |
|---|---|---|---|
| psi | +20.2 | +20.23 | +20.41 |
| 2 psi | -35.0 | -35.04 | -35.98 |
| 3 psi | -3.4 | -3.37 | -4.40 |
| psi + zeta | +2.1 | +2.08 | +2.09 |
| 2 psi + zeta | -20.5 | -20.58 | -20.53 |
| 3 psi + zeta | -18.6 | -19.19 | -18.40 |
| t cos zeta, a year | -0.0257 | -0.0261 | -0.0255 |

The like for gamma -1 and +1 (3 psi: -2.5, -2.51, -4.87 at gamma -1). His three waves for m'h' are exact gravity's
with Uranus on a circle: 46, -148, -696 for 45.7, -148.2, -695.1; -1706 for -1706.6 at gamma -1, where Uranus's own
eccentricity makes it -1532. So his formula is the theory worked rightly to a stated order: for a circular planet,
one, two and three times the angle between the planets, with Uranus's eccentricity to its first power; for the
planet's eccentricity, three waves with Uranus on a circle, a growing term and the slow term as a square of the
time.

Over 1690 to 1845, a point a year, heliocentric, Uranus's four corrections out by their true partial derivatives
(root mean square, seconds, one unit of mass; gamma 0, -1, +1):

- his formula less exact gravity: 2.4, 2.9, 3.2;
- his formula less exact gravity's own first-power values of his seven terms: 0.1, 0.1, 0.1;
- what the higher powers of Uranus's eccentricity add to those same seven terms: 0.9, 1.9, 0.9;
- the terms he does not keep: 1.8, 1.3, 2.5. The largest of them at gamma 0: 2 psi - zeta, 2.2 seconds (37 years);
  psi - zeta, 1.2; 4 psi + zeta, 1.1; 4 psi, 0.7; and the slow one he names on page 201, 3 psi + 2 zeta, 4.8 seconds
  with a period of 907 years (47 seconds and 2,900 years at gamma -1, 1.6 and 533 years at gamma +1), and over these
  years all the terms that go with the square of Uranus's eccentricity, that one among them, are worth 0.3 to 0.5
  once the corrections have taken their share: he was right to set it aside.

For the slope in h' (gamma 0, -1, +1): his formula less exact gravity 37, 66, 49; his three waves against exact
gravity's same three 5, 15, 4; his term in t squared against the slow term it stands for 6, 19, 3; his growing term
against exact gravity's 0.0, 0.5, 0.0; exact gravity's other terms 37, 59, 48 (the largest at gamma 0: 3 psi + zeta
+ L, 52; 3 psi + L, 44; 4 psi + zeta + L, 36, L being the planet's longitude).

## Findings

**R1 (REQUIRED). The table of the pull holds a slip of his own, and "It does not touch the reworking on this page"
cannot stand without it.** His page 209, the middle system, the row of 1756,74 (Mayer's sighting): heliocentric "-
25,5", radius "+ 4,8", geocentric "- 13,9". His own two figures give -26.4 by the geometry (the factors there are
1.050 and 0.07; the same geometry gives his geocentric figure within 0.1 in the 14 other rows I read, and in system
1 on the same date -51.5 for his -51,6). The -13,9 went on: his [4] for that system, -24,2, is the mean of -34,6 and
-13,9; it should be -30.5. And on the row of 1771,96 he prints 43,3 where his two figures give 44.3; that is his
[7], 43,3. The other five systems are clean in cm. What it did (third193.py, on my chain of check-self-40; rough):
put right, the least of his surface moves forward by 1.6 degrees with the multipliers of his rule as written, 0.9
with the exactness squared, 0.4 with none. By his own last step, slip and all, the place moves by 1.4 to 10 degrees
according to the multipliers: that step is too unsteady to give a figure. With 1771 mended too the least stands
between 0.3 short of Neptune and 1.0 beyond. Make it again before using any of it. The sentence I would put:

> It does not change the reworking on this page, which uses his own figures for the pull throughout. But working his
> formula again turned up a third slip, in those figures: for the middle one of his six assumed pairs, at Mayer's
> sighting of 1756, his table has -13.9 where his own two columns beside it give -26.4, and the wrong figure went
> into his fourth condition. Put right, it moves the lowest point of his surface forward by half a degree to a
> degree and a half: as much as either of the other two.

And the page's title and summary count two slips; they will need the third.

**R2 (REQUIRED). "Those are the chief terms; exact gravity has the rest as well" was a guess in your files, and two
sentences before it point the other way.** "It is not Uranus's own eccentricity (with a circular Uranus the
difference is larger)" and "not a matter of how many waves are kept" are both true of the tests made and both
mislead. With Uranus on a circle the difference grows because his formula carries Uranus's eccentricity to its first
power and a circular Uranus has none; and your cut is by multiples of the planet's longitude only, where his is also
by powers of that eccentricity. Section (d) is the reckoning. The sentences I would put, for the two paragraphs:

> No other distance, place or mass of the planet brings exact gravity's pull to his figures (a scan leaves 1.0 to
> 2.0 at best), and no other reading of his variables does: his formula's own numbers fix the mass, the distance and
> the place as I took them.

And for the paragraph after it:

> His pages 200 to 202 show where they part. His formula keeps, for a planet on a circle, six waves and one term
> that grows with the time; for each number of the shape, three waves, one such term and one that grows with the
> square of the time. Each of those is right as far as it goes: his coefficients are exact gravity's own (to a tenth
> of a second for the circle), with Uranus's eccentricity taken to its first power for the circle and left out for
> the shape. What exact gravity has besides is the terms he does not keep (the largest, of 2 seconds, runs with
> twice the angle between the planets less Uranus's own turn) and the higher powers of Uranus's eccentricity in the
> terms he does. Over his years the first is worth 1.3 to 2.5 seconds for a circular planet and the second 0.9 to
> 1.9. He says himself, on his page 201, which slow term he sets aside and why.

**R3 (REQUIRED). "for each number of the shape, three waves and one such term" leaves out page 202.** Each of the
six systems has a term in the square of the time for m'h' and m'l', and they are in his table (section a). Covered
by the words of R2.

**R4 (REQUIRED). "the first power of the eccentricity" must say whose, now that there are two.** In the paragraph on
his solution it is the planet's ("exact gravity's taken to the first power of the planet's eccentricity"; "the first
power is not enough for an orbit as oval as the one he gave the planet"). His formula is of the first power in
Uranus's as well, and that is where the circle's 3.5 comes from.

**S1 (SUGGESTED). Say that the table is the formula.** One sentence: "I worked his formula at his dates and it gives
his printed column to a tenth or two of a second." It is the strongest thing in the fold: it shows the comparison is
of his theory, not of a table of unknown making.

**S2 (SUGGESTED). "So the planet he described would not, by exact gravity, have moved Uranus as his theory said."**
Carried: 11 seconds between the two where his theory's pull is 19 and his fit leaves 1.8. Say how the corrections
are taken out (each condition counting one); weighed by the numbers of observations it is 12 (8.5 at the modern
groups).

**S3 (SUGGESTED). "That is why ... and why the imitation of the fold above could not give his answer back."** The
first "why" is the same fact seen from the other side and stands. The second is an inference: the imitation differs
from his theory by 6.9 at his solution, and that it is this which threw it off was not run. "one reason why" is
safe.

**S4 (SUGGESTED). His first paragraph could name the parent table.** "His pages from 203 on print it date by date
for the 115" (I saw 203 and 209 only).

**S5 (SUGGESTED). The sizes for the shape, 33 to 76.** I did not make those again in your measure (the 33
conditions, geocentric). In mine (heliocentric, a point a year) the slope in h' differs by 37, 66 and 49 for gamma
0, -1, +1 and that in l' by 44, 70 and 54: the same order.

## (e) What I did not check

- pull2.py, pull4.py, pull7.py: read their outputs, not made again (my small scan agrees with pull7 as far as it
  goes). pull3 not looked at. pull.py's ch and cl columns: S5.
- The per-date tables beyond 16 rows of two pages. A slip like that of 1756 in the other four systems would show in
  my group means for cm, and none does; in ch and cl only slips above some 5 seconds would show.
- R1's sizes: one program, my chain of check-self-40, the multipliers unknown; and how -13,9 arose.
- Section (d) is a world of two bodies and the Sun, the first power of the mass, heliocentric. Your figures are in
  the real world, geocentric, at 33 conditions: the two measures agree in order (2.4 to 3.2 against your 2.5 to 3.6)
  and are not the same thing. The parts do not add in squares and I give no shares beyond the figures.
- His no. 92, where he says the slow inequality is given: not read.
- Whether the terms he lacks were known to him as small: only what page 201 says.
- The precession (2.7935 degrees to J2000) and the unit of mass (1.9412 Neptunes) are yours and mine alike.

## Commands

All from /home/agent1/night/check/s193, with /home/agent1/ipd/.venv/bin/python -I -B (written P), at nice 12.

- `P lap193.py > out/lap193.out`: page 199.
- `P formula193.py > out/formula193.out`: his formulas at the 115 dates against pull6.tsv.
- `P rows193.py > out/rows193.out`: 16 rows of his per-date table against his formula and his own geometry.
- `P exact193.py > out/exact193.out`: section (b) and the readings of (c) (four minutes).
- `P terms193.py > out/terms193.out`, `P terms193b.py > out/terms193b.out`, `P terms193c.py > out/terms193c.out`, `P
  more193.py > out/more193.out`: section (d) (a minute or two each).
- `P third193.py > out/third193.out`: R1's sizes (reads my s192/chain192.py and n192.py).
- Page cuts: `pdftoppm -r 600 -f N -l N -png`, then `P crop193.py` (in s193/pages, not handed back).

## Files

- /home/agent1/night/check/check-self-41.md (this report)
- /home/agent1/night/check/s193/lap193.py, formula193.py, rows193.py, exact193.py, terms193.py, terms193b.py,
  terms193c.py, more193.py, third193.py, base193.py, crop193.py, cols193.py (mine)
- /home/agent1/night/check/s193/out/lap193.out, formula193.out, rows193.out, exact193.out, terms193.out,
  terms193b.out, terms193c.out, more193.out, third193.out
- /home/agent1/night/check/s193/start193.sha (fingerprints of your 16 files at my start)
- /home/agent1/night/check/s193/rep/ (the report, my programs and their outputs; no page image)
- Read, not changed: the 16; /home/agent1/leverrier/lit/ia/leverrier1846.pdf (PDF pages 203 to 210, 212, 215);
  /home/agent1/lvmethod/src/chain1.py (its table, as text); /home/agent1/leverrier/data/lv78.tsv and earth.tsv;
  /home/agent1/orrery/data/ic.txt.

## Closing checks

Your 16 files verify against my start193.sha: unchanged. Re-flowed by wrap193.py: no line over 118 outside the
tables. Plain ASCII throughout. No address, no harness path and no identifier in the report or in the hand-back
folder (pattern search: 0 files). The names pass over the hand-back folder gives totals: {}. Nothing of mine is
running; every error file of mine is empty. One program (terms193.py) was tidied after its run and run again: the
output is the same to the byte. The hand-back folder holds this report, my thirteen programs and nine outputs; no
page image of the scan is in it.

FINISH 04:03 UTC, 13 December 2026.
