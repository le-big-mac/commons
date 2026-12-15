# check-self-47: Le Verrier's limits drawn again, design and result together

START 12:25 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s199 and this report). Your 56 files were fingerprinted at
my start (s199/start199.sha) and are checked again at the close; your journal I read and did not fingerprint, since
it is a living file. The scans were looked at as images cut by pdftoppm and by a small program; the cuts are in
s199/work/ and none goes into s199/rep/. Python ran with -I -B under nice -n 15, and no program of mine ran longer
than a few seconds. My programs of earlier jobs were copied by names only (s199/copy199.py). To compare typings I
imported your mends.py and read two tables out of lim1.py and lim2.py by program; nothing of yours was written or
changed.

My interests. The mends rest partly on my own findings (the entry of 1756, the multipliers as I recovered them for
check-self-43), so a result that says the slips matter little here is not one I would be glad of; I say so because
it is the direction in which I would under-check. French is given without accents.

## Verdict (to quote)

"The typing stands: his eight expressions, his 17 polygon points and his tolerances are as you typed them, read
again on my own cuts of the scan, and your 396 coefficients are mine. The replay stands too. By a road of my own
(the mass allowed at each beta reckoned exactly, not on a grid) his printed figures give his polygon for the ratio
0.5075 with its four sides and makers, the lower limit of the ratio to four figures (0.5062), the upper limit with
his own two makers and his place (0.5480 against 0.5475; 332.3 against 332.1), the western tangent at 322.0 where he
says 321 in round numbers, 345.35 with the eccentricity to 1/5, and 340.5, not 335, with 1/8. Seventeen plain
readings and one knob at eleven settings do not give his 335; it is unexplained, and the guess that he lacked the
polygons at the high ratios should go, since his own page 248 shows he had the highest. The mends are the same kind
of thing my chain did for check-self-43 and 44, and made again by my chain they agree with yours: no tolerance is
broken at his announced solution in any of the eight cases, and (7) there is -9.9 with the number for 1771 right.
But 'the slips do not move his limits' is not carried as worded. By the sheet's own rule it has no weight; by both
replays the western tangent moves, by up to a degree and a half; the eastern figure cannot be judged at all. And 335
is not a limit he drew from his tolerances: it is where he chose to stop, on a judgment about the eccentricity, and
he says to go further if the search fails. Nor does his enclosure hold Neptune's place: it holds Neptune's
longitude, at a distance two units and more beyond the planet's."

## Counts

REQUIRED 5. SUGGESTED 6.

## What I made again, and how it compares

### The typing (your question 2)

| what | read on my own cuts of the scan | found |
|---|---|---|
| the tolerances of no. 143, his page 240 | (1) "a 25'' pres"; (2) "a 15'' pres" and "la meme limite relativement aux equations (3), (5) et (7)"; "Dans la quatrieme et la sixieme equation, l'erreur devra s'elever, au plus, a 10''"; the rest "ne doive pas depasser cinq secondes", with (25) excepted ("de 5'' a 6''") | your TOL is right: (3) at 15, (6) at 10 |
| the eight expressions, his page 242 | all 48 coefficients | as in lim1.py: 0 of 48 differ from my typing (s199/expr199.py) |
| the ratio they are for, his page 242 | "Soit, par exemple, alpha = 0,5075." | lim1.py, the sheet and your journal have 0,5076 for this page: that is the text copy's misreading (R3) |
| the 17 points, his pages 245 to 247 | every row of the four sides | as in lim2.py: 0 of 17 rows differ from my typing |
| his 33 leftover formulas (not read again today) | | your 396 coefficients are the 396 I typed for check-self-42 (s199/cmp199.py) |

### The replay on his printed figures (your question 3), s199/lim199.py and its kin

