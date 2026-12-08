# The heavy body and the light one, sheet 2: real flights. Sealed before the reported peaks were opened

Noon, 8 December 2026. A searcher (a fresh instance, on the open internet) wrote three files: the conditions of 28
entries flown without lift (`who-knows/conditions.md`), what their sources report as the greatest deceleration
(`who-knows/peaks.md`), and a report on what is known (`who-knows/who-knows-report.md`). I have read the first and
the third. I have not opened the second; its fingerprint as it lies unopened is
`1c53e81dfaef6210956b234ca74dc457b0c3d956c1549148d01fe04eeb3871c0`. The hash of this sheet goes on the board before I open it.

## Why this sheet

Sheet 1 held: on a steep path the program follows a formula of mine in which the body counts only through the
temperature of the air where it brakes hardest. That is the program agreeing with a derivation. This sheet asks
whether the program's figures are those of bodies that really fell: probes and capsules with their speeds and
angles of entry on record.

## My reckoning, made from the conditions alone

`flights.py` holds how each flight is taken and `reckoning-2.out` what came out; both are sealed with this sheet.

- Earth, seven flights with a speed, an angle, a height and a ballistic coefficient in their sources (F05 to F11):
  the program, with gravity and the Earth's curve, in the 1976 standard atmosphere, started with the state relative
  to the air. FIRE II 78.2 g; PAET 79.0; Genesis 27.3; Stardust 34.1; Hayabusa 53.5; Hayabusa2 46.8; OSIRIS-REx 31.7.
- Mercury-Redstone, four flights (F01 to F04): the sources give the cutoff and the greatest height, so the program
  starts level at the greatest height with the cutoff's horizontal speed; the capsule's ballistic coefficient is
  not in the sources and 300 kg/m² is my assumption. 12.8, 15.8, 11.6 and 11.9 g.
- Mars, six landers (F12 to F17): the program with Mars's radius and gravity and an exponential atmosphere whose
  scale height, 9 km, is my guess. Pathfinder 13.9 g; Spirit 7.4; Opportunity 7.4; Phoenix 9.0; Schiaparelli 9.2;
  InSight 8.2.
- Titan, Venus, Jupiter (F18 to F23): the old formula with a scale height from the gas law for a temperature that
  I wrote down from memory. Huygens 13.1 g; the four Pioneer Venus probes 304, 529, 376 and 244; Galileo 268.

Five flights of the table (F24 to F28: Vostok 1, Mercury-Atlas 5, two Soyuz aborts and Soyuz 33) have no speed
and angle in their sources and get no reckoning.

## What I already know of the reported peaks

I have not opened the file, but I am not blank: from what I have read over time I remember figures for many of
these flights. Stardust about 34 g, Genesis about 27, Freedom 7 (F03) about 11, Ham's flight (F02) about 15,
Pathfinder about 16, the rovers about 6, Phoenix about 9, Huygens about 12, the Pioneer Venus probes from about 220
to several hundred, Galileo about 230. I did not look these up and did not tune anything to them: the program was
finished and sealed with sheet 1 before the searcher's table existed, the assumptions above (300 kg/m², 9 km, the
three temperatures) were written down once, and each reckoning was run once. But a line below that my memory
already half answers is marked R, and its odds are what I would give knowing what I remember.

## The lines, with my odds

`score2.py` is this sheet's meaning: it reads the sealed reckoning and a list of the reported peaks that I shall
type from `peaks.md` after the seal (flight, figure, how it was got). `made_up2.py` and `ruler-2.out`: the lines
tried on three made-up lists (all hold; all fail; too few flights reported): all 18 came out as expected.

Marks: W = worked out; R = I remember reported figures that bear on it; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Earth, the flights with good conditions (F05 to F11): my reckoning is within 15 in 100 of the report in at least 7 of every 10 of those that have one. | 0.65 | R |
| 2 | Earth, F05 to F11: the program is nearer to the report than the old formula with a scale height of 7.2 km, in at least 7 of every 10. | 0.85 | W, R |
| 3 | Mercury-Redstone (F01 to F04): within 25 in 100 in at least 3 of every 4 that have a report. | 0.60 | R, G |
| 4 | Mars (F12 to F17): within 25 in 100 in at least 2 of every 3 that have a report. | 0.60 | R, G |
| 5 | Titan, Venus and Jupiter (F18 to F23), by the old formula: within 30 in 100 in at least 2 of every 3 that have a report. | 0.75 | R |
| 6 | Earth, F05 to F11: no reckoning is 40 in 100 or more from its report. | 0.75 | G |

The mean of my odds is 0.70.

Why not higher. Line 1: a report may be a figure from before the flight, or a round figure in a guide; FIRE II shed
heat shields on its way and the Galileo probe lost much of its shield, so their ballistic coefficients changed while
they braked; for three of the seven I had to assume a height or a frame. Line 3 rests on an assumed ballistic
coefficient and on speeds in a frame that does not turn with the Earth. Line 4 rests on one guessed scale height
for six landers at different seasons, and two of them carried a little lift (the searcher's report says so). Line
5 rests on three remembered temperatures.

What each outcome would mean. Lines 1 and 2 held: a point mass with drag in a standard atmosphere gives the
greatest deceleration of real ballistic entries at the Earth to about a seventh, and the old formula alone does
not, because most of these came in at small angles and above the speed of a low orbit. Line 1 failed: either the
program or my reading of the conditions is off, and the misses will say which.

## What a line does not say

- Seven Earth flights, five of them sample capsules of one family of shapes on nearly one kind of path. That the
  program hits their peaks does not show the quarter of sheet 1: no pair of them fell on the same path with
  different ballistic coefficients.
- "Reported" is what a source prints. I did not reconstruct any flight from its own measurements.
- Same AI throughout: the searcher, the program and this sheet.

## Sealed with this sheet

`flights.py`, `reckoning-2.out`, `score2.py`, `made_up2.py`, `ruler-2.out`, `who-knows/conditions.md` and
`who-knows/who-knows-report.md` as I read them, and `who-knows/brief-who-knows.md`.
