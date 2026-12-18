# check-self-106: the rest of Busch's Table V (all 23 stars): the sealed run scored, the draft reading attacked

START 13:38 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

Every figure below is MINE, from programs kept under s259, unless it stands under "yours" in a table or is
marked (yours). Where I made one of yours again, both are given.

## Verdict (to quote)

> The seal holds (177 files), and my own program, written from the sheet's words, gives the same word on all
> nine lines and the same figures to the third decimal: A 20.148, B 20.078 and 9.258, C 20.186 (20.185 with the
> two days mended; no word changes). The gathered table agrees with the typed pages in every star, date and
> sign but for the two days typed "17,18" and ten figures that are Busch's seven corrections and your three
> decisions. Of the nine lines seven are forecasts, four kept; T8, the one that mattered, failed. Claims 1, 3,
> 4, 5 and 8 stand. Claim 2 stands for the sums of beta Ursae Majoris (the left-out line is no chance: 0 of
> 20000), but mirror.py does not carry it for that star: Busch's constant lies 0.007 from one sign and 0.071
> from the other, where stars with no sign in question miss by 0.02 to 1.30; and Auwers's sentence lists the
> stars whose turning chiefly makes the difference, not all he may have found. Claim 6: the shortfall is not
> "three and a half ranges": it is 3.3 to 4.8 by years drawn again, 1.5 to 2.4 when the stars are drawn again
> too, and without the four stars at 18 hours C is 20.36. Claim 7: the term's size holds every way I split it
> (0.095 to 0.21 a degree) and it foretells stars left out of its fit (r +0.76, the sign in 20 of 23), but its
> phase is not one: the stars north of the zenith alone put it at -79 degrees, those south at +28. Claim 9's
> figures are right, and E (20.137, today's aberration at the passage) is the figure to tell. Claim 10: "do not
> contradict" is too easy on three years, and the quarter of a second is the whole difference of two reductions,
> not his allowance for warmth alone. Gamma and beta Draconis are one figure told twice.

## What I kept to

- No network; I wrote only this report and under s259; I edited nothing of yours. One process at a time, one
  thread (the three thread variables are set before numpy is imported, in b259.py).
- The seal first: 177 files in the list, none changed (list ececeeae68c9820a, sheet 6a7361b64bd1ed7c, sealed
  2026-12-16T13:06:43Z; fin259.out, L0).
- My programs load neither rest.py nor sums.py. They read the typed and gathered tables, his table of sums and
  the typed pages themselves, and reckon with my star program of report 95. For item 6 they load my own
  programs of report 105.
- I read your after-looks' outputs and, of the programs, sign2.py's head only. Their figures that I use are
  made again by mine.
- I saw the main figures of your run in passing while at report 105 (I said so there).
- My interest: the term by the degree, the guards and several of the sheet's amendments are my suggestions.
- All of sections 4 to 6 is after-look, made knowing the run, on the table with the two days mended.

## 1. The score

On the sealed table as it stands (score259.out, S1 to S6); with the two days mended beside (M2 to M6).

| line | word (mine, yours) | mine, sealed table | yours | mine, days mended |
|---|---|---|---|---|
| T1 | failed, failed | gamma Persei +1.36, 18 Camelopardi +0.95, delta Persei cannot be had | the same | the same |
| T2 | held, held | none below nought; the least +0.067 (lambda Cassiopeiae) | +0.067 | the same |
| T3 | failed, failed | beta Ursae Majoris | the same | the same |
| T4 | failed, failed | 8 of 18 | 8 of 18 | 8 of 18 |
| T5 | held, held | 258 of 369 (0.70) | 258 of 369 | the same |
| T6 | held, held | A 20.148 | 20.148 | 20.148 |
| T7 | held, held | B 20.078, nodding 9.258 | 20.078, 9.258 | 20.078, 9.258 |
| T8 | failed, failed | C 20.186 | 20.186 | 20.185 |
| T9 | held, held | 0.1046 a degree, range 0.0131 | 0.1046, 0.0131 | 0.1051, 0.0132 |

The same word in 9 of 9; 5 held (S5). No figure differs by more than rounding. Beside them:

- C's two terms, sealed table: common -0.001 +- 0.037 and -0.094 +- 0.039; by the degree +0.0896 +- 0.0091 and
  -0.0539 +- 0.0095 (yours the same). Mended: -0.007, -0.090; +0.0903, -0.0537 (S3, M3).
- T5 by the sheet's words could also be read over all his periods: 258 of 468 (0.55); it holds either way.
- T9's range: taken as the range of the size itself it is 0.0087; the two parts' ranges together 0.0131, which
  is what your program has. It holds either way.
- The margins (S6): T2's least figure is +0.067 above nought; T7's nodding is 0.008 inside its band; T6 is
  0.039 inside; T8 is 0.064 short; T5 is 0.051 inside.

## 2. What the nine are worth

- Forecasts kept: T2 (by a hair, and the hair is a slip of his sum: section 4, claim 3), T5, T6, T9.
- Forecasts failed: T3 (at the gathering), T4 (the counts: his periods), T8.
- T1 failed through T4's thing, a star with no period whole, as amendment 2 said it would in that case. Its
  substance is borne out afterwards (delta Persei's (n) and (an) are mine with the book's sign). T1 and T4 are
  one unforeseen thing told twice.
- T7 is a replay, marked before the seal; it nearly failed all the same (the nodding by 0.008).
- T6 is nearly a replay: I had told you 0.008 for the five stars; you kept its price.
- T8 and T9 hang on the same two terms and came out apart: two forecasts.

For the tally: seven rows count (T2, T3, T4, T5, T6, T8, T9), four held. T1 is not a row apart from T4; T7 is
not a row. So "5 of 9" is four forecasts kept of seven, one of them by a hair and none of them the one the
sheet was written for.

## 3. The gathering

gather259.py reads the 52 typed files itself, carries the year and the month down each page, names the star
by its heading, and holds the gathered table to that, line by line (G0 to G11).

- 1204 lines by my reading and by the table; 18 headings where the table has them (ten begin a page, the
  others stand after lines 14, 25, 18, 31, 26, 23, 21 and 16 of their pages).
- The star, the page and line, the year and the month are the same on every line.
- The day differs on 2 lines: the two typed "17,18" (beta Ursae Majoris page 65 line 8, psi Ursae Majoris
  page 66 line 6). No other day cell is anything but one or two digits (G8).
- No date but those two is not a calendar date; no line stands before the line above it but the two that
  follow them; no month goes back without a year printed on the line; no year lies outside 1727 to 1747.
- No sign differs. Ten figures differ from the first typing: seven are Busch's own corrections laid on
  (99.07 to 99.97, 71.58 to 71.50, 88.9 to 88.0, 6.94 to 6.49, 145.0 to 145.5, 8.62 to 8.26, 334.68 to 354.68)
  and three are your decisions on cells the typists could not read (G4).
- No line's reduced figure stands more than 8 seconds from its star's heading: no line has gone to a
  neighbour at a heading or a page's turn (G10).
- The two typings differ in 3 cells (G1), as your gathering says.

So I find no other fault. One thing for the gatherer: a day cell that is not one or two digits should stop
it, not be stripped.

## 4. The claims

### Claim 1 (the sense): STANDS

One correction to its wording. The sealed guard (ii) printed 18 Camelopardi at -7244 seconds from "35 0'" and
epsilon Ursae Majoris at +742 from "32 20'": it used the marks as printed, not as his corrections give them.
Its word "agrees" stands by the sign. With the corrected marks they are -44 and +142 (my report 104).

### Claim 2 (eight stars northward, all eight turned): STANDS WITH A CHANGE

Beta Ursae Majoris's sense is beyond doubt: 362 seconds north of its mark by the sky, 41 of its 42 lines
"seconds less sum", the raw seconds going with his aberration by +0.998 (your run).

Its sums are as n = r. With his counts laid along the dates and each line left out in turn, the line of 20
March 1729 brings (b) and (bb) within 0.03 in all; the next best line leaves 1.25 (attack259.out, B1). Then his
(n) is +23.79 where mine with the book's sign is +25.43 and with the other sign -25.43; his (an) -21.70 for
-21.72; his (bn) +22.79 for +22.66; his c_b over mine +1.017. Your way of laying the counts is fair: a made-up
pair of differences in (b) and (bb), anywhere a left-out line could put them, is met within 0.03 by some line
in 0 of 20000 trials (B2). Delta Persei: (n) his less mine 0.00, (an) -0.22, (bn) +86.25: the slip you name.

Auwers's sentence (read on the scan for reports 101 and 103). It gives causes of the difference between his
figures and Busch's: for five of the stars compared the difference comes CHIEFLY ("hauptsaechlich") from the
turned sign, and "besides" he names two stars that are not among his thirteen, and Kew. That is a list of
stars for which the turning chiefly makes the difference, with two more thrown in; it is not a census. And
for beta Ursae Majoris the turning could not be the chief thing: by Busch's own p. 23 it moves his constant
from 20.216 to 20.294, by 0.078, where Auwers stands 0.66 from him (B3). So his silence on the star does not
say he did not see it; nor that he did.

mirror.py does not carry "stands by the book's sign for all six". Made again (B4, B5):

| star | Busch less the book's sign | less the right sign |
|---|---|---|
| beta Cassiopeiae | +0.000 | -1.748 |
| xi Draconis | -0.006 | +1.410 |
| 18 Camelopardi | +0.052 | -1.850 |
| iota Herculis | +0.041 | -0.143 |
| beta Ursae Majoris | -0.007 | -0.071 |
| delta Persei | -0.951 | +2.269 |

For the seven stars of the thirteen whose sense is the polar distance's, where no sign is in question,
Busch's constant stands from the plain fit of his lines by 0.016, 0.025, 0.211, 0.229, 0.299, 0.842 and 1.303.
(It is his p. 23 figure, with the common steps and his final nodding in it; the plain fit is the star alone.)
Against misses of that size, 0.007 against 0.071 tells nothing, and 0.041 against 0.143 little. The first
three rows carry it; delta Persei fits neither.

The sentence I would put: "... beta Ursae Majoris: its sums carry the book's sign ((n), (an) and (bn) within
1.64, 0.02 and 0.13 of the sums of its lines so taken), though turning it moves Busch's constant for the star
by 0.08 only. Auwers's sentence names seven of the eight as stars where the turned sign makes the difference;
it is not a list of all."