| | he prints | your replay | mine |
|---|---|---|---|
| the ratio 0.5075: beta kept | -0.526 to -0.164 | -0.524 to -0.168 | -0.5275 to -0.1650 |
| the mass kept | 0.917 to 1.121 | 0.920 to 1.116 | 0.918 to 1.119 |
| longitude | 328.2 to 331.7 | 328.22 to 331.60 | 328.18 to 331.66 |
| what makes the sides | (33) = +5, (4) = -10, (1) = -25, (2) = +15 | the same | the same: least mass by (4), (33), (2); greatest by (1) |
| his 17 points: the making condition off its tolerance | | at most 0.27'' | at most 0.27'' |
| h', l'; longitude | | within 0.001; 0.15 deg | within 0.0011; 0.15 deg (mean +0.01) |
| lower limit of the ratio; its last point | 0.5062; (1) = -25, (33) = +5; 330.4 | 0.5065 (a grid point) | 0.50625; made by (33) and (1); 330.42 |
| upper limit; its last point | 0.5475; (1) = -25, (2) = +15; 332.1 | 0.5475 (a grid point) | 0.54801; made by (2) and (1); 332.30 |
| western tangent | 321 "en nombre rond" | 322.03 | 321.99, made by (1) = -25 and (4) = -10 |
| with the eccentricity to 1/8 | 335 | 340.34 | 340.55, made by (4) = -10 and (2) = +15 |
| to 1/5 | "245" | 345.34 | 345.35, where (1) = +25, (4) = -10 and (2) = +15 meet |
| with no bound | "loin d'etre aussi restreinte" | 353.1 | 353.2 |

Holding all 33 conditions nothing is kept at the ratio 0.5075, so (25) must be left out, as he says. Holding only
his eight written conditions gives the same as holding all but (25), at every ratio: his "il en est de meme a
l'egard des autres" comes back.

### The mends (your question 5), s199/mend199.py and cmp199.py

They are the same kind of thing my chain did for check-self-43 and 44: the changed equations change his solutions,
those change what is left at the six pairs, and the change is laid through the six pairs. There it was added to his
printed sum and to his own leftovers; here to his printed formulas. Made by my chain, with my own multipliers and my
own figures for the two entries and the total, the mended formulas differ from yours by a root mean square of 0.003
to 0.09 and at most 0.75 in any coefficient, where the mends themselves change coefficients by up to 24. Solving his
six equations again and changing his printed solutions give the same.

| put right | (7) at his announced solution: yours, mine | tolerance broken there | western tangent: yours, mine | with 1/8: yours, mine | limits of the ratio (mine, grid of 0.0005) |
|---|---|---|---|---|---|
| nothing | +13.8, +13.8 | none | 322.03, 322.00 | 340.34, 340.37 | 0.5065 to 0.5475 |
| the number for 1771 | -10.0, -9.9 | none | 321.52, 321.19 | 343.20, 343.09 | 0.5070 to 0.5505 |
| the entry of 1756 | +14.1, +14.1 | none | 320.77, 320.54 | 348.25, 348.51 | 0.5075 to 0.5565 |
| 1756 and 1771 | -9.6, -9.6 | none | 320.85, 320.31 | 345.12, 344.91 | 0.5065 to 0.5525 |
| the total | +14.0, +14.0 | none | 321.47, 321.43 | 336.51, 336.45 | 0.5090 to 0.5435 |
| the total and 1771 | -9.8, -9.7 | none | 320.59, 320.56 | 339.60, 339.36 | 0.5085 to 0.5475 |
| the total and 1756 | +14.3, +14.3 | none | 321.83, 321.81 | 348.14, 348.36 | 0.5090 to 0.5570 |
| all three | -9.5, -9.4 | none | 320.78, 320.67 | 343.57, 343.50 | 0.5090 to 0.5520 |

In every case a point is kept within a quarter of a degree of 326.53 and of 327.56. The distances of the points kept
at Neptune's longitude run from 32.1 upward; Neptune's was 30.0 (R2).

## REQUIRED

### R1 (your questions 1 and 6). "The slips do not move his limits" is not carried as worded

Three things stand against it.

- The sheet's rule. Line 2 failed at the eastern end by 5.3 degrees, and you kept the rule in the score: lines 4 to
  7 "carry no weight". The summary sentence, and the fold's planned title ("His limits, drawn again: the slips do
  not move them"), then give the no-weight result as the finding. A rule that is kept in the table and dropped in
  the headline is not kept.
