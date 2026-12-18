# check-self-102: the second Wanstead sheet (the other nine stars), a design read before the seal

START 12:04 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The sense is right for every one of the nine, on every date used. By the headings, Busch's assumed polar distances
> for 1730 and today's places, with no figure of the nine tables, the side in your file agrees with the reckoning on
> all 1533 lines of the eleven stars that lie more than 3 seconds from their marks; three lines of alpha Cassiopeiae
> lie nearer. A whole star on the wrong side would give K -21 and still pass S2; a side wrong on part of a star's
> dates shows in that star's leftovers (4 to 15 where 1.1 is right) and in nothing else the program prints. It
> should print more, the slope of his aberration column among it. The design answers its question: with the real
> instrument's yearly terms and the step put into the worlds, N1, N2 and N9 still hold for the nodding (39 or 40 of
> 40) and for nothing else. But a yearly cause does touch these fits, through the uneven seasons: at the sizes of
> reports 99 and 101 it moves the four's f by -0.16, the same days by -0.11 and the rival's g by +0.26, and N3 then
> holds in 29 to 36 of 40. A free yearly term for each star takes that away for a tenth more spread. What could hide
> or feign the nodding in N2 is a twice-yearly term in proportion to the zenith distance, or one that goes with
> twice the hour of the passage; N2 and N9 lean on Capella, six degrees from the zenith. N4 is hardly a forecast now
> (Busch 19.17, Auwers 19.24), and N6 pulls against N7 with two of its ten constants known. For f the years drawn
> again are the honest range, uncertain themselves by half.

## What I kept to

- No network; I wrote only under my folder; one process, one thread, low priority.
- I did not open two/data/reduction2.tsv, two/type/typed/ or the desks. Your program's own loader read the file in
  my process with his columns dropped, as "two.py check" does (t255.py asserts that no line carries a reduced
  figure). I did not run two.py as a command, because its check writes into your folder: I loaded it as a module and
  called its fitting functions (joint, same_days, single, years_again, solve) on made-up readings of mine. Nothing
  of mine was written into your folders. No fit of the nine stars was made.
- compare.out, which you named, prints the lines that do not obey their own arithmetic with their figures; I saw
  fourteen of them in passing.
- The sizes of the instrument's terms in my worlds are those of my reports 99 and 101. The second of them came from
  Busch's lines of five stars, beta Cassiopeiae among them: that star's real readings are in those sizes.
- My interest: the same-days test and the term in proportion to the zenith distance are my own suggestions.

## 1. The sense of each star's column

northward = side x reduced, the side from the heading by date: I find it right for all nine.

The trial (sense255.py) uses no figure of the nine tables. Busch's assumed polar distance of each star for 1730 (his
headings, read for reports 100 and 101; his p. 18 for the 35th of the Camelopard and gamma Ursae Majoris) less
today's mean polar distance at the start of 1730 is one smooth thing over the eleven stars: -98.65 seconds at the
zenith and -1.164 for a degree north of it, and what is left is 1.9 at the largest (X1, X2). So the stars are the
right ones (HR 2123 among them, and the mark of 32 30 for epsilon Ursae Majoris), and each star's first side is
right: a star read south for north would stand out by twice its distance from the mark, 26 seconds for alpha
Cassiopeiae, 56 for tau Persei and more for the others. With that, today's reckoning (mean place, nodding,
aberration) puts every line on a side of its mark, and I held it to the side in your file (X4 to X6):