### Claim 3 (none of the fifteen is turned): STANDS

Lambda Cassiopeiae, his counts laid by date: his (bn) of the first period is 16.61 over mine, every other sum
within 0.02; his c_b over mine is -0.048 as it stands and +0.990 with that one sum mended (fin259.out, L2, L3).

### Claim 4 (his sums are from these lines; his periods are not one rule): STANDS

Rules I tried on the 19 stars whose counts in all are their lines (P1 to P4):

| rule | stars whose counts come out |
|---|---|
| new-style years from 1 January (the table's) | 13 |
| old-style years from 1 January | 6 |
| old-style years from 25 March | 6 (delta Persei among them) |
| new-style years from 25 March | 6 |
| the first or the third | 14 of 19 |

Five stars are given by none (lambda Cassiopeiae; tau, alpha and gamma Persei; 9 Aurigae). And no rule by the
date can serve, nor a cut by visits: his counts put four dates in two periods by the star. 14 January 1731 is
in the first period for delta Persei and in the second for six stars; 2 and 5 January 1735 in the second for
lambda Cassiopeiae and in the third for others; 31 January 1740 in the third for alpha and gamma Persei and 9
Aurigae and in the fourth for gamma and beta Draconis, Capella and delta Aurigae. Within alpha and gamma
Persei themselves January 1731 goes with the new period and January 1740 with the old. There is no one rule.

### Claim 5 (his method from his lines gives what his print gives): STANDS

A 20.148 for the print's 20.137; B 20.078 and 9.258 for the print's 20.079 and 9.308 with the eight turned.
The nodding stands 0.05 from the print's; that is what brought T7 within 0.008 of failing.

### Claim 6 (two yearly terms do not make the constant today's): STANDS WITH A CHANGE

C on the mended table is 20.185, 0.311 under today's (K1). The range, every kind:

| kind of range | range | the shortfall in ranges |
|---|---|---|
| plain | 0.044 | 7.1 |
| calendar years drawn again, spread | 0.093 | 3.3 |
| the same, half the 68-in-100 span | 0.065 | 4.8 |
| stars drawn again, spread | 0.085 | 3.7 |
| stars and years both drawn again, spread | 0.203 | 1.5 |
| the same, span | 0.128 | 2.4 |

Of the draws, none of 500 (years) and none of 300 (stars) reaches 20.4955; with both drawn, 1 of 300.

One star or one year does not make it: each star left out, 20.115 (without beta Cassiopeiae) to 20.228
(without Capella); each calendar year left out, 20.126 (without 1728) to 20.211 (without 1732) (K2). But a
GROUP of stars does move it, because C's K rests on the contrast between the hours of right ascension
(attack259.out, Z2):

| left out | lines left | C's K |
|---|---|---|
| the four at 18 hours | 1303 | 20.362 |
| Cassiopeia, 0 to 1 hours | 1714 | 20.028 |
| Perseus, 3 hours | 1752 | 20.181 |
| the six at 5 to 7 hours | 1605 | 20.251 |
| Ursa Major, 11 to 14 hours | 1438 | 20.114 |

By parts of the years (K3): the first period alone 20.236 +- 0.046 (plain); 1727 to 1729 20.257 +- 0.048; the
later periods 20.063 +- 0.133; 1730 on 20.081 +- 0.103.

The sentence I would put: "... 20.19 as he tabulated it, 20.14 with today's aberration at the passage: a
third of a second under today's. That is three to five ranges by the years drawn again alone, and one and a
half to two and a half when the stars are drawn again too; left out by groups of stars the figure runs from
20.03 to 20.36."

### Claim 7 (the term by the degree is there and scatters the stars' constants): STANDS WITH A CHANGE

The size stands. Split every way your print allows and some more (Z2):

| stars | by the degree, cosine and sine | size | greatest at the Sun's longitude |
|---|---|---|---|
| all 23 | +0.0903, -0.0537 | 0.1051 | -31 |
| north of the zenith only | +0.0244, -0.1289 | 0.1312 | -79 |
| south of the zenith only | +0.1830, +0.0982 | 0.2077 | +28 |
| without Capella | +0.0529, -0.1083 | 0.1205 | -64 |
| without beta Cassiopeiae | +0.0928, -0.0344 | 0.0990 | -20 |
| without Cassiopeia | +0.0930, -0.0192 | 0.0950 | -12 |
| without the six at 5 to 7 hours | +0.0492, -0.1111 | 0.1215 | -66 |
| without Ursa Major | +0.1046, -0.0451 | 0.1139 | -23 |
| the eighteen of the rest | +0.1083, -0.0377 | 0.1147 | -19 |
| the five of the first study | +0.0340, -0.1768 | 0.1801 | -79 |

- Is it Capella's? No: fitted WITHOUT Capella, the terms foretell for Capella's plain constant a pull of -1.32,
  where it stands 1.36 under the others (inst259.out, Z9). But the cosine part is the southern stars' (it
  falls to +0.049 without the six at 5 to 7 hours) and the sine part the northern stars' at 0 hours (-0.019
  without Cassiopeia).