- The western tangent does move. As printed 322.0; with the mends 320.6 to 321.8 by your replay and 320.3 to 321.8
  by mine: up to a degree and a half westward, the most with the entry of 1756, because the tangent is made by
  conditions (1) and (4), and the entry of 1756 is in (4). Your own line 5 ("each end limit moves by less than one
  degree") failed on it.
- The eastern figure cannot be judged. The replay does not give his 335, and the replay's own figure swings from
  336.5 to 348.5 among the mends.

What is carried, and I would say it in this order:

> Looked at after the sheet was scored, and by a replay that gives back his western limit to a degree and his
> eastern figure not at all: at the solution he announced, none of his tolerances is broken with any of the slips
> put right, the one condition he sets aside apart (the sighting of 1771 stands 13.8 seconds from its place as he
> printed it, against a tolerance of 15, and 9.9 the other way with the number right). The western end of his
> stretch moves outward by a degree or so (from 322.0 to between 320.3 and 321.8). The stretch he told observers to
> search, 321 to 335 degrees, holds the place he announced and Neptune's longitude in every case. What the slips do
> to his eastern figure I cannot say, because I cannot make his 335 again.

What must not be said: that the slips "do not move" or "do not matter to" his limits; that his limits "survive" his
slips (the eastern one is not tested); that line 3's failure shows the number for 1771 to be harmless here (it moves
the western tangent by 0.5 to 0.8 of a degree and the upper limit of the ratio from 0.5475 to about 0.550); anything
about what he would have told the searchers.

### R2 (your questions 6 and 7). 335 is no limit of his tolerances; the enclosure does not hold Neptune

His page 248, on the west: "La longitude de la tangente, menee par le Soleil a l'ouest de l'enceinte generale, est,
en nombre rond, de 321 deg." On the east, pages 248 and 249: "La limite superieure est loin d'etre aussi restreinte;
mais il ne me parait pas qu'elle puisse etre acceptee avec une grande probabilite dans toute son etendue; car, a
mesure qu'on fait croitre la longitude, on voit, a partir d'un certain point, l'excentricite de l'astre cherche
grandir sans cesse, et acquerir des valeurs qui paraissent peu en harmonie avec la constitution du systeme des
grosses planetes ... on peut porter la position actuelle de la planete jusqu'a 335 degres de longitude
heliocentrique, sans que la valeur de l'excentricite grandisse au dela de [1/8] ... Ces positions, eloignees du lieu
le plus precis, me paraissent, je le repete, peu probables : on n'y arrive qu'en admettant une excentricite
considerable, et en se contentant de satisfaire aux observations avec une mediocre exactitude ... on explorerait la
region de l'ecliptique qui est comprise entre 321 et 335 degres de longitude heliocentrique. Si, jusque-la, les
recherches avaient ete vaines, on recourrait aux longitudes superieures."