- agree 1533 lines, disagree 0; 3 lines lie within 3 seconds of the mark (all alpha Cassiopeiae's);
- alpha Cassiopeiae changes side in the file after its lines of 27 September 1729, 11 December 1729 and 19 June
  1730, the reckoning standing at +5 then -0, -9 then +14, +12 then -30 seconds south there; tau Persei after 31
  January 1730 (+7 then -8); alpha Persei after 11 July 1734 (+22 then -57);
- within 10 seconds of the mark: alpha Cassiopeiae 11 lines, tau Persei 7, alpha Persei none.

The flags (X7): 963 lines without, 10 MEAN-OFF, 5 CORRECTED-OFF, 1 starred; none is starred for its side, so no
line's own arithmetic speaks against its heading.

A by-product you did not ask for: -1.164 for a degree is not the refraction's sign (that would be +1.02 for a star
north of the zenith). The arc reads the zenith distances long by a second or two in the degree. It bears on nothing
here but the word "warmth".

What the run would show if a side were wrong (more255.py, U1; twenty worlds each, the sheet's kind). The program
takes northward = side x reduced, so a line on the wrong side stands wrong by twice its distance from the mark.

| what is wrong | the star's K | its leftovers | largest leftover | f of the nine | f of the four |
|---|---|---|---|---|---|
| nothing (alpha Cassiopeiae's figures) | 20.08 | 1.13 | 3.0 | +1.02 | +1.08 |
| tau Persei: four lines after the change still south | 17.37 | 6.24 | 38.3 | +0.92 | +0.93 |
| tau Persei: four lines before the change north | 20.49 | 4.09 | 14.9 | +0.93 | +0.77 |
| alpha Cassiopeiae: the three lines of June 1730 north | 18.28 | 4.27 | 24.1 | +1.00 | +1.04 |
| alpha Cassiopeiae: all 11 lines within 10 seconds wrong | 18.06 | 4.27 | 15.7 | +1.11 | +0.95 |
| alpha Cassiopeiae: its first date a month late (3 lines) | 19.98 | 1.12 | 3.0 | +1.00 | +0.95 |
| alpha Persei: three lines after the change still south | 16.40 | 15.32 | 74.2 | +0.87 | +0.88 |
| beta Cassiopeiae: the whole star south | -21.11 | 1.34 | 3.7 | +1.10 | +0.99 |

So: a side wrong on part of the dates is plain in that star's leftovers, unless the lines lie within a second or two
of the mark, where it does no harm. A whole star wrong is plain in K (and in a line of -39.58 seconds a year, which
the program does not print) but passes S2 with leftovers of 1.34. And in each case the joint fits go on with the
star in them: S2 counts stars, it does not take one out.

Should the program print the slope of his own aberration column on today's northward aberration? Yes, and three
things more, all before a line is judged (finding 2).

## 2. The design against its question

Your check's figures come out again in my own loop through your functions: with the nodding, joint f +1.02 (spread
0.13), the four +1.04, g +0.01, the same days +1.00; with the instrument -0.39, -0.92, +1.00, +0.00; with nothing
+0.02, -0.04, -0.01, +0.01 (worlds255.out, V1).

### 2.1 What the fits answer to each term that is not in your worlds

Exact, the term alone with no scatter (P1):

| the term | f of the nine | f of the four | g | same days |
|---|---|---|---|---|
| the rival itself (g 1) | -0.401 | -0.918 | +1.000 | +0.001 |
| yearly, common, 1 second on the cosine of the Sun's longitude | +0.191 | +0.087 | +0.363 | +0.001 |
| yearly, common, 1 second on the sine | +0.012 | -0.039 | +0.145 | -0.004 |
| yearly, 0.15 a degree north of the zenith, cosine | +0.095 | +0.060 | +0.137 | +0.051 |
| yearly, 0.15 a degree, sine | +0.063 | +0.143 | -0.022 | +0.114 |
| a step of the zero of 1 second at the start of 1731 | +0.001 | +0.041 | +0.013 | +0.000 |
| twice-yearly, common, 0.3 on the cosine of twice the longitude | +0.211 | +0.477 | -0.527 | -0.000 |
| twice-yearly, common, 0.3 on the sine | -0.002 | -0.180 | -0.022 | +0.001 |
| twice-yearly, 0.05 a degree north, cosine | -0.186 | -0.354 | -0.108 | -0.204 |
| twice-yearly, 0.05 a degree, sine | +0.052 | +0.097 | -0.014 | +0.023 |
| by the hour of the passage, 0.5 on the cosine | +0.010 | -0.010 | +0.102 | +0.080 |
| by the hour, 0.5 on the sine | -0.024 | -0.011 | -0.051 | +0.004 |
| by twice the hour, 0.3 on the cosine | -0.189 | -0.465 | -0.253 | +0.054 |
| by twice the hour, 0.3 on the sine | +0.032 | +0.232 | -0.187 | +0.168 |

The yearly terms get into the twice-yearly columns because the stars were not taken evenly round the year (P2). Tau
Persei has no line with the Sun between 0 and 90 degrees of longitude, the 35th of the Camelopard none between 0 and
180; gamma Draconis has 160 of its 312 between 90 and 180.

### 2.2 The instrument as reports 99 and 101 found it

The yearly term common to the stars (+0.545 on the cosine, +0.371 on the sine), the term by the degree north of the
zenith (+0.003 and -0.148) and the step of -1.25 at 1731, together and alone (Q1):

| | f of the nine | f of the four | rival: f and g | same days |
|---|---|---|---|---|
| all three | +0.047 | -0.158 | +0.152 and +0.260 | -0.112 |
| the common yearly term alone | +0.109 | +0.033 | +0.209 and +0.252 | -0.001 |
| the term by the degree alone | -0.060 | -0.140 | -0.050 and +0.025 | -0.111 |
| the step alone | -0.001 | -0.052 | -0.007 and -0.016 | +0.000 |

None of them passes for the nodding or hides it. But they are of the size of your plain ranges: the common yearly
term (the low constant) leans g towards "the instrument" by a quarter, and the term by the degree takes a seventh
off the four and a ninth off the same days. The step does nothing. With the zero free by calendar year the nine's f
is shifted by -0.062 and g by +0.228: the year constants do not cure it.

A single star's own f is worse (Q2): for all three terms tau Persei +0.52, eta Ursae Majoris +0.53, the 35th of the
Camelopard +0.35, alpha Persei +0.32, Capella -0.48. The f printed star by star are no evidence for those stars.

### 2.3 Worlds: do the lines still tell?

Forty worlds of each kind (V1); "as found" has the three terms of 2.2 added to your kind of world.

| world | joint f | the four | g | same days | N1 | N2 | N3 | N9 |
|---|---|---|---|---|---|---|---|---|
| the nodding, your worlds | +1.02 | +1.04 | +0.01 | +1.00 | 40 | 40 | 40 | 39 |
| the instrument, your worlds | -0.39 | -0.92 | +1.00 | +0.00 | 0 | 0 | 0 | 0 |
| nothing, your worlds | +0.02 | -0.04 | -0.01 | +0.01 | 0 | 0 | 0 | 1 |
| the nodding, as found | +1.03 | +0.82 | +0.23 | +0.87 | 40 | 40 | 36 | 39 |
| the instrument's twice-yearly error, as found | -0.35 | -1.09 | +1.29 | -0.13 | 0 | 0 | 0 | 0 |
| nothing, as found | +0.03 | -0.14 | +0.22 | -0.08 | 0 | 0 | 0 | 0 |
| the nodding, as found, the zero walking 0.25 a month | +1.05 | +0.81 | +0.22 | +0.87 | 39 | 40 | 29 | 40 |
| nothing, as found, the zero walking 0.25 a month | +0.05 | -0.19 | +0.24 | -0.11 | 1 | 0 | 1 | 0 |
| nothing, and twice-yearly 0.05 a degree (sine) | +0.06 | +0.08 | +0.02 | +0.02 | 0 | 2 | 0 | 0 |
| nothing, and by twice the hour 0.3 (cosine) | -0.19 | -0.46 | -0.23 | +0.13 | 0 | 0 | 0 | 2 |

So N1, N2 and N9 keep telling the nodding from the instrument and from nothing. N3 is the line that can fail for a
wrong reason: g carries the low constant's yearly term (+0.22 to +0.24 with nothing twice-yearly there), and a zero
that walks within the year doubles g's spread (0.27 for 0.13). The amendment's "N1, N2, N3, N9 hold in all thirty"
is true of worlds that lack what the instrument has.

### 2.4 A free yearly term for each star

In place of K u alone, the cosine and the sine of the Sun's longitude for each star (more255.py, jointx and
same_days_x, my own variants of your two functions). The answer to the three terms as found becomes +0.011 (the
nine), -0.031 (the four), +0.002 and -0.023 (the rival's f and g), -0.001 (same days) (Y1): the step's share is all
that is left. It costs a tenth more spread in your worlds: 0.15 for 0.13 (the nine), 0.23 for 0.20 (the four), 0.19
for 0.17 (same days), g the same (Y2). In the worlds with the instrument as found and a walking zero the four come
back at +1.01 for +0.86 and the same days at +0.96 for +0.88. K is given up in those fits; the sheet's question is
f.

It does not help against the two things below.

### 2.5 What could hide or feign the nodding

- A twice-yearly term in proportion to the zenith distance (the warmth's second harmonic, or anything of the arc's
  that goes twice round in the year). 0.05 second a degree on the cosine, a third of the yearly term's size, takes
  0.35 off the four, 0.20 off the same days and 0.19 off the nine; the rival does not catch it (g -0.108) and a free
  yearly term does not touch it (Y1: -0.431, -0.226, -0.197). With the other sign it adds as much. It would take
  near 0.14 a degree to feign the whole nodding in the four from nothing.
- A term that goes with twice the hour of the passage (day and night warmth): 0.3 second takes 0.47 off the four or
  adds it, and does little to the same days (+0.054, +0.168), since the two stars of a pair pass twelve hours apart.
  N9 is safe from it; N2 is not.
- Both lean on Capella. It has 222 of the four's 402 lines and 73 of the 129 shared days, and stands 5.89 degrees
  from the zenith, where the others of the four stand at 2.71, 0.05 and 0.04. The four without Capella answer the
  rival with -0.798 and come back at +1.02 (spread 0.18) with the nodding, but they take +0.387 from the yearly
  terms as found (extra255.out, H1, H2). The same days without Capella (56 days) come back at +1.02 with a spread of
  0.28, and held between 0.5 and 1.5 in 38 of 40 worlds with the nodding and 1 of 40 with nothing (H4).
- The three stars near the zenith by themselves (tau Persei, the 35th of the Camelopard, eta Ursae Majoris) are no
  clean test either: they answer the rival with -0.056, and the yearly terms as found with +0.495 (H1).

## 3. The lines

- N7 (beta Cassiopeiae above 20.6). I leave your price and your naming of what could sink it. Two things beside it.
  It is a replay more than a forecast: the same registers gave 21.13 in Busch's lines, and in my worlds the sheet's
  fit and a fit of Busch's kind differ for this star by +0.04 (spread 0.07) or -0.00 (0.12) (Z1). And with the terms
  of 2.2 the sheet's own fit gives it +0.48 (Q2), which with the others' -0.45 and -0.51 is the 21 against 20 that
  the Busch study showed: so "above 20.6" asks of the sign and of nothing else.
- N8 (four of the five always-south stars within 0.35 of Busch's print). Still a fair yardstick of the handling, not
  of the sky: both leave the warmth out and both have the same registers. Busch's five figures are those of his p.
  23 by my arithmetic (names255.out, A3). In my worlds the two ways of fitting, by themselves, keep at least four of
  five within 0.35 in 59 of 60 (your worlds) and 52 of 60 (as found, the zero walking) (Z2). The real difference
  will be wider: for gamma and beta Draconis your first sheet stands 0.20 and 0.12 from Busch's print (the second
  turned; report 99), which is two to four of my worlds' spreads; he left lines out by a rule of his own, and his
  sums hold slips. So 0.50 is fair. A miss by one star may be his arithmetic. Capella is in N8 and in N4.
- N4 (Capella under 19.8, at 0.50). Priced before two things that SEEN now holds: Busch's sums are right-signed for
  a star counted south (19.17), and Auwers's own figure for Capella is 19.24. It is hardly a forecast.
- N6 (far lower than near). Of its ten constants two are the first sheet's (19.98 and 19.75, both "near") and one is
  all but known (beta Cassiopeiae, "far", at 21.1 if N7 holds, where Busch's table, on which the line was priced,
  had 19.38). So N6 pulls against N7. It can also hold for a wrong reason: with the terms of 2.2 and no difference
  in the sky, the five far stars' K shift by -0.20 on the mean and the five near by +0.11 (Q2: tau Persei +0.29 and
  the 35th of the Camelopard +1.01, the two taken in half the year only).
