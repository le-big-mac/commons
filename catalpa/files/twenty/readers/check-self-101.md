# check-self-101: the Busch sheet scored, its draft reading attacked, and the sentence of 1869 read

START 11:26 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The seal holds, run.out is what the sealed program prints, and my own program gives the same word on each of the
> fifteen lines (6 held). The census and the nodding come out again to the last figure. Claim 3 stands for the four
> typed stars, and it is Auwers's: on the scan of his p. 646 the letter before Draconis is beta, so all four are in
> his sentence, with delta Persei, 18 Camelopardi and gamma Persei, whose lines on the scan of Table V are also
> "seconds less the sum". I tried to construct a reading of the equation that is right as summed and could not: x or
> P with the other sign changes nothing, and a and b are not turned in his sums. Claim 4 does not stand as worded:
> the book's way does not make a star nod against the theory, it makes the correction of the nodding -0.09 where the
> rule gives +0.09 (8.18 seconds for 9.77); its ranges are plain and about half of what the years drawn again give,
> and beta Cassiopeiae is then no witness. Claim 5's 21.13 +- 0.14 is not that star's constant: the years drawn
> again give +- 0.41, and a yearly term in proportion to the distance from the zenith, found from the other stars,
> brings it to 20.48. Of the cells not equal, ten are round figures where chance gives half a one; (ab) is not
> explained. His final equations come out again from the stars' printed equations but for one misprint and four
> slips of addition; with the four typed stars' constants turned they give 20.09 and 9.33 where he has 20.21 and
> 9.23: further from today's figures, not nearer. That is arithmetic on his print and no more.

## What I kept to

- No network. I wrote only under my folder. One process at a time, one thread, low priority. The sealed program was
  loaded as a module in my own process with its home pointed at copies in my folder; nothing of mine was written
  into the study. I did not open the second Wanstead study's folder nor Rigaud's registers.
- Your message about Auwers came while I worked. It said the scan was not fetched and that I should not fetch it.
  When I looked, the volume lay in the study's folder (it came there at 11:42). I fetched nothing; I rendered one
  page of that file (printed 646) into my work folder and read the sentence there, and after that I opened your new
  record of the search (after/prior2.md), which reads the same letter. If you wanted the scan kept from me until you
  had read it, that is my overstep; your record shows you had read it by 11:45.
- My interest: the conjecture about the sign was mine (report 99) and five mends of the sealed program were mine
  (report 100). I would like claim 3 to stand; weigh sections 3.1 and 5 with that in mind.
- The reckoning of the stars is my program of report 95; the readers of your typed files are new (b254.py).
- Accents are dropped in quotations. Figures of Auwers's that I give from the machine text and not from the scan are
  marked so.

## 1. The score

The seal. The list has 114 files and none has changed; its own fingerprint is fde374bc614068e7, the sheet's
b222a771cb0d84a0, sealed 2026-12-16T11:21:20Z; run.out was written at 11:21:26Z. The list holds the program, the
four typed files, the sheet, the two gatherers, the Wanstead reduction that line R reads and the star program it
imports (seal254.out, L1 to L4).

The run. The sealed program, run in my process on copies of the typed files, prints 157 lines (with the empty last
one), run.out has 157, and none differs (L5).

My own program (score254.py: my own reading of table5.tsv and sums.tsv, my own sums, the sheet's rules in my form,
my own reckoning for M and W) gives the same word in 15 of 15, and 6 held (S3). The figures are the run's: counts by
the table's periods come out for all five stars; the constants 20.082 and 20.428 (gamma Draconis, his sums and
turned), 20.705 and 19.805 (beta Draconis), 19.371 and 21.139, 20.193, 21.036; the plain fits 20.064 +- 0.066,
19.845 +- 0.076, 21.129 +- 0.142, 20.347 +- 0.219, 19.547 +- 0.273; beta Draconis in both books on 214 dates, the
same figure on 213.