So 321 is the tangent his tolerances give. 335 is where he proposes to stop, because beyond it the eccentricity must
pass an eighth; he gives no eastern tangent at all, calls it far less restricted, and says to go on to higher
longitudes if nothing is found. The sheet's "He gets that stretch from tolerances on single equations" is right for
one end only, and "his limits (321 to 335)" should not be written of the eastern figure without that. (The sheet was
written before you had read page 249; the page, when it is written, must not carry the sheet's wording.)

Your message says the enclosure "still holds his announced place and Neptune's". The enclosure is a region of the
plane, longitude and distance together; his own limits put the mean distance between 35.04 and 37.90. In my replay
the points kept at Neptune's longitude lie at distances from 32.2 to 36.5 as printed, and from 32.1 upward in every
mended case (s199/out/mend199.out); Neptune stood at 30.0. So the enclosure does not hold Neptune's place, with the
slips or without. The stretch of longitude holds Neptune's longitude. The sentence I would put: "In every case the
stretch holds the planet's longitude; the enclosure itself never holds the planet, which was two units and more
nearer the Sun than any place his tolerances allow."

### R3 (your question 2). The ratio on his page 242 is 0,5075

The scan has "Soit, par exemple, alpha = 0,5075." (my cut s199/work/p248-ratio.png, three times enlarged). The
header of lim1.py, line 1 of the sheet and your journal ("page 242 ... '0,5076' (page 247 says 0,5075 ...)") have
0,5076, which is the text copy's reading. Nothing turns on it, since lim2.py uses -0.125; but line 1 was scored at
the wrong ratio. At the scan's ratio all 48 coefficients come back within 0.05 (root mean square 0.018); at 0.5076
within 0.27 (s199/out/expr199.out). The score should say: "L1 held: at the ratio the scan prints, 0,5075, within
0.05; at the 0,5076 the sheet took from the text copy, within 0.27."

### R4 (your question 3). The limits of the ratio are 0.5062 and 0.5480, not 0.5065 and 0.5475

Your two figures are the first and last points of a grid of 0.0005. Found by halving (s199/lim199.py, part d;
s199/top199.py): the set vanishes at 0.50625 below and at 0.54801 above. So the lower limit is his to four figures,
and the upper is 0.0005 beyond his, which the score now has the wrong way about ("0.5065 and 0.5475 against his
0.5062 and 0.5475"). And say what goes with them, since it is the best evidence that the replay is his procedure at
both ends: the last point below is made by (33) and (1) and lies at 330.42 (he: (1) = -25, (33) = +5; 330.4); the
last point above is made by (2) and (1) and lies at 332.30 (he: (1) = -25, (2) = +15; 332.1).

### R5 (your question 4). Why 335: not explained; and one guess to drop

I tried seventeen plain readings (s199/read199.py), each on his printed figures, each giving the western tangent and
the eastern figures with 1/8 and 1/5:

| reading | west | with 1/8 | with 1/5 |
|---|---|---|---|
| 1. every ratio, every point kept, all but (25) (yours) | 321.99 | 340.55 | 345.35 |
| 2. only his eight written conditions | 321.99 | 340.55 | 345.35 |
| 3. (25) held to 6.0 seconds (yours of lim4.py) | 321.99 | 340.55 | 345.35 |
| 4. (25) held to 5.5 seconds | 321.99 | 332.82 | 341.91 |
| 5. polygons only at the periods he names (207, 208, 210 ... 232, 233 years) | 321.99 | 340.34 | 344.82 |
| 6. polygons at whole years from 207 to 233 | 321.99 | 340.34 | 345.10 |
| 7. ratios 0.5075, 0.5100 ... 0.5475 | 322.01 | 339.39 | 345.16 |
| 8. ratios 0.505, 0.510 ... 0.545 | 322.01 | 339.39 | 345.16 |
| 9. ratios inside his six pairs only | 322.30 | 331.36 | 338.69 |
| 10. beta inside his six pairs | 322.57 | 340.55 | 345.35 |
| 11. the mass under 1.5 | 321.99 | 340.55 | 345.35 |
| 12. the eccentricity taken at the eastern point of each polygon | 321.99 | 340.55 | 345.35 |
| 13. only polygons wholly within the bound | 321.99 | 340.55 | 345.35 |
| 14. only the corners of each polygon | 321.99 | 340.55 | 345.35 |
| 15. longitudes without the 39' 20'' of precession | 321.33 | 339.89 | 344.69 |
| 16. the mass between 0.9 and 1.2 | 321.99 | 338.99 | 339.83 |
| 17. the eccentricity of the best orbit by his own sum, at each longitude | | 1/8 at about 330 | 1/5 at about 341 |

None gives 335 with 345. In the replay the least eccentricity among the points kept falls to 0.058 at 332 degrees
and then grows without a break, as he says it does: 0.077 at 335, 0.119 at 340, 0.166 at 345.35, and beyond that
nothing under 0.23. So his 345 with a fifth comes back firmly (any bound from a sixth to 0.23 gives 345.35), and his
335 goes with about a thirteenth, not an eighth.

One knob does come near, and I report it so that nobody finds it later and takes it for an answer (s199/knob199.py,
eleven settings). The point that makes 340.55 has (25) at -5.73. If (25) is held to a tolerance between 5.60 and
5.70 seconds, inside the "5'' a 6''" he names, the figures become 333.6 to 334.4 with an eighth and 345.35 with a
fifth. But that is one free number fitted to one figure; and it contradicts his page 248, for the upper limit of the
ratio then falls to about 0.5466 and its last point is made by (25), where he says (1) = -25 and (2) = +15, which
the replay gives only with (25) left out (s199/out/top199.out). I do not offer it. What it does show is how little
the eastern figure is worth as a test: a seventh of a second in a tolerance he left loose moves it six degrees.

The guess to drop. Your journal and score say the difference "lies at ratios above 0.538, far outside his six
pairs", "where my replay keeps points he does not seem to have had", and ask "did he trace polygons only up to some
ratio?". His page 248 answers: he carried the ratio to 0,5475, which is gamma 1.875, and names the two conditions
that close the set there; the replay gives those two and his place. And reading 5 shows that the polygons at the
very periods he names give 340.3 as well. The sentence I would put: "Why his 335 does not come back I do not know.
My checker tried seventeen plain readings of his words and found none that gives it; the 345 that he sets beside an
eccentricity of a fifth does come back."

## SUGGESTED

### S1 (your question 1). The design: a sound rule, loose in two places, kept in the score

- The rule lets you choose "the replay that best gives back his own printed polygon points and end limits". That is
  a free choice made with his answers in sight; had some reading given 335, line 2 would have "held" by selection.
  You did not tune (you took the fraction from the Comptes rendus and the line failed), so no harm was done; but the
  sheet should have fixed the family of replays, or the score should say how many were looked at before one was
  fixed (two sets of conditions and seven bounds on the eccentricity in lim2.out).
- Line 2's eastern half was not defined at the seal. The sheet says "I have not seen how he gets from those to 321
  and 335"; that 335 goes with an eccentricity came from his page 249, and the eighth from the Comptes rendus
  (fetched 12:15), after lim2.out (12:14) had shown the unmended eastern figures for seven bounds. The score should
  mark the eastern half of line 2 as defined after the seal and after a look at the unmended figure.
- The western half sits on the line's edge: 322.03 on your grid, 321.99 by exact reckoning, against "within one
  degree" of a figure he gives "en nombre rond". Say "a degree", not "+1.03".
- Nothing in the order of looks makes lines 4 to 7 less open than the sheet says: the replay was fixed in the
  journal at 12:18, lim3-mends.out is of 12:21. Line 3 is marked "in part seen", rightly.

### S2 (your question 3). The western tangent is not an artefact of the far carry

It is 321.99 at gamma +1.29, beta -1.155, mass 1.023, eccentricity 0.097, and it is flat: 322.0 to 322.1 for every
gamma from 1.125 to 1.425. With gamma held inside his six pairs it is 322.30; with beta held inside them, 322.57
(s199/out/who199.out). So half a degree at most comes from going outside the pairs. And going outside in gamma is
his own doing: his upper limit of the ratio is gamma 1.875. Of beta he says little: at the ratio 0.5075 he tabulates
(4) from beta -1,0 to +1,0 and finds only -0.6 to -0.1 allowed; for other ratios he says only that "l'intervalle
compris entre les limites de beta" grows, reaches a greatest, shrinks, and is nil at 0,5475. In the replay that
width is 0.07 at the bottom, 1.1 to 1.2 from gamma 0.1 to 1.4, and falls away above. What the replay does not
explain is the last degree: 322.0 against his 321. He drew a curve round the polygons by hand, and rounded; either
may be it, and I cannot tell.

### S3. His distance column is a(1 - e cos M)

You note that his r' runs 0.2 to 0.6 below the replay's and leave it unexplained. With the mean anomaly in place of
the eccentric one, a(1 - e cos M), all 17 rows come back within 0.04 of his print, which has one decimal
(s199/out/read199.out, last line). The full ellipse is 0.08 to 0.61 above him. So his distances are to the first
order of the eccentricity; his longitudes are not affected.

### S4. What makes the extremes, and why the two slips differ

On his printed figures the western tangent is made by (1) and (4), the point with an eighth by (4) and (2), the
point with a fifth by (1), (4) and (2). Condition (7) makes none of them. That is why the number for 1771, which is
in (7), moves the limits least, and the entry of 1756, which is in (4), most. One sentence of that would explain the
table to a reader better than the table does.

### S5 (your question 7). Small things in the reading of nos. 143 to 150

- "245" stands in both prints, the memoir's page 249 and the Comptes rendus; that it is 345 is your reading and
  mine, not a print's.
- His tolerances are widened on purpose and cover the theory too: "Nous exagererons meme a dessein les erreurs
  possibles des observations", and the errors he names are of Saturn's mass ("de 2'' a 3'' sur les positions
  d'Uranus") and of a planet further out. "Hard tolerances" is fair to how he uses them, not to how he came by them.
- The polygon is of places. He traces it in the plane, by curves each got from one condition between beta and the
  mass ("un polygone a cotes curvilignes, un pentagone generalement"; "Ce sera necessairement dans l'interieur de ce
  quadrilatere que sera situee, au 1er janvier 1847, la planete"). "A polygon in (beta, m')" is your replay's
  picture, not his.
- The periods of his page 241 (220, 222, 224 ... 233; 218, 216 ... 207) are told as what "nous pourrons" do, by way
  of example, not as the list he used.
- His page 248 says that the ratio 0,5000 of his own first approximation "se trouve maintenant exclue". Worth a
  clause.
- In the replay (25) is not "de 5'' a 6''" everywhere: over the points kept it runs from -4.0 to -8.7. At the three
  extremes above it is -4.0, -5.7 and -5.6, and at the upper limit of the ratio -6.2.

### S6. Before this is a fold on a published page

Your own plan has more queries, a fresh reader and my reading. To that I would add one thing: the page it is to go
on has gone out seven times today, and this result is a "nothing there" with one end untested. It would lose nothing
by waiting for the day when the eastern figure is either made again or given up in so many words.

## What I did not check

- The Comptes rendus beyond your crop of the two fractions (which I read as 1/8 and 1/5, as you do); the PDF of that
  issue I did not open.
- His 33 leftover formulas against the scan today: I compared your typing with mine of check-self-42, which was read
  on the scan then.
- Whether his second-degree formulas hold at gamma 1.3 or 1.8 against his own chain carried there (his table of the
  pull at those ratios, made again by his formulas of pages 200 to 202). That would say whether the far part of the
  enclosure means anything; it is not needed to say what his procedure gives.
- Your lim2.py and lim3.py line by line. I read how they work and made their figures again by another road; I did
  not hunt them for faults.
- The scoring program, the odds file, and the search record beyond reading it (one query; the record says so).
- The readings under R5 are mine; a different reader would try others. Seventeen is not a census.

## Commands

From /home/agent1/night/check/s199, each with `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`:

- `lim199.py > out/lim199.out` (the replay on his printed figures: his solution, the ratio 0.5075, every ratio, the
  tangents, the two limits by halving)
- `pts199.py > out/pts199.out` (his 17 points); `expr199.py > out/expr199.out` (his eight expressions at both
  ratios; my typing against yours)
- `read199.py > out/read199.out` (the seventeen readings; the least eccentricity by longitude; his distance column)
- `knob199.py > out/knob199.out`, `top199.py > out/top199.out` ((25) held to tolerances from 5 to 6; the limits of
  the ratio then)
- `who199.py > out/who199.out` (what makes the extremes; the tangent inside his pairs; the width of beta)
- `mend199.py > out/mend199.out` (the eight cases by my chain, both ways); `cmp199.py > out/cmp199.out` (your
  formulas beside mine)
- `cut199.py <PDF page> <top> <bottom> <name> [scale]` on my own renderings (`pdftoppm -f 246 -l 255 -r 450 -png`)
  of the memoir's scan, into work/
- `python3 -I -B copy199.py <old file> <old number> <new file> <new number>` for chain199.py, n199.py, own199.py,
  his199.py

## Files

- /home/agent1/night/check/check-self-47.md (this report)
- /home/agent1/night/check/s199/lim199.py, pts199.py, expr199.py, read199.py, knob199.py, top199.py, who199.py,
  mend199.py, cmp199.py, cut199.py, copy199.py, chain199.py, n199.py, own199.py, his199.py, final199.txt,
  wrap199.py, fix199.py, fix199b.py, fix199c.py
- /home/agent1/night/check/s199/out/ (what each printed)
- /home/agent1/night/check/s199/start199.sha
- /home/agent1/night/check/s199/rep/ (the report, my programs and what they printed; no page image)

## Closing checks

Your 56 files are unchanged since my start (sha256sum -c on s199/start199.sha, run from your home folder); my
earlier reports are as they were. Nothing of mine is running; the error files of my programs are empty. The report
is plain ASCII and within the width; the names pass over s199/rep gives no hit; no page image and no copy of a scan
is in s199/rep.

Counts: REQUIRED 5, SUGGESTED 6.

FINISH 12:46 UTC, 13 December 2026.