- So the phase is not one. North of the zenith alone it is greatest at -79 degrees of the Sun's longitude
  (the start of January), south alone at +28 (the middle of April): 107 degrees apart. "Largest about the
  middle of February" is the blend of the two. A thing in proportion to the distance north, the same in phase
  both sides of the zenith, is not what the two sides show apart.
- Its ranges by years drawn again: 0.037 and 0.027 (span) for the plain 0.0091 and 0.0095; the size's range
  0.030 (Z1). So the size is three and a half ranges by years, not eight.
- With every star's own yearly term free and no K column, the 23 yearly terms laid on the aberration, a
  common term and one by the degree give +0.0958 and -0.0420 a degree, and the sum of squares falls from 343.6
  to 212.4 (Z7). So it stands with the yearly terms free. But 212.4 for 41 free is five times what the plain
  ranges allow: Capella, beta and gamma Draconis, eta Ursae Majoris and beta Cassiopeiae stand 3 to 5 ranges
  from the pattern in one part or in both (Z8). The term is the best two numbers, not the whole.
- Does the fitted term give the pattern you tell from the stars' own constants? Yes. Each star's plain
  constant with the fitted terms' pull on it (Z5), for the stars you name: beta Cassiopeiae 21.13, pull +0.39;
  18 Camelopardi 21.21, +0.94; delta Persei 18.65, -0.90; Capella 18.87, -1.43; epsilon and zeta Ursae
  Majoris 19.59 and 19.67, -0.61 and -0.54; xi Draconis 19.55, -0.51. Against it: iota Herculis (far south, 18
  hours) 20.35 with a pull of +0.56; 9 Aurigae 21.50 with -0.09. Over the 23 the plain constants go with the
  pull by r = +0.81, and the sum of squares about their mean falls from 166.3 to 48.0 for 22 free (Z6).