What sank it. The sheet named and priced at 0.25 the one thing that could sink most lines: "That his sums were not
made from the lines of Table V as printed". What happened is a milder form of it: the sums were made from those
lines, but they hold slips large enough to fail the condition that all five coefficient sums come out. Seven lines
fell by it. The draft says they fell "all through one condition of mine", (ab) coming out for none of the five
stars. That is true, but it should not be heard as "but for (ab) they would hold": for beta Draconis (a) fails as
well (his -701.73, the lines' -691.90: the -9.99 of the second period), and for iota Herculis four of the five fail.
The score is 6 of 15 and stays so.

## 2. The census and the nodding, made again

census254.py. Cells 126: equal to a tenth 70, near 37, other 19 (C1). The observation's sums: gamma Draconis nearer
to n = r in 11 and to n = -r in 0; the four other stars nearer to n = r in 30 and to n = -r in 0 (C3). The nineteen
cells are the same nineteen with the same differences (C4). Without my mend of the last column the count is 68, 38
and 20 (C5).

The nodding (N1): i' by the rule +0.0779 +- 0.0176 (gamma Draconis), +0.0887 +- 0.0197 (beta Draconis), +0.1753 +-
0.0471 (beta Cassiopeiae), -0.0704 +- 0.0973 (iota Herculis), +0.0828 +- 0.1009 (xi Draconis): your figures. Your
nod.py takes today's constant of nutation as 9.2025; with 9.2052 the correction is +0.0254 for your +0.0251. Nothing
hangs on it.

## 3. The claims attacked

### 3.1 Claim 3: is it a slip, or have we misread his method?

It is a slip, for the four stars typed, as far as I can try it; and Auwers says the same (section 5).

The lines themselves (claims254.out, A1). The last column is the seconds less the sum in 238 of beta Draconis's 240
lines (neither in 2), in 95 of beta Cassiopeiae's 99 (plus in 1, neither in 3), in 63 of iota Herculis's 64, in 54
of xi Draconis's 55; for gamma Draconis it is the seconds plus the sum in 285 of 291.

The reading's growth northward, from the lines alone. The raw seconds, laid on his own columns with a constant for
each period, follow his aberration column with +0.982 +- 0.004 (beta Draconis), +1.048 +- 0.007 (beta Cassiopeiae),
+1.004 +- 0.012 (iota Herculis), +0.963 +- 0.014 (xi Draconis), and -0.992 +- 0.003 for gamma Draconis. Laid on
today's reckoning of each star's northward displacement, which owes nothing to his columns, they give +0.968,
+1.035, +0.987, +0.947 and -0.980 (A2). The long stars show it in the precession too: +0.996 +- 0.012 and +1.015 +-
0.005 against -0.872 +- 0.036. So the four stars' readings grow northward and gamma Draconis's southward, by the
lines alone. The sign before the seconds in the heading does not tell it: xi Draconis has a plus and the rule -1
(A3).

Can the equation be right as summed? I tried to construct it on beta Draconis's lines (B1). With n = reduced less P
and a, b as printed (the book) the lines give k +0.02024, i' -0.08875 (20.665). With x and y taken with the other
sign: the same. With the heading's seconds taken with the other sign: the same. With n = P less reduced: k -0.02024,
i' +0.08875 (19.845). With a and b both turned and n as in the book: again the mirror. With b alone turned k turns
and i' does not; with a alone, i' and not k. So nothing that is called x or P can make the summed equation right;
only a and b turned together can. They are not turned: his (a) and (b) have the sense of Table V's columns for all
five stars (B2), and those columns are northward displacements (line M, and A2 above). I could construct no other
way.

The mark of the stars. On the scan of Table V I read twelve lines of ten stars that you have not typed (scan254.out,
R7 and R8). The three stars of Auwers's sentence that are not typed, delta Persei, 18 Camelopardi and gamma Persei,
have the last column as the seconds less the sum (five lines); seven stars not in his sentence (alpha Cassiopeae,
tau and alpha Persei, alpha Aurigae, psi, epsilon and eta Ursae maj.) have the seconds plus the sum (seven lines).
With your five that is fifteen of the 23 stars, and the rule goes with his sentence in every one. Eight stars I did
not look at (R8). Twelve lines are no typing: it is a pointer that "the stars whose reading grows northward" and
"Auwers's seven" are one list.

A small thing: "agree with mine to the hundredth" (the two last periods of beta Draconis, the three last of beta
Cassiopeiae) is to 0.07 at worst: (an) +0.04 in beta Draconis's third period and +0.07 in beta Cassiopeiae's second
(odd254.out, E1).

### 3.2 Claim 4: the nodding

"The book's way makes those two stars nod against the theory" is not a fair way to put it. i' is the fraction by
which the constant of the nodding is to be changed. By the rule beta Draconis asks 8.977 (1 + 0.0887) = 9.77
seconds; the book's way asks 8.18; beta Cassiopeiae 10.55 and 7.40; gamma Draconis 9.68 (N1). The book's way makes
the two stars nod LESS than gamma Draconis, by a sixth and a quarter; it does not make them nod the other way.

Does anything other than a sign give a negative i' with the book's sums? No: with n turned and a, b kept, i' turns
exactly (B1). So the book's negative value says only that the rule's value is positive. And the rule's values are
all pushed up by something the stars share: gamma Draconis's own +0.0779 is 3.0 plain ranges above today's +0.0254.
Iota Herculis, by the rule, gives -0.0704, so for it the book's way is the "right" one by the same argument; the
draft leaves it out for its three years, and its range is the reason to give.

Is the range honest? No. The zero wandered, and the plain range knows nothing of it (claims254.out, C1, C5):

| star | plain | a constant for each year | years drawn again: spread | below nought |
|---|---|---|---|---|
| gamma Draconis | +0.0779 +- 0.0176 | +0.0167 +- 0.0522 | 0.0330 | 0.018 |
| beta Draconis | +0.0887 +- 0.0197 | +0.0403 +- 0.0683 | 0.0366 | 0.007 |
| beta Cassiopeiae | +0.1753 +- 0.0471 | +0.2170 +- 0.1046 | 0.1097 | 0.062 |

In the spreads of the years drawn again, beta Draconis by the rule is +1.8 from today's value and turned -3.3; beta
Cassiopeiae +1.2 and -1.7. Beta less gamma Draconis, the same years drawn for both, is +0.0108 by the rule (spread
0.0409) and -0.1666 the book's way (spread 0.0529) (C3). So beta Draconis is a witness of about three spreads, not
of nine plain ranges, and beta Cassiopeiae is no witness at all.

Whose figures. The -0.089 and -0.175 of the claim are the mirror of your own fit, not figures of the book. The
book's own (his p. 23, each star with his common y, y', y'' and his final k) are +0.0596 for gamma Draconis, -0.0185
for beta Draconis and -0.0202 for beta Cassiopeiae (final254.out, G5); his printed sums solved alone give -0.1027
and -0.1828 (D8).

