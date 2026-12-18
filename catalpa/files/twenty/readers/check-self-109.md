# check-self-109: how Busch's aberration column was made

START 15:26 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Every figure below is mine, from the programs kept under ~/night/check/s262, unless it is marked "yours".
My interest: the claim grew out of two remarks of mine (reports 107 and 108), so I would like it to be true;
and one figure of report 108 needs a correction, which is finding 1.

## Verdict (to quote)

> The claim stands. I typed gamma Draconis's column of Table IV from my own crops before opening yours: all
> 38 values, 38 changes in a day and 38 variations in ten years are the same as yours, and so are the 24
> fractions of his p. 8; my typing held to itself leaves 0.0008 at the most. His aberration column of Table V
> for gamma Draconis is his Table IV entered with the date and the year's fraction, a day taken off in
> January and February of the leap years, and nothing more: root mean square 0.039, within 0.01 in 222 of
> the 291 rows and within 0.02 in 271 (yours 272). By the rule of the Tabulae Regiomontanae (g' = 0.9655 and
> i) it is within 0.02 in 33 rows (0.228), and no other entry I tried comes near: the date without the
> fraction 0.139; the argument turned into sidereal days 0.135; half a day later or earlier 0.109 and 0.093;
> the passage in the day from noon 0.228. Eta Ursae Majoris, whose g' is 0.79, is the same: 126 of 149 rows
> within 0.02 by the date and fraction, 8 by Bessel's rule. Your reading of Bessel's p. XXXII is right, and
> his own example on the next page settles what a table like Busch's asks: for alpha Lyrae "Tabulae
> Argumentum = observationis diei + 1,061", of which 0,994 is g'. Busch says on his p. 7 that his rule for
> the argument "is also the same as that explained in Tab. Reg." and on p. 9 that for Table IV "both the
> explanation and example in the Tab. Reg. are exactly to the same effect"; he nowhere names g'. No reading
> makes the date and fraction alone right for his table: Table IV is today's aberration at the table's own
> instants to 0.001 (0.233 at the star's passage), and it comes out of his own formula with the one table of
> the Sun's longitude that he prints for all stars. So "was made without the star's part of a day" is shown,
> and "left out" may be said if his two sentences are quoted beside it; why he did so may not. Of the 20 rows
> not given to 0.02, 15 are small (14 of them where the column changes by more than a quarter of a second a
> day: December, January and June) and 5 larger: one entered a day early, two carried forward from the row
> before, one with two digits turned, one I cannot name. Auwers, as far as I searched and read, says nothing
> of how Busch reckoned his aberration or nutation. One correction of mine to report 108: the cut "0 to 12
> hours" there is by today's right ascensions; in 1730 beta Cassiopeiae stood at 23.9 hours, and by the
> places of the time the two halves give 20.52 (15 stars) and 20.18 (8 stars), not 20.53 and 19.93.

## What I kept to

No network. One process at a time, low priority, Python -I -B, the three thread variables set before numpy.
I wrote only under ~/night/check/s262 and this file; I edited nothing of yours and ran none of your programs.
The order: I rendered page 49 of the first copy of Busch, cut my own crops, typed gamma Draconis's column,
the 24 fractions of his p. 8 and eta Ursae Majoris's column, wrote and ran my program, and only then opened
column4.py (its text, for the typed lists), column4.out, column3.out and fractions.out. On the scans I read:
Busch's pp. 7, 8 and 9 whole; his Table IV, p. 13 of the tables, two columns; Bessel's p. XXXII whole and the
upper part of p. XXXIII. The rows of Table V are read by my module of report 106 from your typed tables.

## 1. The typing

Mine against yours (rows262.out, M1, M2): the 38 values, the 38 changes in a day and the 38 variations in ten
years are all the same; the 24 fractions are all the same.

Mine held to itself (col262.out, S1): a smooth curve through the 38 values (four harmonics of the sidereal
year) leaves a root mean square of 0.0004 and at the most 0.0008; the printed changes in a day stand from the
curve's slope by 0.0012 (root mean square) and 0.0021 at the most. So no digit of the values is wrong by as
much as two in the last place. Three digits are broken in the print and I read them by their shape (9.548 on
20 May, 13.818 on 6 November, 4.948 on 6 December); the curve bears all three out.

His fractions are what you say (F1): his fraction plus the beginning of the year, in days after noon of 31
December at Greenwich (the Sun's mean longitude with its aberration being 280 degrees), a whole day taken off
in the leap years, is +0.0003 on the mean and never more than 0.0010 from nought.

## 2. The entries

gamma Draconis, 291 rows of Table V (col262.out, E1; interpolated through the values and the changes in a
day at both ends of the step; what is left is his column less the table's figure):

| entry | root mean square | rows within 0.02 | within 0.01 |
|---|---|---|---|
| the date and the fraction, a day off in January and February of leap years | 0.039 | 271 | 222 |
| the same without that day off | 0.065 | 262 | 218 |
| Bessel's rule: the first and g' = 0.9655 and i | 0.228 | 33 | 17 |
| g' without i | 0.193 | 33 | 17 |
| the date alone, no fraction | 0.139 | 112 | 72 |
| date and fraction turned from solar days into sidereal | 0.135 | 51 | 31 |
| the passage in the day from noon (date, fraction, hours after noon; sidereal) | 0.228 | 33 | 17 |
| the date as a civil day (half a day later) | 0.109 | 52 | 30 |
| the civil day's midnight (half a day earlier) | 0.093 | 60 | 30 |

Yours for the first, the third and the fourth: 0.039 (272 rows), 0.225 (33), 0.193 (33). The one row between
us in the first is the way of interpolating (yours through four rows, mine through two with their slopes).

How exactly. Within 0.005 in 147 rows, within 0.01 in 222, within 0.02 in 271; the largest 0.38; the mean of
the differences +0.0015 (E2). The leap years: in their Januaries and Februaries (12 rows) the entry without
the day off gives none to 0.02 and leaves 0.280; with it, 9 of 12 (E5). So he took the day off: say so, for
"the date and the fraction alone" is not quite the whole of it. A constant let into the argument comes out
at -0.038 +- 0.004 day, and a part growing with the year at +0.012 +- 0.006 (E3): three quarters of an hour,
0.01 second at the most. I have not found what it is; it is of the size of his rounding.

His way of interpolating. A straight run from the nearest row by its change in a day gives 154 rows to 0.02;
with the change of the change let in, 265; through values and slopes, 271. So he used second differences,
as a rule.

The 20 rows not given to 0.02 (rows262.out, R1, R2, R6):
- 15 differ by 0.021 to 0.055; 14 of them fall where the column changes by more than 0.25 a day (twelve in
  December and January, two in June), each as if the argument were a tenth of a day off, thirteen of them
  less. That is the small constant above and the rounding, at the seasons where a tenth of a day is 0.03.
- 5 differ by more: 1 January 1729 (+0.34) is the table a day earlier, to 0.00; 27 March 1730 (-0.09) and 3
  October 1730 (+0.11) are the table carried forward from the row before by its change in a day alone, to
  0.01 each; 21 February 1728 has -17.95 where the table gives -17.59: two digits turned; 15 October 1729
  (+0.38) I cannot name.
By years (R3): 1727-28 80 of 85 rows, 1729-30 71 of 81, 1731-35 51 of 54, 1736-47 69 of 71.

## 3. Bessel's rule, Busch's words, and whether the date and fraction alone can be right

Bessel, p. XXXII, read on the scan. The table "immediate valere pro 18h 40' temporis siderei ejus meridiani,
pro quo Epocha mediae Longitudinis Solaris sit = 280"; for another meridian "Argumentum erit Dies reductus";
for another sidereal time g there is to be added (g - 18h 40')/24h, "quae semper positive et < 1 erit
sumenda", that is g' = (g + 5h 20')/24h "omisso die integro"; and because the common day begins at the Sun's
culmination and the table's at the culmination of the point at 18h 40', "Arg. = Diei reducto + g' + i, ubi
i = 0 ab initio anni usque ad tempus, ubi A.R. Solis = g, postea vero = +1". For a star on the meridian:
"erit g = alpha". You have all three right.

What "dies reductus" is I take from his example on p. XXXIII, not from his definition, which I did not read:
for alpha Lyrae at Koenigsberg in November and December 1828, "g' = 0,994 (i erit = 0 ...)", "Tab. I et II
diei reductionem suppeditant = +0,067. Itaque habebimus Tabulae Argumentum = observationis diei + 1,061".
So the reduced day is the day of the observation with the year's and the place's reduction added: Busch's
"fraction by which the date of the day of observation is to be corrected".

That example is more than a rule: it is Busch's Table IV in small. Bessel advises (p. XXXII, foot) not to
interpolate his general table but to compute the star's own corrections "pro iis temporis momentis, pro
quibus quantitates A, B etc. data sunt in Tabula", "ex qua facili interpolatione desideratam ephemerida
derivare poterimus pro ipsis Culminationis momentis"; he then prints such a small table for alpha Lyrae at
the table's days and enters it with the day of the observation + 1,061.

Busch's own words, pp. 7 to 9, read on the scan:
- p. 7 (of Table II): "Following the example of Tab. Reg., the year is supposed to begin when the sun's mean
  longitude = 280. The rule for computing the argument for entering the table is also the same as that
  explained in Tab. Reg.;" p. 8: "for which reason it will not be repeated here. The following table
  contains the fraction by which the date of the day of observation is to be corrected".
- p. 8: "The sun's longitudes used in computing" the solar nutation, "and which have also been used in
  computing the Aberration, were communicated to me through the kindness of professor Bessel", with a "Table
  of the Sun's Longitude" for 1730 and 1750 at the 38 days of the tables.
- p. 9: "Table IV. ... has been computed by assuming values of" the star's place and the obliquity "for 1730
  as well as 1750 ... On this subject also I need not enter into further detail, as both the explanation and
  example in the Tab. Reg. are exactly to the same effect."
He says the rule is Bessel's and the table is made after Bessel's example. He does not name g' or i, gives no
table of g' for his stars, and does not say that anything is omitted. His phrase for what corrects the date
names the fraction only.

Can the date and fraction alone be right? Only if Table IV held each star's aberration at its own passage
on the table's days. It does not, by two checks:
- Against today's aberration (col262.out, T1, T2; a constant and a slope free): at the table's own instants
  his Table IV for gamma Draconis leaves 0.001 (slope 20.270, constant +0.059); at the star's passage, g' of
  a sidereal day later, 0.233; the instant that leaves least is +0.00 from the table's own. Yours, without
  the constant: 0.059 and 0.243; your 0.059 is that constant, the part of today's aberration that goes with
  the Earth's eccentricity and that his formula has not.
- By his own formula and his own Sun (rows262.out, T3): the formula of his p. 9 with seven of his printed
  longitudes of the Sun for 1730 and the star's place for 1730 from my catalogue gives his Table IV to 0.015
  for gamma Draconis and 0.009 for eta Ursae Majoris. One table of the Sun serves all the stars: it cannot
  be at each star's passage.
Your check is sound; with the constant free it is sharper than you tell it.

One reading comes near, for Draco only, and I name it so that it is not found later against the claim. If
(g - 18h 40')/24h were taken as it stands and not made positive, gamma Draconis would get -0.0345 of a day,
and the constant I find in its argument is -0.038 +- 0.004. The same would follow if the dates were civil
days and the star passed in the morning. But eta Ursae Majoris would then get -0.2105 and has -0.020 +-
0.010 (half262.out, H3); and the dates are days from noon. So it is a chance agreement in one star.

So the column stands 0.9655 of a sidereal day before gamma Draconis's passage, all the year. Against noon of
the date it is the same for every star: at noon when the year begins and a day before noon when it ends
(which is what reports 107 and 108 found without knowing why). Before the passage it differs by star, by g':
from 0.22 of a day for beta Cassiopeiae to 0.95 to 0.97 for the four stars at 18 hours (H2).

## 4. A second star: eta Ursae Majoris (g' = 0.7895)

Typed by me from the same page (work/table4eu.tsv); held to itself, 0.0008 at the most. 149 rows of Table V:
date and fraction (with the leap-year day off) 0.052, within 0.02 in 126 and within 0.01 in 87; Bessel's rule
0.258, 8 rows; g' without i 0.185, 8 rows. The constant in the argument -0.020 +- 0.010. His Table IV at the
table's own instants leaves 0.007 (constant +0.264), at the passage 0.164.
The rows not given are more here: 23, of which 14 by more than 0.055. Four are the table a day earlier or
later, three the table carried forward from the row before (the run of 22 to 29 June 1734 among them), and
seven I cannot name; four of those seven are autumn rows of 1738, 1741 and 1745, all above the table by
0.15 to 0.35. The rows beside them in the same months of other years are given to 0.01 (R4, R6).

## 5. What may be said, and what Auwers says

May be said:
- "For gamma Draconis and eta Ursae Majoris, Busch's aberration column is his own Table IV entered with the
  date and the year's fraction (a day less in January and February of leap years), and without the star's
  part of a day, g', and the day i, which the rule of the Tabulae Regiomontanae adds." That is shown.
- "His text says the rule is that of the Tabulae Regiomontanae" with the two sentences of pp. 7 and 9, and
  Bessel's "observationis diei + 1,061" beside them. With those quoted, "left out" is fair: it is left out
  of the rule he says he follows. Without them it is your judgment of what he should have done.
- "So his column is reckoned for a moment up to a day before the star crossed": g' of a sidereal day.
Not to be said:
- Why (a slip, a choice, a misreading of Bessel). Nothing I read shows it.
- "For all 23 stars" as shown from his table: two columns are typed. Your column3.out speaks for sixteen
  stars against today's aberration, and it would speak more plainly with a constant for each star (the part
  by the eccentricity is +0.26 for eta Ursae Majoris and is most of the 0.239 you have left there).
- Anything of his nutation columns: Tables II and III go by the same days and, by his words, the same rule;
  I did not try them.
- That this is what made his constant short: report 106 has the two reckonings 0.04 apart.

Auwers. A search by words is not a reading, so both:
- Searched (search262.out) in the machine text of his paper, 2886 lines: no line with "Tab. Reg", "Argument",
  "Sternzeit", "Sonnenl...", "Tafel IV", "Datum", "Mittag", or a fraction of the day; one line each with
  "Tabulae" and "Reductionstafeln" (both his own tables of 1869), with "buergerlich" (the days of his Kew
  table are given as Molyneux has them, "theilweise buergerlich gerechnet") and with "astronomischer
  Rechnung" (the days of his equations for gamma Draconis at Kew). 20 lines name Busch; I read each with
  its neighbours in the machine text. They concern the value of a turn of the screw (his p. 614), the Kew
  observations Busch shut out (p. 624), the screw's factor and the turned signs (p. 637, note), and the
  Wanstead results (pp. 644 to 646).
- Read on the scan: pp. 612 and 646 (for report 108) and p. 645 (for report 103). Nothing there on how Busch
  reckoned the aberration or the nutation.
So: I found nothing; pp. 613 to 644 I have not read on the scan.

## 6. A correction to report 108

In check261.py I wrote that my module's right ascensions are today's and your print's are for 1730. It is
the other way round: my module holds the places of 1730 (beta Cassiopeiae 23.9 hours), your looks.out has
today's (0.2 hours). The figures of report 108 for "the 16 at 0 to 12 hours" and "the 7 at 12 to 24 hours"
are right for the cut you made, which puts beta Cassiopeiae in the first half. By the places of the time it
belongs to the second (half262.out, H1):

| cut | first half | second half |
|---|---|---|
| today's hours (report 108; yours) | 16 stars, 911 lines: 20.526 +- 0.093 | 7 stars, 1042 lines: 19.929 +- 0.140 |
| the hours of 1730 | 15 stars, 812 lines: 20.521 +- 0.102 | 8 stars, 1141 lines: 20.178 +- 0.078 |

(The figures are by the reckoning at the passage, E; the ranges are the fits' own.)

The first half is over today's value either way. The second is 0.57 short with seven stars and 0.32 short
with eight: beta Cassiopeiae's 99 lines move it by a quarter of a second. A sentence that gives "20.53 and
19.93" for two halves of the sky should say which hours it cuts by, or give both.

## Findings

1. REQUIRED. The page's two halves of the sky (20.53 and 19.93) are by today's right ascensions. Say so, or
   cut by the places of 1730 (20.52 for 15 stars, 20.18 for 8). The fault of the label was mine (section 6).
2. REQUIRED. If "left out" is used, quote Busch's p. 7 and p. 9 and Bessel's example beside it; otherwise
   say "was made without". Do not say why.
3. SUGGESTED. Say that the entry takes a day off in January and February of the leap years (without it 0 of
   those 12 rows come out); "the date and the year's fraction alone" drops it.
4. SUGGESTED. Tell the check of Table IV with its constant free (0.001 against 0.233), and add the second
   check: his formula with his one table of the Sun's longitude gives Table IV to 0.015.
5. SUGGESTED. Tell what the 20 rows are (section 2): 15 small ones, 14 of them at the seasons of fastest
   change; one a day early; two carried forward; one with digits turned; one unnamed.
6. SUGGESTED. A constant of -0.02 to -0.04 day is left in the argument in both stars; unexplained and
   immaterial, but it is there.
7. SUGGESTED. In column3.py let each star have a constant (the part of today's aberration by the
   eccentricity) before the instants are compared.
8. SUGGESTED. Say "two stars typed" where the table itself is the witness, and that eta Ursae Majoris has
   seven rows of 149 that no rule I tried gives.
9. SUGGESTED. Of Auwers say "nothing found by a search of the machine text and on the four pages read".

## What I did not check

- The other 21 columns of Table IV, and Tables II and III (the nutation).
- Bessel's definition of the reduced day (his p. 16 and his Tables I and II): I took it from his example.
- That the rows of Table V are days from noon: taken from the earlier reports.
- Busch's pp. 1 to 6 and 10 on; whether he speaks of g' elsewhere in the book.
- Auwers's pp. 613 to 644 on the scan.
- The second copy of Busch for the three broken digits.
- Why the column of 21 February 1728 has -17.95: I did not look at that row on the scan of Table V; the
  typed row is yours.

## Commands and files

Each program is run as: nice -n 15 PYTHON -I -B ~/night/check/s262/NAME.py (one at a time).

- col262.py -> out/col262.out (needs numpy): F0, F1 the fractions; S1 the typing held to itself; E1 to E5
  the entries; T1, T2 Table IV against today's aberration; for gamma Draconis and eta Ursae Majoris.
- rows262.py -> out/rows262.out (needs numpy): M1, M2 my typing against yours; R1 to R6 the rows not given;
  T3 Table IV by his own formula and Sun.
- half262.py -> out/half262.out (needs numpy): H1 the two cuts of the sky; H2 g' star by star; H3 the
  reading that comes near for Draco.
- search262.py -> out/search262.out: the word search of Auwers's machine text.
- lookup262.py -> out/lookup262.out: every figure of this report looked up.
- work/table4gd.tsv, work/table4eu.tsv, work/fractions.tsv: my three typings from the scan (not in rep/).
- start262.sha, start262.time: your thirteen files' fingerprints at my start.

## Closing checks

- Your thirteen files fingerprinted at my start (the record of the scans, fractions.py, column4.py and
  column3.py with their outputs, the scans of Bessel, Busch and Auwers with Auwers's machine text, the two
  typed tables): all thirteen unchanged at the close.
- Files of yours that appeared since my start, none of which I opened: column5.py, starsE.py, table4.py and
  chandler2.py with their outputs, two search records, and two pictures under look/.
- Lookup: 180 figures in the report above "Commands"; 11 not found as they stand: three of Bessel's read on
  the scan (0,994; +0,067; 1,061), two years (1750, 1828), the report's number and five page numbers.
- Lines over 118 characters: 0. Characters outside ASCII: 0 in the report, programs, outputs and typings.
  The sweep for harness paths, web addresses and identifiers: 0. The two words I avoid: 0.
- The names pass on rep/ and on the whole folder: clean.
- rep/ holds 13 files: five programs, five outputs, the two start files and this report; no picture and no
  typing. work/ holds my crops of the scans and my three typings.
- Nothing of mine is running.

Counts: REQUIRED 2, SUGGESTED 7. Finished 15:43 UTC, 16 December 2026.

FINISH 9 (REQUIRED 2, SUGGESTED 7)