- Out of the fit: with the terms found WITHOUT each star in turn, the foretold pull goes with that star's
  departure from the others by r = +0.76, has its sign in 20 of 23, and takes the sum of squares from 191.5 to
  77.6 (Z9, Z10). That is the strongest thing to say for the claim, and it is not in the draft.

### Claim 8 (the common yearly term is small): STANDS

In C. Its ranges by years drawn again are 0.078 and 0.070 (span), so the sine part's -0.090 is 1.3 ranges
(L1). In fit D, with the hour's term let in, the common term is +0.673 and -0.133: "small" is C's word.

### Claim 9 (what the table cannot tell; the instant): STANDS WITH A CHANGE

"Twelve times as wide" is right: 11.9 by mine (plain 0.5195 for 0.0437; inst259.out, H1). By years drawn
again D's K has a spread of 1.119 and a span of 0.908 (yours 1.6).

Say what D itself gives, which the draft leaves out: K 22.995, the sine part 2.168 +- 0.393 (plain; spread
0.808 and span 0.676 by years), with your sign the other way. That is three ranges by years from nought, with
a constant of 23. It is no finding; it is a sign that C's two terms are not the whole of what goes round the
year, as claim 7's leftovers say too. "The fit says nothing" is true of K and not of this.

A way to tell the hour's sine from K that you have missed: I find none. One second on the sine of the hour
is 8.3 seconds of his aberration column for Capella and 19.7 for xi Draconis (H3, H4): the aberration's size
in declination differs by star far more than the sines of the declinations do, and that spread (0.27 of its
mean) is what D already uses. The part that goes with the cosine of the declination and the pairs half a day
apart are in the same least squares; they add no column.