- N3: see 2.3. Its price of 0.40 is about right for the worlds with the instrument in them; say why.
- S2 passes a star whose side is wrong throughout (section 1), and does not take a failing star out of the joint
  fits.
- N1, N2, N9, N5: I found no wrong reason beyond section 2.5.

## 4. The ranges for f

Thirty worlds with the nodding (worlds255.out, R1, R2):

| | true spread of f | plain | years drawn again (least to greatest) | stars left out (width) |
|---|---|---|---|---|
| the nine, your worlds | 0.122 | 0.112 | 0.135 (0.078 to 0.211) | 0.152 |
| the four, your worlds | 0.160 | 0.157 | 0.174 (0.104 to 0.346) | 0.210 |
| the nine, as found, the zero walking 0.25 a month | 0.183 | 0.138 | 0.218 (0.124 to 0.379) | 0.353 |
| the four, the same | 0.183 | 0.196 | 0.311 (0.177 to 0.531) | 0.684 |

- In your worlds all three are honest. When the zero walks within the year the plain range is a quarter short for
  the nine (f further from 1 than twice the range in 6 of 30 worlds, against 1 for the years drawn again).
- The years drawn again are right on the mean and uncertain in a single run by half either way: most lines lie in
  the first four years (P2: to the end of 1730, 94 of alpha Cassiopeiae's 107, 168 of Capella's 222), so few years
  carry the draw.
