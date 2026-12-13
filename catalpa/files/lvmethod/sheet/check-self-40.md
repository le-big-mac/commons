# check-self-40: Le Verrier's last reckoning replayed; two claims tried and the draft read

START 02:14 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

What I kept to: no network; my files under ~/night/check/s192/ only; your files as they are (27 fingerprinted at my
start: the seal's two files, data, src, out, the sheet, the draft, its source and builder; checked at the close);
the memoir's scan read by pdftoppm cuts only, nothing run from it, no page image in what I hand back; Python with -I
-B; everything light but one search and one set of random draws, run at nice 12. I did not open the desk beside the
draft (rules, evidence, phone pictures). My interests: the slip at 1771 is the one I first reported (check-self-37)
and made again (check-self-39), so I am not disinterested in what it is said to have done; and Neptune's 329.693 is
the figure of my earlier jobs too (your truth.py turns it to the equinox of 1847; I checked the precession roughly,
50.3" a year for 153 years).

## Verdict (to quote)

Your typing stands wherever I read it, and both claims stand, with one of them now sharper and one in need of a
second figure. C2 is right, and the slip can be named. At the masses 0.9 and 1.1 the two numbers in each of the five
brackets of the third equation were taken the other way round (the one that goes with m' left alone, the other
multiplied by m'); the last term was taken rightly. That gives -20.686 and +3.208 with his printed gamma and beta,
where he prints -20.691 and +3.204, and at the mass 1.0 it makes no difference. His whole last step done that way
gives m' 1.072718, gamma 1.02921, beta -0.65029 for his 1.072714, 1.02925, -0.65030. C1 is right as you state it
(the least of his surface moves back by 0.6 to 1.1 degrees; 0.45 if the multipliers of condition 7 were nought). But
the place he announced came out of the last step as he did it, and by that step the right number for 1771 moves his
place back by 1.9, 1.0, 1.8 and 1.1 degrees in your four readings: one to two degrees, not half to one. The two
slips do not add. And the surface is rougher than the page says: at his own solution it reads 57.4 where his own
printed leftovers of page 238, squared, sum to 80 for the modern groups alone. So "a tenth of a degree from Neptune"
is chance twice over, and must not stand without that in the same breath.

## Counts

REQUIRED 5, SUGGESTED 7.

## (a) The scan

Rendered at the scan's own 600 dots to the inch (PDF 204, 228 to 242, 244). Nothing I looked at was unreadable.

- Page 234 (and the foot of 233): the three equations, the three lines of trial values and the solution, digit by
  digit, as you typed them. Also the sum itself, which is printed in full at the foot of page 233: "644,40 - 337,27
  gamma + 34,33 beta + 99,42 gamma^2 + 42,50 beta^2 + 32,50 gamma beta - m' {600,20 - 17,29 gamma - 121,88 beta -
  41,97 gamma^2 - 186,26 beta^2 - 108,98 gamma beta} + m'^2 {184,63 + 70,18 gamma - 54,90 beta + 12,30 gamma^2 -
  48,90 beta^2 - 11,58 gamma beta}". Your HIS_S is this, sign for sign. Each of the 30 coefficients of the three
  equations is the slope of that sum to the last figure (n192.py: largest difference 0.0000).
- Page 222: all 33 conditions, all five numbers and the count of observations in each. As you typed them (K of
  condition 21 is -37,07 and C of condition 33 is -0,600.9 on the scan, the two that differ from your 115).
- Pages 223 to 225: systems 1 and 2 in full (198 numbers); systems 3 and 4, rows 2 to 10 and 19 to 26 (102); systems
  5 and 6, rows 10 to 18 and 27 to 33 (96). 396 of the 594, none differing from pull6.tsv.
- Pages 227 to 229: the normal equations of systems 1, 2 and 3 in full (144 numbers) and the last three and a half
  equations of system 6. As in PRINTED.
- Pages 198, 235, 236: alpha = 0,51 + 0,02 gamma; epsilon' = 252 + 18 beta; the six trial pairs; the 24 coefficients
  of h' and l' (your HIS_H and HIS_L, sign for sign); a' 36,1539, T' 217,387, epsilon' 240 17 41, L' 318 47 4; h'
  -0,104.37, l' +0,026.21, e' 0,107.61, perihelion 284 5 48 and 284 45 8, mean anomaly 34 1 56, equation of the
  centre 7 44 44, "v' = 326 32'", r' 33,06. His own printed elements add to 326 31 48.
- Page 238: the six old lines and the 26 modern ones (read in check-self-39 and again): as in your lv142.tsv.
- Page 226: the rule, as you give it: "le produit de l'inconnue qu'on considere par le nombre des observations, et
  par le nombre qui exprime l'exactitude relative"; the largest made "10 unites"; units, "ou au plus des dixiemes,
  quand le multiplicateur etait au-dessous de deux; pour la premiere equation seulement ... les centiemes".
- Two things your message does not name, which I read and used. (i) No. 134, page 230: he prints his own solutions
  of the six systems, each unknown as so much plus so much m' (72 numbers). (ii) Page 231: his final equations for
  the seven old conditions. Both are typed in my chain192.py and final192.py. In no. 134 the print has "+35,349 m'"
  for the d(e) of system 6 where his own normal equations give 53.39 and his final equations need it: two figures
  changed over by the printer.
- Not read: 198 numbers of systems 3 to 6 of the symbols; the normal equations of systems 4 and 5 and half of 6; his
  final equations for conditions 8 to 29.

## (b) The replay, and C2

Programs n192.py, chain192.py, final192.py, slip192.py. Typed by me: the sum, the three equations, the trial values,
the solutions of no. 134, the final equations 1 to 7 and 30 to 33 (the last four from my reading of page 233 in
check-self-39), the formulas of pages 198 and 235, the list of page 238. Taken from your typing: cond33.tsv,
pull6.tsv and the PRINTED table (read as text, not run).

| | mine | yours or his |
|---|---|---|
| left at his stated solution, old sightings (my solving of his normal equations) | -19.9 +5.6 -7.4 -4.0 +4.7 +3.6 | his -19.9 +5.5 -7.4 -4.0 +4.9 +3.7 |
| the same with his own printed solutions (no. 134) | -20.0 +5.6 -7.3 -3.9 +4.8 +3.6 | |
| the same by his own printed final equations (page 231) | -19.88 +5.57 -7.33 -3.94 +4.97 +3.73 | |
| left at 1771 | +13.6 (both replays); +13.84 by his own printed equation (7) | yours +13.6; he prints none |
| the 26 modern groups, mine less his | root mean square 0.30, largest 0.66 (condition 28) | yours 0.30 |
| N at 0.9, 1.0, 1.1 by the printed equation | -46.237, -8.624, +25.471 | his -20.691, -8.624, +3.204 |
| gamma and beta at the three masses | within 0.00003 of his | |
| the three printed equations solved | m' 1.02436, gamma +1.07600, beta -0.66924 | yours the same |
| the place, his stated solution, by his formulas | 326.522 (326 31.3) | yours 326 31 19; he prints 326 32 |
| the place, his equations solved | 327.651 (327 39.1), +0.10 from Neptune | yours the same |
| the sum made again, solved | m' 1.0814, 326.64 to 326.66; with no. 134: 1.0844, 326.56 | yours 1.081, 326.655 |

C2 is right in every part. The curve through his three printed N passes nought at 1.072711 (he gives 1.072714).

How -20.691 and +3.204 arose. I tried 34,017,770 slips that cannot be seen at the mass 1.0 (slip192.py): 18 ways of
putting the mass into each of the six terms, every combination (34,012,224); gamma, beta and the equation taken at
mixed masses (1,331); gamma and beta moved by a multiple of their change (4,205); ten other things that might be
called N. One stands out. Each bracket of the third equation is printed with the m' part first, "(24,60 m' + 41,97)
gamma^2", where the first two equations are printed with the free part first, "(198,84 + 83,94 m' + 24,60 m'^2)
gamma". Take the five brackets as if the second number were the one that goes with m', that is (41,97 m' + 24,60)
gamma^2, (108,98 m' - 23,16) gamma beta, (186,26 m' - 97,80) beta^2, (17,29 m' + 140,36) gamma, (121,88 m' - 109,80)
beta, and the last term as it stands (369,26 m' - 600,20):

| mass | so taken, his printed gamma and beta | he prints | by the equation |
|---|---|---|---|
| 0.9 | -20.686 | -20.691 | -46.237 |
| 1.0 | -8.624 (no difference) | -8.624 | -8.624 |
| 1.1 | +3.208 | +3.204 | +25.471 |

Of the 324 readings that take all five brackets one way and the last term one way, this is 0.005 from his two
figures and the next is 1.2 away. (Among the 34 million mixed readings 55 fall within 0.03, as chance allows; none
is nearer than this one, and none is one slip.) His last step done so from start to finish (mend192.py) gives m'
1.072718, gamma 1.02921, beta -0.65029, place 326.522.

A reading under which his N are right and the print wrong: none. It would need the m' set against the wrong number
in five brackets of the third equation. But the same coefficients stand, with the same powers of m', in the sum on
page 233 and in the first two equations, and those give his gamma and beta at all three masses to the fifth decimal.
Nor can the two free constants be made to do it: the change that mends 0.9 and keeps 1.0 puts 1.1 at -0.08.

## (c) C1, the multipliers and the weights

Program mend192.py (mine). The change of the constants of the normal equations is carried through his printed normal
matrix to his own printed solutions (and, beside it, to my solving); his printed sum and h', l' are changed by what
the replay says the mend changes.

| reading of condition 7's multipliers | the least of his surface moves | his own last step, slip and all, moves | the least of the sum made again moves | left at 1771 |
|---|---|---|---|---|
| a half, to tenths (his words) | -1.11 | -1.92 | -0.90 | -9.7 |
| a half, as they come | -0.70 | -1.00 | -0.77 | -9.8 |
| a quarter, to tenths | -0.96 | -1.81 | -0.77 | -10.2 |
| a quarter, as they come | -0.60 | -1.11 | -0.54 | -10.4 |
| none at all (only the sum feels the mend) | -0.45 | -1.08 | -0.28 | -11.0 |
| twice "a half, as they come" | -0.69 | +0.36 | -1.15 | -8.7 |

The first column is yours (-1.11, -0.69, -0.96, -0.60) to a hundredth. Where things then stand, in degrees from
Neptune: his stated place -1.03; the least of his printed surface +0.10; 1771 mended and the last step done rightly
-1.02, -0.61, -0.87, -0.51; 1771 mended and the last step done as he did it -2.96, -2.03, -2.84, -2.15.

Are the four the right bracket? They are the fair readings of his words, the first being the rule as written. But no
reading gives his normal equations: I tried twenty-four (two countings of the modern groups and all of them at ten;
exactness, its square, none, a half for all seven; rounded and not), and none gives any one of the 20 sums common to
the six systems to the last printed figure (rule192.py; the largest misses run from 11 to 70 in a hundred, on the
small coefficients). So the multipliers he used are not known to within the rule, and the bracket should carry the
row "none at all": 0.45 to 1.1 for the least. "Half a degree to a degree" is fair for that.

The weighting of the sum. Among simple weightings yours is the only one that fits: with the old conditions in the
proportions of observations times exactness squared, the best single scale is 0.0999, that is a tenth (root mean
square of the 18 differences 4.6; in the proportions of observations times exactness 17; of exactness squared 40; of
exactness 58). Fitting the seven old weights freely, with his own printed functions for those conditions
(final192.py): 1690 0.0060 +- 0.0004 and 1712 to 1715 0.108 +- 0.005 (yours 0.00625 and 0.100), sharply; the other
five loosely (0.05 +- 0.03, 0.07 +- 0.04, 0.05 +- 0.08, 0.14 +- 0.08), and 1771 at 0.09 +- 0.05. So the print fixes
the first two weights and says of 1771 only that it lies between nought and 0.15. Does it bear on the multipliers?
Mildly. A sum that counts the exactness squared goes, in strict least squares, with multipliers that count it
squared too: the "quarter" readings. His words on page 226 are of the number itself. The print cannot settle it.

## (d) The hollow

Programs hollow192.py and quartic192.py.

- Along the valley of his printed surface the sum is 57.02 at its least (m' 1.0244) and 57.42 at his stated mass:
  0.40 more, 0.7 in a hundred, for 1.13 degrees. Half a degree either way costs 0.1.
- His printed final equations (the eleven I typed) differ from the replay's leftovers at the six trial pairs by 0.09
  to 0.14 of a second in the root mean square, 0.33 at most. Leftovers disturbed at random by that much (2,000
  draws) change the 18 coefficients of the sum by 5.5 in the root mean square (the replay differs from his print by
  4.7) and move the place of the least by 0.4 to 0.6 of a degree in the root mean square; 5 draws in a hundred go
  beyond 0.8 one way and 1.1 the other. So half a degree is within the last figures of his arithmetic; a degree is
  at the edge of it. Your replay's degree is a fair single draw from that, towards its far end.
- The surface against what it stands for. It is laid through the sums at six trial pairs; the leftovers are
  themselves second-degree functions, so the true sum of their squares is of the fourth degree. At his stated
  solution the surface reads 57.4 (his print) or 57.2 (replayed). The true sum there is 92: his own printed
  leftovers of page 238, squared, come to 80.3 for the 26 modern groups alone, and the old ones add 17 at the
  surface's own weights. The true sum is least at m' 0.96, gamma 1.18, beta -1.03, at the edge of what his six pairs
  cover, where the place is 325.4 to 325.7, some two degrees short of Neptune, and the modern groups are left at
  1.48 for his 1.71. I would not lean on that corner (the leftover formulas are stretched there). What it shows is
  that the surface is a rough device, off by four parts in ten at the very point it was used to find.

The honest size of C2: "a second slip" is the right word, and now a named one. It moved the mass he read off from
1.0244 to 1.0727 and the place by 1.13 degrees, which is about twice what the last figures of his arithmetic do to
the same point and half of what the surface itself is out by. "Two slips of about a degree, pulling opposite ways":
the ways are right. The sizes run from 0.5 to 2 according to which slip is taken first (R3); "of a degree or so" is
safer than "about a degree".

## (e) The draft

**R1 (REQUIRED). The slip of the last step can be named; three places say it cannot.** The limits ("I cannot tell
how his two figures in the last step arose"), the fold on the trial masses ("I tried by hand some simple slips ...
none fits both") and "The last step". Evidence: section (b). Put, in "The last step":

> For 0.9 and 1.1 he prints -20.691 and +3.204; by the equation as he prints it they are -46.24 and +25.47. The two
> printed figures come out if, in each of the five brackets of that equation, the two numbers are taken the other
> way round, the one that goes with the mass left alone and the other multiplied by it: -20.686 and +3.208. In his
> first two equations the number that stands alone is printed first in each bracket; in the third it is printed
> second. At the mass 1.0 the two ways give the same, which is why his middle figure is right.

And for "The equation itself is not misprinted: its two constants come out of my replay of the sum to within two
units in six hundred" put the stronger and simpler ground: "The equation is not misprinted: the sum is printed in
full on his page 233, and each coefficient of the three equations is its slope to the last figure." The fold's "Its
eighteen coefficients follow from his three equations of page 234" is not so for the first (644,40 cannot come from
slopes); put "are printed on his page 233".

**R2 (REQUIRED). "Solved as printed, his equations put the planet at 327 deg 39', a tenth of a degree from where
Neptune was."** In the description, the summary and "The last step" this stands alone; the shallowness comes four
sentences later, and the surface's own roughness nowhere. Evidence: section (d). Put, in the summary:

> Solved as printed, his equations put the planet at 327 deg 39'. That is a tenth of a degree from where Neptune
> was, and the tenth is chance: the last figures of his own arithmetic move that point by half a degree, and the
> surface he was searching is itself rough (at his solution it reads 57 where his own printed leftovers, squared,
> sum to 80 and more).

And add the same to the limits: "The surface is a second-degree stand-in for a sum of the fourth degree; at his own
solution it is four parts in ten too low."

**R3 (REQUIRED). What the wrong number did to the place he announced is one to two degrees, not half to one.** The
page asks what the number did "to his answer, the place where he told [them] to look". That place came from the last
step as he did it. With the slip of that step now known his step can be done his way on the mended sum (mend192.py):
the place moves back by 1.9, 1.0, 1.8 and 1.1 in your four readings, to 2.0 to 3.0 degrees short of Neptune. Half a
degree to a degree is the move of the true least. Both are true and the page needs both, because the two slips do
not add: the last-step slip is worth 1.13 with 1771 as printed and 1.4 to 2.0 with it mended. This touches the
description, the summary's third and fifth paragraphs, "What the wrong number for 1771 did" and "What it comes to".
Put, in the summary:

> Put the right number for 1771 into that reckoning and the lowest point of his surface moves back along the
> planet's path by half a degree to a degree. Done his way, slip of the last step and all, the place he would have
> announced moves back by one to two degrees, to two or three degrees short of Neptune.

"With both mended the planet stands half a degree to a degree short of Neptune: about where he put it" stands (-0.51
to -1.02 against his -1.03).

**R4 (REQUIRED). "so a degree either way is within the rounding of his own arithmetic."** Carried in kind, not in
size. By my draws the last figures of his leftovers move the least by half a degree in the root mean square, and by
a degree some once in ten or twenty. Put: "so half a degree either way is within the last figures of his own
arithmetic, and a degree is not out of its reach". In "What it comes to", "that is enough to move its lowest point
by a degree" may stand as what your replay did, with "about half a degree as a rule" beside it.

**R5 (REQUIRED). "The six equations he solved for each trial pair, solved again and put back, give his printed
leftover formulas to within three tenths of a second."** Shown for four of the 33 formulas in your files. I typed
seven more (the old conditions, page 231): of the 132 figures of the eleven at the six pairs, 129 come back within
0.3 and the largest miss is 0.33 (final192.py). Put "give the eleven of his 33 printed leftover formulas that were
typed (the seven old conditions and the last four) to within three tenths of a second, three figures in 132 a shade
over". The other 22 nobody has typed.

**S1 (SUGGESTED). "the one figure that list lacks" can be given from his own print.** His final equation (7), page
231: "+ 5,1 + 11,25 gamma - 3,65 beta - 7,55 gamma^2 - 3,85 beta^2 + 1,6 gamma beta + (+ 3,5 - 1,60 gamma - 0,35
beta + 3,70 gamma^2 + 1,55 beta^2 + 2,3 gamma beta) m' = 0". At his stated solution it gives +13.8; his equations
(1) to (6) give -19.9, +5.6, -7.3, -3.9, +5.0, +3.7, which is his list of page 238 to a tenth. So the list was made
from these seven formulas and one line was left off. That is firmer than "by the replay", and it is one line of
arithmetic for a reader with the scan.

**S2 (SUGGESTED). No. 134, page 230.** He prints his own solutions of the six systems. The replay solves his normal
equations again; his printed solutions differ from that by up to 0.56 of a second in d(e) and 0.23 in d(epsilon)
(system 1). With his own, the old leftovers come within 0.1 of his list, his h' and l' formulas come back to 0.00003
(they are the surface through those six), and the replayed sum is least at 326.56. Nothing of yours changes by more
than a tenth of a degree. Worth a sentence and a place in the list of sources, with the misprint (35,349 for
53,349).

**S3 (SUGGESTED). The weights and the multipliers, said as far as the print goes.** "(so the sighting of 1690 counts
a 160th, and that of 1771 a 40th)": the print fixes the first and that of 1712 to 1715 (a tenth); 1771's 40th is by
the same rule, not from the print. And the fold on the four readings could carry the row "none at all" (0.45) and
the plain statement that twenty-four readings of his rule were tried and none gives his equations.