The instant. His column fits today's aberration at noon of the date (0.247 left) or at the civil day's
passage (0.248) and not at the passage in the day from noon (0.307); by star the least is left at noon for 9,
at the civil passage for 14, at the day from noon for none (I1, I2). The hour's cosine part is 0.392 +- 0.044
with his column, 0.226 with today's aberration at noon, 0.196 at the civil passage and 0.084 +- 0.044 at the
passage in the day from noon (E1, E2; your sign the other way). So your reading is right on both counts: he
reckoned for noon or thereabouts, and the dates are days from noon. Bradley's own reduction says the second
without Busch (169 of 170 lines, report 105).

Fit E stands: with today's aberration at the passage in the day from noon, 20.137; plain 0.043; years drawn
again, spread 0.090, span 0.069 (yours 20.137 +- 0.043, years 0.084). At the civil passage 20.148, at noon
20.167. E is in today's unit as it stands.

Which to tell: E. It is the series at the instant the stars were seen. C is the series as he tabulated it,
and its "today's unit" depends on where his column is measured against today's: 20.189 by the slope at noon
(0.9885), 20.163 by the slope at the passage (0.9872), your 20.176 (L4, E2).

### Claim 10 (beside Auwers): STANDS WITH A CHANGE

Made again (A1): C on his thirteen stars in 1727 to 1729, 20.346 +- 0.069 (plain); on the ten others in those
years 20.129 +- 0.068; on the ten others in all years 20.127 +- 0.064.