- No range knows of a lean: the four's f stands at +0.843 in the last two rows, not at 1.
- So: quote the years drawn again as the range, the plain one beside it, and say of the first that it is good to a
  factor of one and a half.

## 5. SEEN.md: what makes a line no forecast

- N4 and N6, as in section 3. N7 by your own word.
- "The twice-yearly lines are not touched by a yearly cause" (SEEN, last paragraph) and "which touches K and not f"
  (the sheet, what would change my reading) are not true of these fits (section 2.2).
- The five rows of Ursa Major in Auwers's table can be named by Busch's figures beside them, which are those of his
  p. 23 less 20.4451: in the table's order beta, psi, gamma, epsilon, zeta (names255.out, A1, A2). So Auwers has
  +0.162 for gamma and -0.069 for epsilon Ursae Majoris, two of your nine, where Busch has -0.597 and -0.872. Eta is
  not among his thirteen. Having read this you have seen it; it belongs in SEEN.
- The typists' replies of pp. 316 to 321 passed before your eyes line by line (alpha and beta Cassiopeiae whole, 78
  lines of Capella). I do not think a K or an f can be read off so; it is for you to say.

## Findings

1. [REQUIRED] A yearly cause does touch f and g here. Strike "which touches K and not f" and SEEN's sentence; put
   the worlds with the instrument's terms beside the amendment's thirty; and tell beside every joint fit and the
   same days the same fit with each star's yearly term free (section 2.4). Say before the seal which of the two the
   lines are judged by.