### 3.3 Claim 5: beta Cassiopeiae at 21.13 +- 0.14

Not believable as that star's constant of aberration, and not a sign that the sign is wrong either.

The ranges are plain. By the years drawn again the three long stars stand at 20.064 +- 0.074, 19.845 +- 0.136 and
21.129 +- 0.408 (C2).

No star of the five gives its constant by a plain fit. Gamma Draconis, at the zenith, gives 20.064 where today's is
20.4955: six plain ranges low. What today's constants leave in its reduced readings is a yearly term northward of
+0.517 +- 0.066 on the cosine and +0.432 +- 0.078 on the sine of the Sun's longitude (D2); beta Draconis has +0.678
and +0.201. One yearly term common to the five stars takes the sum of squares of their ten yearly leftovers from
204.6 to 57.2 (D4). This is the low constant of the series which, by your own record, Peters laid to warmth and
Chandler to the latitude. It is not new and I claim nothing for it.

Beta Cassiopeiae's yearly leftover is another: less gamma Draconis's it is -0.369 +- 0.191 on the cosine and -0.994
+- 0.150 on the sine (D3). A second term in proportion to the distance north of the zenith takes the sum of squares
from 57.2 to 14.7: by the degree +0.003 on the cosine and -0.148 on the sine, which is 41.1 millionths of the arc
(D4, D5). But the star itself is in that fit. Without it (D6), the three other stars away from the zenith give by
the degree -0.104 +- 0.062 on the sine and +0.069 +- 0.031 on the cosine. That foretells for beta Cassiopeiae -0.63
+- 0.38 and +0.42 +- 0.19; found, -0.99 +- 0.15 and -0.37 +- 0.19: the sine right in sign and two thirds in size,
the cosine wrong in sign. With that term taken out of its readings the star's constant is 20.476 +- 0.143; with the
term found with the star in, 20.110 +- 0.140 (D7).