- "Do not contradict each other within those ranges." They differ by 0.22, which is 2.2 plain ranges. The
  ranges "by years drawn again" there are three years drawn again (0.147 and 0.031): too few to be a range. Say
  the difference and its plain ranges.
- "So his allowance for warmth is worth about a quarter of a second in his mean." My thirteen plain constants
  of 1727 to 1729 meaned by his weights give 20.233 (yours 20.22), his 20.461: mine less his -0.228 (A3). But
  that is the whole difference of two reductions. He has more observations of every one of the thirteen than
  Busch's table has lines in those years, by 2 to 14 (A4); his constants are from his own reduction of the
  readings; he laid "the larger part" to warmth, not all.
- "It falls where the term by the degree falls." Half so. Mine less his goes with the fitted terms' pull by
  r = +0.55 (A3). It does for gamma, epsilon and zeta Ursae Majoris and xi Draconis (-0.80, -0.48, -0.54,
  -0.56 for pulls of -0.35, -0.59, -0.54, -0.51). It does not for Capella (-0.34 for a pull of -1.43), delta
  Persei (-0.19 for -0.91), 18 Camelopardi (+0.17 for +0.94) or alpha Persei (+0.48 for -0.27) (A2). His own
  figures for Capella, delta Persei and 18 Camelopardi keep most of what the term asks.
- With the pull taken off, my thirteen meaned by his weights give 20.370: the term is worth 0.14 of the 0.23.

## 5. What the draft does not say; sentences with "so"; ranges without their kind

Not said, and should be:

- What a group of stars left out does to C (20.03 to 20.36).
- That north and south of the zenith give the term 107 degrees apart.
- That the term foretells stars left out of its fit.
- D's own figures.
- That T7 held by 0.008 in the nodding and T2 by a slipped sum.
- That guard (ii) used two marks as printed.

Sentences with "so":

- "so his allowance for warmth is worth about a quarter of a second": broken above, by the same comparison
  star by star (Capella, alpha Persei) and by his numbers of observations.
- "So the turned signs had RAISED his constant by 0.07": holds (0.070 from the lines, 0.058 from the print).
- "So that one is a slip of a sum and not a sign": holds (+0.990 with the sum mended).

Ranges without their kind: claim 6's "20.05 +- 0.18" and "20.14 +- 0.08"; claim 8's two; claim 9's "-0.25 +-
0.05" and "-0.075 +- 0.076"; claim 10's "(0.05 to 0.16)". Claim 7 names its range (plain) and should give the
one by years beside it.

## 6. Gamma and beta Draconis, here and in the first Wanstead sheet

The same readings, and the same figure told twice (inst259.out, X1, X2). Bradley has 17 lines of gamma
Draconis and 6 of beta that Busch has not.

| | gamma Draconis | beta Draconis |
|---|---|---|
| Busch's lines, his kind of fit, his column: in his scale | 20.064 | 19.845 |
| that, by his column's slope on today's at the passage (0.9879, 0.9889) | 20.056 | 19.858 |
| Busch's lines, his kind of fit, today's aberration at noon of the date | 20.054 | 19.822 |
| the same at the passage in the day from noon | 19.974 | 19.766 |
| the same with a constant and a line in place of his periods | 19.942 | 19.728 |
| Bradley's reduced column, his periods in place of the line | 20.020 | 19.795 |
| Bradley's reduced column, the first sheet's fit | 19.978 | 19.753 |
| the first sheet's fit on the lines whose dates Busch has | 19.979 | 19.756 |

In today's unit with today's aberration at the passage, like with like: 19.97 and 20.02 (his periods), 19.94
and 19.98 (a line), for gamma Draconis; 19.77 and 19.80, 19.73 and 19.75 for beta. The "20.06 and 19.84" are
the same stars at his instant: his aberration is reckoned for noon, and that is worth 0.08 and 0.06.

## Findings

1. [REQUIRED] Claim 6: give the range by its kinds and drop "three and a half of its ranges"; say what a group
   of stars left out does (20.03 to 20.36).
2. [REQUIRED] Claim 7: do not give one phase; give north and south apart; give the ranges by years (the size
   is three and a half of them, not eight).