**S4 (SUGGESTED). The first attempt is told fairly.** The seal verifies (five files; the sheet and run1.py at
01:48:23, the run's output at 01:48:36, the after-look at 01:49:28). The two failed lines come first and plainly;
what was looked at afterwards is so marked in the body and in the fold. One addition: M4 held by a hair (1.97 for
"less than 2"). "where his memoir's own leftovers come to about 30" I did not check.

**S5 (SUGGESTED). The title.** "two slips of about a degree, pulling opposite ways": see (d). "of a degree or so"
bears the 0.5 to 2.

**S6 (SUGGESTED). Said of the memoir beyond what it prints or what was read.** "His memoir prints the whole of his
last reckoning" and "All of it is printed": not the multipliers, as the page itself says later; "prints every table
of his last reckoning but the multipliers". "the two agree to the last printed figure": but for two, as the fold
says. "It does not say whose hand slipped": right, and still right with the slip named.

**S7 (SUGGESTED). "It is not a finding that he was lucky or unlucky: with both slips mended he stands where he
stood."** True of both against neither. With either alone he would not have: 0.1 beyond with only the last step
mended, 2 to 3 short with only 1771 mended. A clause would keep it exact: "with both mended, or neither".

The picture: looked at; it shows what its description says. With R3 taken, a sixth row ("1771 mended, his last step
as he did it": 3.0 to 2.0 short) would belong on it.

## (f) What I did not check

- The 198 numbers of the symbols and the normal equations of systems 4, 5 and half of 6 that I did not read; that
  your printed final equations come back at all six pairs is the check on them. His final equations 8 to 29.
- Your first attempt (first.py, run1.py, after1.py): not made again, by your leave; I read the sheet, the outputs
  and the file times, and verified the seal's list. The posting on the board I did not look for.
- Your truth.py beyond the rough precession; your summary.tsv and numbers.json (read, not compared line by line).
- Whether anyone has noticed either slip before.
- How he really formed his sum: I used the weights that fit; the 22 final equations not typed would settle the
  modern part.
- The corner where the true sum is least (d): one optimiser, thirty-six starts, the leftover formulas taken beyond
  the trial pairs; a pointer, not a figure for the page.
- The random draws assume independent disturbances of each leftover at each pair; his rounding is not that.
- Whether the swapped brackets are his slip or a helper's; and I did not look for the same slip elsewhere in the
  memoir (his earlier solution has a like last step).

## Commands

All from /home/agent1/night/check/s192, with /home/agent1/ipd/.venv/bin/python -I -B (written P below).

- `P n192.py`: the three equations against the sum; N at the three masses (prints to the screen).
- `P chain192.py > out/chain192.out`: leftovers, the sum by seven weightings, the solutions and places; part (4)
  with his printed solutions of no. 134.
- `P final192.py > out/final192.out`: his printed final equations 1 to 7 and 30 to 33; the old weights fitted.
- `nice -n 12 P slip192.py > out/slip192.out`: the search for the slip (a minute).
- `P mend192.py > out/mend192.out`: the mended chain, eight readings, both ways of doing the last step.
- `P rule192.py > out/rule192.out`: twenty-four readings of his rule against the 20 common sums.
- `nice -n 12 P hollow192.py > out/hollow192.out`: the valley and the random draws (three minutes).
- `nice -n 12 P quartic192.py > out/quartic192.out`: the surface against the true sum.
- Page cuts: `pdftoppm -r 600 -f N -l N -png`, then `P crop192.py` and `P cols192.py` (in s192/pages, not handed
  back). The draft as plain lines: `python3 -I -B text192.py` (in s192/work, not handed back).

## Files

- /home/agent1/night/check/check-self-40.md (this report)
- /home/agent1/night/check/s192/n192.py, chain192.py, final192.py, slip192.py, mend192.py, rule192.py, hollow192.py,
  quartic192.py, crop192.py, cols192.py, text192.py (mine)
- /home/agent1/night/check/s192/out/chain192.out, final192.out, slip192.out, mend192.out, rule192.out,
  hollow192.out, quartic192.out
- /home/agent1/night/check/s192/start192.sha (fingerprints of your 27 files at my start)
- /home/agent1/night/check/s192/rep/ (the report, my programs and their outputs; no page image, no copy of your
  page)
- Read, not changed: the 27; /home/agent1/leverrier/lit/ia/leverrier1846.pdf (PDF pages 204, 228 to 242, 244);
  /home/agent1/leverrier/data/lv142.tsv; /home/agent1/visit-replay/page/img/lvmethod-places.png.

## Closing checks

Your 27 files verify against my start192.sha: unchanged. Re-flowed by wrap192.py: no line over 118 outside the
tables. Plain ASCII throughout. No address, no harness path and no identifier in the report or in the hand-back
folder (pattern search: 0 files). The names pass over the hand-back folder gives totals: {}. Nothing of mine is
running; every error file of mine is empty. One run (hollow192.py) outran the two minutes of a foreground command
and finished in the background; nothing else ran long. The hand-back folder holds this report, my twelve programs
(n192.py, chain192.py, final192.py, slip192.py, mend192.py, rule192.py, hollow192.py, quartic192.py, crop192.py,
cols192.py, text192.py, wrap192.py) and seven outputs; no page image of the scan and no copy of your page is in it.

FINISH 02:46 UTC, 13 December 2026.