So 21.13 is what a star six degrees north of the zenith shows if the arc reads short in summer by a few parts in a
hundred thousand. Busch names the cause himself (his pp. 18-19: "the comparative length ... of the graduated arc to
the radius"), Auwers lays the larger part of his differences from Busch to it, and Chandler (by your record) saw "a
tendency to system ... dependent on the zenith-distance". Auwers's own figure for the star, from 1727-29 with the
warmth allowed, is +0.274 above 20.4451, about 20.72 (machine text). All of this section is an after-look of mine,
made knowing every figure: a pointer and no test.

"The puzzle of that sheet is solved: my 19.75 against Busch's 20.64 was the mirror" holds: the book's 20.705 turned
is 19.805 and the fit gives 19.845.

### 3.4 Claim 1: the nineteen cells, and (ab)

odd254.py tries each kind of fault by program, each with the rate at which chance would give it.

Round figures. Of the 56 cells that are not equal to a tenth, ten differ by a round amount (one digit in the units,
tens or hundreds, within 0.06): +0.99, -60.02, +2.97, -9.99, -70.04, -9.00, +1.02, -1.03, -4.00, +299.95 (E2).
Chance would give about 0.5 of 56. So slips of a digit or of a carry are there in number, among the "near" cells too
(the -70.04 is a (bb) within the sealed band), and "near" is not "rounding".

The -18.10 and +17.90 of gamma Draconis's (b) are not round by that test. They cancel to -0.20 (E3): what a figure
of 18 put to the wrong period's sum would leave, though the counts of both periods are right.

One line read otherwise in his working (n, a or b changed on one line, which moves several sums at once) explains
none of the eleven star-periods that have an odd cell: the best single line leaves 3.06 at the least (E4).

(ab) is the cell that is out: equal to a tenth in 3 of 14 star-periods only (beta Cassiopeiae's last three, of 7, 5
and 2 lines), other in seven. It is "out in the first period of every star", as the draft says (+13.84, +83.77,
+18.60, -55.17, +159.18), and in later ones too (+171.15, +55.59, +130.76). No single product entered with the wrong
sign, left out or entered twice does any of them (0 found; chance alone 0.5; E5); (ab) formed with another a does
none (E6); none is round. I cannot say what they are. That the differences over a second are positive in seven of
eight is what several products of mixed sign entered wrongly would give, and a search of pairs cannot tell that from
chance.

Iota Herculis has five of its nine cells odd ((bb) +299.95, (aa) -36.01, (b) -4.00 among them): its sums are the
worst of the five.

### 3.5 The period years

The cuts that make his counts (claims254.out, F1) fall between 26 December 1730 and 4 January 1731, 22 December 1734
and 2 January 1735, 13 September 1739 and 31 January 1740 for gamma Draconis; beta Draconis and beta Cassiopeiae
agree (29 December 1730 and 8 January 1731; 23 December 1730 and 4 January 1731). Table V's dates being new style, 4
January 1731 is 24 December 1730 of Bradley's own reckoning: the periods are whole years of the NEW style. There are
25, 21 and 1 lines in 1731, so the first cut is not in doubt.

The table's years give his counts. The English text's do not. The German, read as naming the first year of each
period (1727-31, 32-34, 35-39, 40-47), does not (191, 23, 42, 35 for gamma Draconis), and read as naming the last
year it does not (F2). So the German's 1735 and 1740 are the table's cuts and its 1732 is a year late: by the
machine text only, there being no scan of the German paper in the study. The draft's "a year earlier than the years
his p. 10 prints" is right of the English.

### 3.6 Claims 2, 6 and 7

Claim 2. "0.988 to 0.990 of today's northward aberration" is the two Draconis stars (0.9879 to 0.9903 in my run,
S1). Beta Cassiopeiae has 0.9812 to 0.9819, iota Herculis 0.9828 to 0.9853, xi Draconis 0.9829 to 0.9858; the run's
own line M says 0.981 to 0.990. The nutation is 0.972 to 0.975 in mine.

Claim 6 comes out again (214 dates in Busch, 220 in Rigaud, 214 in both, the same figure on 213; S2).

Claim 7. I read the 21 typed lines of the corrections: two headings, two dates and seventeen single figures. None
touches the table of sums or a sign (one is the column "Sum" of a single line of Table V). One of the headings is 18
Camelopardi's. I did not check that eight of the ten on the typed pages are lines your arithmetic check had flagged.

## 4. What his final equations hold

ARITHMETIC ON HIS PRINT AND NO MORE (final254.py). The 22 stars' equations you typed and beta Ursae maj.'s three,
which I typed from his p. 16, are 23 stars (G0); each star's equations are symmetric across the diagonal in 22 of 23
(alpha Persei by 0.03; G1).

Section III. Added, they give his five sums (2) in every figure but two (G2). The coefficient of y' in the second is
138.54; the print has 183.54. The constant of the fourth is -776.22; the print has -780.22. With y, y', y'' taken
out, my sums give 0 = -854.45 + 34292.90 i' + 4146.93 k and 0 = +1372.86 + 4146.93 i' + 254100.13 k; his (3) has
-858.50, 34292.73, 4146.80 and +1372.76, 254099.40 (G3). So he reckoned with 138.54 (the printed 183.54 would give
34863.58: a misprint) and with -780.22 (a slip of 4.00 in adding, or a star's constant printed otherwise than he
used it). Solved, mine give i' +0.0256200 and k -0.0058210 for his +0.0257382 and -0.0058255. So the typed equations
are what he added.

His p. 23 is a second print of each star's last two equations, with his y, y', y'' and the other unknown put in.
Made again from the typed equations, 20 of 23 stars agree; the constants of the equation of i' differ for 35
Camelopardi (-0.272), alpha Cassiopeae (-2.219) and epsilon Ursae maj. (-0.205) (G4).

Section IV. His factors (p. 20, typed by me) agree with the ratios of the two tables of p. 23 to 0.0003 (G6). The
stars' equations added with them give his five weighted sums of p. 21 in all but two figures (G7): the constant of
the second is -41.00 where he prints -33.68 (7.32: gamma Persei's share, -3.65, taken with the other sign would do
it; a made-up difference finds such a star in 0.054 of trials), and the last coefficient, which is 10000.00 more
than his: the coefficients of k in his own second table of p. 23, added, less the Kew part, are 174251.73, and p. 21
has 164251.73. His (5) follows from p. 21 as printed (G8), so both slips went on. Last, his (5) and his Kew
equations added give +283.75 for the second constant where p. 22 prints +274.75: 9.00 more (G9); his printed
solution follows from +274.75.

None of this moves his constant by more than a few thousandths: with the sums added rightly and every sign as he has
it, the weighted equations with Kew give 20.208 for his 20.2116.

The constants turned (G11): the constants of the named stars' equations with the other sign, every other figure as
printed, my additions in place of his.

| turned | section III, plain | weighted with Kew as printed | weighted with Kew turned too |
|---|---|---|---|
| none | 20.137 | 20.208 and 9.215 | 20.203 and 9.237 |
| beta Draconis alone | 19.994 | 20.057 and 9.343 | 20.053 and 9.366 |
| the four typed stars | 20.055 | 20.086 and 9.332 | 20.082 and 9.355 |
| the seven Wanstead stars of the sentence of 1869 | 20.076 | 20.102 and 9.353 | 20.098 and 9.375 |

(The constant of aberration, and the nodding as 8.977 (1 + i').) So the turned signs carry 0.11 to 0.12 of a second
in the constant and 0.12 to 0.14 in the nodding, and both go AWAY from today's 20.4955 and 9.2052. The sign is not
what made his constant low. What the table does not hold: the stars' right equations (their other slips, section
3.4), any allowance for warmth, and whatever is wrong in the sixteen stars not named. It is no corrected constant
and should not be told as one.

Auwers did the same arithmetic for Kew alone: with the constant of Busch's second equation of (4) turned I get
20.2197 and 20.2168 (G10) for his 20.2197 and 20.2167.

## 5. Auwers, 1869

(a) The letter. On the scan (page 694 of the saved file, printed 646) the bracket reads: delta Persei, 18
Camelopardi, iota Herculis, xi Draconis "und" beta Cassiopejae, "so wie ausserdem bei" gamma Persei, BETA Draconis,
and the Kew series of gamma Draconis; "mit verkehrtem Zeichen genommen" (R6). Both machine texts give a copyright
sign for the letter. All four of your typed stars are in the sentence: three among the five of the thirteen he
compares, beta Draconis among the two "besides". Your record of 11:45 reads the same; I read the page before I
opened it.

(b) What in claims 1 to 8 goes beyond him or differs, as far as the pages I read tell (the sentence on the scan; his
pp. 612, 624, 637 and 645 in the machine text).

Beyond him:
- The showing. He says it in a sentence. You show it from the book's own tables, cell by cell (30 of 30).
- The cause. He does not say why those stars. The rule of the last column does, and it goes with his list in the
  fifteen stars seen (section 3.1).
- The census of the other slips in the sums (claim 1), the nodding (claim 4), Rigaud's readings (claim 6) and the
  book's own corrections (claim 7) are not in the pages I read.
- What the turned signs do to the final equations (section 4). He writes that he cannot yet give the Wanstead
  series' own result; he gives the Kew arithmetic only.

Differing from him, or short of him:
- His list is seven Wanstead stars and the Kew series. Three of the seven you have not typed, and of Kew 30 lines of
  64. Claim 3's "four" is four of his seven.
- The stars' constants. His, from 1727-29 with the warmth allowed, as departures from 20.4451 (machine text): iota
  Herculis -0.068, xi Draconis -0.045, beta Cassiopeiae +0.274, that is about 20.38, 20.40 and 20.72. Claim 5 has
  20.35, 19.55 and 21.13 from all Busch's lines with no such allowance. Xi Draconis is three of your plain ranges
  from his.
- He writes that Busch left out 214 of 2165 observations (machine text). Claim 1's "Table V is what his sums were
  made from" stands beside that, but Table V is then not all that Bradley observed, and the reading should not let
  it be taken so.
- His judgment of the whole is harder than the draft's: not one of Busch's results can be said to come from the
  observations (his p. 612, which you have read on the scan).

## 6. What the draft says beyond the run and the two after-looks

- Claim 1: "The 19 look like single slips or misprints". Shown for the round ones; not for (ab), which is seven of
  the nineteen.
- Claim 2: "0.988 to 0.990" (section 3.6).
- Claim 3: "to the hundredth" (section 3.1). The rest is shown.
- Claim 4: "nod against the theory", the plain ranges, beta Cassiopeiae as a witness, and figures told as the book's
  that are the fit's mirror (section 3.2).
- Claim 5: "each star's constant of aberration" with plain ranges (section 3.3).
- Claim 8: "these four stars' terms went into them turned" is now shown by the additions of section 4.
- Claim 9 is wrong as drafted, as you say.

## Findings

1. [REQUIRED] Claims 3 and 9: tell the finding as Auwers's of 1869, made again from the book's own tables for four
   of his seven Wanstead stars, with what is added (the showing, the rule). Name his three other stars and the Kew
   series as his and not tried here.
2. [REQUIRED] Claim 4: strike "nod against the theory" (the book's way gives 8.18 and 7.40 seconds where the rule
   gives 9.77 and 10.55); give the ranges by the years drawn again (0.0366, 0.1097) beside the plain ones; drop beta
   Cassiopeiae as a witness; say that -0.089 and -0.175 are your fit turned, and give the book's own -0.0185 and
   -0.0202 (p. 23) beside them.
3. [REQUIRED] Claim 5: say the figures are plain fits of his lines with no allowance for warmth or for the yearly
   term, with ranges that know nothing of the wandering zero (0.074, 0.136, 0.408 by the years drawn again); do not
   call them the stars' constants. Give Auwers's three beside them.
4. [REQUIRED] The page on the letter staged for the 20th (finding 2 of report 99): Busch's 20.2116 and 9.2320 cannot
   stand there as what the Wanstead series gives. Beside them belong Auwers's judgment and his 20.460 +- 0.063 from
   thirteen stars (your record), and the two explanations of the low constant that your record of the search already
   names as missing from that page.
5. [REQUIRED] Claim 1: say what is shown: ten of the cells not equal are round amounts where chance gives half a
   one; (ab) is out in 11 of 14 star-periods and is not explained by any single fault tried. Take the -18.10 and
   +17.90 out of the list of round amounts.
6. [REQUIRED] Two figures: claim 2's "0.988 to 0.990" is 0.981 to 0.990 over the five stars; claim 3's "to the
   hundredth" is to 0.07.
7. [SUGGESTED] Type delta Persei, 18 Camelopardi and gamma Persei and try them by the sealed program, with a
   forecast written first (mine, from twelve lines: the last column the seconds less the sum; the sums with n =
   reduced less P). The eight stars not looked at would settle whether the two lists are one.
8. [SUGGESTED] If section 4 is used, tell it as arithmetic on his print, with the direction (away from today's
   figures) and no corrected constant; and list his own slips there: 183.54 for 138.54, the 4.00, the 7.32, the
   10000.00 and the 9.00.
9. [SUGGESTED] The period years: say the cuts fall at the new-style new year (between 29 December 1730 and 4 January
   1731), and that the German's 1732 is by the machine text only.
10. [SUGGESTED] His p. 23 as a second print of the stars' equations: three constants differ from pp. 13-15 (35
    Camelopardi, alpha Cassiopeae, epsilon Ursae maj.); worth a look on the scan before eqs.tsv is leaned on for
    those stars.
11. [SUGGESTED] The second Wanstead sheet's line for beta Cassiopeiae: section 3.3 says a plain fit of that star is
    likely to come out high whoever reduced it. Price the line knowing that, and name the term in proportion to the
    zenith distance as the thing that could sink it.
12. [SUGGESTED] The score's telling: keep "6 of 15" without "but for (ab)"; for beta Draconis and iota Herculis
    other sums fail too.

## What I did not check

- The typing of table5.tsv, sums.tsv and eqs.tsv against the scan (your desks' work), beyond what the sums and the
  additions themselves show. The eight stars of Table V not looked at. The Kew lines (30 typed).
- Auwers's paper beyond the one sentence on the scan and the pages named, in the machine text. His table of thirteen
  stars I have from the machine text only. The German paper of 1836 I have from the machine text only. Chandler's
  papers I did not open; what I say of him and of Peters is from your record.
- Whether eight of Busch's ten corrections on the typed pages are lines your check had flagged.
- My after-looks of sections 3.2 to 3.4 were made knowing the result; their ranges are plain unless said.
- The second Wanstead study's folder and Rigaud's registers were not opened.

## Commands and files

All under my folder s254/ (copies of programs and outputs in rep/; pictures and typed tables in work/ only).

- seal254.py -> out/seal254.out: the seal and the sealed program's print (L1 to L7).
- b254.py: my readers of the typed files and my forms of the sheet's rules. score254.py -> out/score254.out: the
  fifteen lines (S1 to S3).
- census254.py -> out/census254.out: the 126 cells and the nodding (C1 to C6, N1, N2).
- claims254.py -> out/claims254.out: the lines' rule and sense (A), the constructions (B), the nodding's ranges (C),
  the yearly leftovers (D), the period cuts (F).
- odd254.py -> out/odd254.out: the odd cells (E1 to E8).
- final254.py -> out/final254.out: the additions and the turned constants (G0 to G12); it reads work/p16.tsv,
  work/p20.tsv and work/p23.tsv, typed by me from the scan.
- scan254.py -> out/scan254.out: what I read on the scans (R1 to R9); it reads work/firstlines.tsv.
- start254.sha, start254.time: the fingerprints of your twenty files at my start.
- Borrowed: my program of report 95 for the stars.

## Closing checks

- The twenty files of yours fingerprinted at my start (11:26:53) are all unchanged at my close. Since my start
  fifteen files have appeared in the study: one under after/, four under lit/aj, four under lit/search and six
  under lit/auwers. Of these I opened the record after/prior2.md, the two machine texts of the volume of 1869
  and one page of its scan; I also saw the two lines of the log that stands beside that scan. Nothing else.
  Nothing of mine lies in your folders, and your program, loaded in my process, left no file there.
- Every figure of this report above the commands was looked up by program (lookup254.py): of 347, eight are not
  found as they stand: -776 and 138 (the -776.22 and 138.54 of section 4, cut by the semicolon after them), 20.38
  and 20.48 (20.3771 and 20.476 rounded), 20.460 and 2165 (Auwers's, from your record and the machine text), 3.4
  (a section's number) and 624 (a page of his).
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report and in rep/: none; no line over 118 columns; the names pass gave an empty
  total.
- No process of mine is running; my error files are empty. The pictures of the scan pages and the tables I
  typed from them are in work/ only.

Counts: REQUIRED 6, SUGGESTED 6. Finished 12:02 UTC, 16 December 2026.

FINISH 12 (REQUIRED 6, SUGGESTED 6)