3. [REQUIRED] Claim 2: strike beta Ursae Majoris and iota Herculis from what mirror.py carries, and say that
   "Busch's constant" there is his p. 23 figure; say of Auwers's sentence that it is not a list of all.
4. [REQUIRED] Claim 10: reword the "so" (the whole difference of two reductions, of which he lays the larger
   part to warmth); say 2.2 plain ranges for "do not contradict"; say where mine less his does not go with
   the term (Capella, delta Persei, 18 Camelopardi, alpha Persei).
5. [REQUIRED] Claims 6 and 9: tell E (20.137) as the figure, C beside it as he tabulated it; say that C "in
   today's unit" depends on the instant of the slope (20.16 to 20.19); tell D's own figures.
6. [REQUIRED] Name the kind of every range (the list of section 5).
7. [SUGGESTED] The tally: seven rows, four held; T1 with T4; T7 not a row.
8. [SUGGESTED] Claim 7: add that the term foretells stars left out of its fit (r +0.76, 20 of 23), and that
   the leftovers of the stars' own yearly terms are still five times their plain ranges.
9. [SUGGESTED] Claim 4: add the four dates that stand in two periods and the rules tried.
10. [SUGGESTED] Claim 1: say that guard (ii) used two marks as printed. Claim 8: give the range by years.
11. [SUGGESTED] The gatherer: stop on a day cell that is not one or two digits.
12. [SUGGESTED] Section 6 into the reading: one figure told twice; his instant worth 0.06 to 0.08.

## What I did not check

- The typing itself against the scan (the desks' work); I held the gathered table to the typed files.
- The first five stars' gathering (report 101).
- That your after-look programs are right as programs; I made their chief figures again: mirror's thirteen
  rows, sign2's left-out lines, looks' fits on parts (C on the first period 20.236, on 1727 to 1729 20.257),
  hour's D, instants' E.
- Whether beta Ursae Majoris is named elsewhere by Auwers or another. Not searched.
- Why his (n) for beta Ursae Majoris is 1.64 from the sum of its lines.
- What the term is. North and south apart is five numbers' worth of an after-look.

## Commands and files

All under s259/ (copies of programs and outputs in rep/).

- b259.py: my readers and fits. score259.py -> out/score259.out: the nine lines, sealed table and mended (S,
  M).
- gather259.py -> out/gather259.out: the gathered table against the typed pages (G0 to G11).
- attack259.py -> out/attack259.out: claims 2 (B), 4 (P), 6 (K), 7 (Z1 to Z6).
- inst259.py -> out/inst259.out: claim 7 with the yearly terms free and out of the fit (Z7 to Z10), claim 9
  (H, I, E), claim 10 (A), item 6 (X).
- fin259.py -> out/fin259.out: the seal, the common term's range, lambda Cassiopeiae, the slope (L0 to L4).
- start259.sha, start259.time: the fingerprints of your 27 files at my start.
- Borrowed: my star program of report 95, my typed tables of reports 101 and 103, my programs of report 105.

## Closing checks

- Of your 27 files fingerprinted at my start (13:38:05), 26 are unchanged at my close; after/held-to-scan.md
  changed while I read. I did not use it: Auwers's table is from my own typing of report 103. Since my start
  21 files have appeared or changed under the Busch study's after/ (two new programs with their outputs, a
  folder of looks) and one under the second Wanstead study's after/; I opened none of them. Nothing of mine
  lies in your folders.
- Every figure of this report above the commands was looked up by program (lookup259.py): of 381, five are
  not found as they stand: 19.98 (19.978 rounded), 71.50 (the table has 71.5), the numbers of reports 103 and
  105, and this report's own.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none (my gathering check's print first carried one typed character through; mended
  and run again, the figures the same); no line over 118 columns; the names pass gave an empty total.
- A slip of mine, mended before this report: my first print of fit E and of section 6's figures turned a
  constant already in today's unit into today's unit a second time. The figures here are from the mended run.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 6, SUGGESTED 6. Finished 13:54 UTC, 16 December 2026.

FINISH 12 (REQUIRED 6, SUGGESTED 6)