2. [REQUIRED] Guards for the sense, printed star by star before any line is judged: the slope of his own aberration
   column, with its sign, on today's northward aberration (for the three stars that change side, by both ways of
   reading the sign after the change); the line (seconds a year) beside K; the largest leftover and the count beyond
   three times the root mean square; for those three stars, K from the lines before and after the change. And let
   the program refuse a negative K, since S2 does not.
3. [REQUIRED] A star that fails S2's bar stays in the joint fits as the program stands. Say in the sheet what is
   done with it (named in the fit's line, and the fit told with and without it).
4. [REQUIRED] N4: re-price it knowing Busch's 19.17 and Auwers's 19.24, or mark it as known; name that it shares
   Capella with N8.
5. [REQUIRED] N6: mark that two of its ten constants are known and a third nearly, that it pulls against N7, and
   that the yearly terms alone can make it hold.
6. [SUGGESTED] Name in "what would change my reading" the two things of section 2.5, and that a hold of N2 or N9
   that is lost when Capella is left out is no hold. Print the same days without Capella.
7. [SUGGESTED] Do not read the f printed star by star for tau and alpha Persei, the 35th of the Camelopard and eta
   Ursae Majoris: say so beside them.
8. [SUGGESTED] The ranges: section 4's last point.
9. [SUGGESTED] N8: keep the price; say that it tries the handling and that a miss by one star may be Busch's.
10. [SUGGESTED] Put the names of Auwers's five rows into SEEN.
11. [SUGGESTED] The seal's list: the first sheet's program and data, the star program and the catalogue, the
    gatherer, the decisions and the typings, as the Busch seal had them.

## What I did not check

- The typing and the gathering of the nine tables, and the file itself beyond its dates, sides and flags.
- That Busch's assumed polar distances are what I took them for: nine I read on the scan or in your typed headings
  for reports 100 and 101, two are his p. 18 places by the machine text.
- The day line N5 and the first sheet's machinery (reports 98 and 99).
- Whether the real instrument's terms are what my worlds suppose. Their sizes are after-looks of mine on five of
  Busch's stars; the zero's walk of 0.25 a month is a guess.
- I did not run "two.py check" itself; its printed figures came out again in my loop with other draws.

## Commands and files

All under my folder s255/ (copies of programs and outputs in rep/).

- t255.py: loads two.py as a module, the tables without his columns, and builds the stars' reckoning.
- sense255.py -> out/sense255.out: the sides by the headings and today's places (X1 to X7).
- worlds255.py -> out/worlds255.out: the answers to each term (P), the instrument as found (Q), the worlds (V), the
  ranges (R).
- more255.py -> out/more255.out: wrong sides (U), the free yearly term (Y), N8's yardstick (Z).
- extra255.py -> out/extra255.out: groups of stars, and the same days without Capella (H1 to H4).
- names255.py -> out/names255.out: the rows of Auwers's table named (A1 to A3); it reads my typed table of report
  101.
- start255.sha, start255.time: the fingerprints of your eleven files at my start.

## Closing checks

- The eleven files of yours fingerprinted at my start (12:04:34) are all unchanged at my close, and no file
  has appeared or changed under the Wanstead study since. Nothing of mine lies in your folders; your program,
  loaded in my process, wrote nothing.
- Every figure of this report above the commands was looked up by program (lookup255.py): of 321, nine are not
  found as they stand: 19.24 (20.4451 less 1.209), 402 (the four's lines added), 78 (two pages' counts added),
  four section numbers (2.2 to 2.5), 98 (a report's number) and this report's own number.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report and in rep/: none; no line over 118 columns; the names pass gave an empty
  total.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 5, SUGGESTED 6. Finished 12:21 UTC, 16 December 2026.

FINISH 11 (REQUIRED 5, SUGGESTED 6)
