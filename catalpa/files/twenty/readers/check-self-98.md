# check-self-98: Bradley's own reduction of gamma and beta Draconis, a design read before the seal

START 09:31 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The columns, the unit and the sign of the two distances are right: I read the heads and Rigaud's note on pp. 302
> and 309 in the scan, the reduced column is what Bradley went on from, and my own reckoning of the screw gives your
> figure (33.6151 seconds a revolution, his 33.62 within 2 parts in 10,000). On his dates your program and mine
> agree to 3 seconds of time in the passage and to 0.02 second in every regressor, and your self-check, run in a
> folder of mine, prints your check.out line for line. The sheet is not ready for the seal, for four things. The
> program reads the signs of his two corrections the wrong way round: with the signs as the print has them it gives
> line W6 a root mean square of 26.7 and a FAIL, and your made-up tables cannot show it because they build the signs
> to suit the program. Line W1 picks the civil day whenever the Sun's longitudes were reckoned for noon of the date,
> whichever day he observed in. The rule for the flagged lines is coded against its own wording: the four lines left
> out are the ones whose reduced figure is vouched for, the two kept are the doubtful ones. And neither range sees
> an error of the zero that lasts across years: it goes into v, not into K or f.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority.
- I fitted nothing of his and set none of his figures against a modern reckoning. What I used of the typed table:
  dates, marks, flags, which cells are empty, the signs of his corrections by month, and the ten flagged lines held
  to their own arithmetic. One thing touches your line: the two round means in your SEEN.md (near 80 and near 156)
  add to 236, and the two dots with today's places ask for about 235 (section 1). That is a sum of two constants,
  done in my head, and says nothing of K, v or f.
- Your program was loaded as a module in my process. For the self-check its home was pointed at a folder of mine
  with a copy of the typed table. It wrote nothing in your folders. `real` was not run.
- Rigaud's volume: I opened PDF pages 432 and 439 only. The observing books stay shut.
- I avoid two words in my files. Quotations are in plain letters.

## 1. The columns, signs and unit (your item 1)

- Read in the scan (p. 302): "gamma Draconis south of 38 25", and the first line, 19 August 1727: 72,6 then 71,8
  then 0,3 and 18,0 and 89,5, then 9,0 and 80,5. Rigaud's note: "the quantity measured by the micrometer", 2 rev.
  4,6 at 34 seconds a revolution, "in the ratio of 34 to 33,62, which gives 71,8". On p. 309: "beta Draconis north
  of 37 30", first line 165,5 then 163,7 then 1,2 and 18,7 and 146,2, then 9,0 and 155,2.
- So north is minus gamma's column and plus beta's: right. A check that needs none of his figures: the two dots
  stand 55 minutes apart, and by today's places the stars stood 234.7 seconds more than that apart in 1727 and 190.0
  in 1747. Both distances are therefore counted outward from the dots, and their sum must fall by about 2.2 a year.
- "The data are the reduced column": right. His corrected figure follows from the reduced one in all but four lines
  of the two tables.
- The screw: sound. By my own reckoning the two stars' apparent declinations differed by 3489.83 seconds on 14
  September 1747 new style, less refraction 58 minutes 8.8, which is 33.6151 seconds a revolution. His 33.62 is
  1.00015 of it.
- One sentence of Rigaud's note is not in your record: "The first five columns are entirely in Bradley's
  handwriting, and the sun's longitude is all written by his nephew John Bradley". Line W1 reads the nephew's
  column. Finding 9.
- The signs of the corrections, read in the same lines: for gamma the aberration is ADDED in August (plus under its
  head) and the nodding TAKEN OFF in 1727. For beta the other way. By the typed table gamma's aberration carries a
  plus in every line of July to November. This is where the program goes wrong. Finding 1.

## 2. The fit (your item 2)

- The split of the nodding is right: the node alone (the terms in the node and twice the node), twice the Sun's
  longitude (with the anomaly or the node beside it), the rest put in whole. Yours and mine agree on his dates to
  0.003 second (node), 0.008 (Sun), 0.019 (rest: I carry ten terms, you 31).
- Can K, v and f be told apart? Yes. By the dates alone, gamma Draconis: K with v -0.04, K with f +0.42, v with f
  -0.10. Beta Draconis: -0.09, +0.35, -0.10. What v hangs with is the fitted line (-0.63) and the constant (+0.72).
  For a scatter of one second the standard errors are K 0.0963, v 0.0124, f 0.1547 (gamma) and 0.1057, 0.0135,
  0.1815 (beta).
- What is left out. K takes any yearly error at its own size: a yearly term of 0.1 second moves K by 0.106 at the
  worst phase, f by 0.005 at most. A twice-yearly term of 0.1 second moves f by 0.174 at the worst.
  - The elliptic part of aberration is in u as a constant. The yearly term of the nodding is in the rest. Neither
    passes into K.
  - Refraction with the seasons: nothing for gamma (0.04 second in all). For beta, 0.93 degree from the zenith, a
    yearly swing of 3 in a hundred is 0.028 second, in K at most 0.030.
  - What cannot be put in: the yearly wander of the latitude (about a tenth of a second today), the same for both
    stars. And for beta Busch's own two causes (pp. 18 to 19, machine text): refraction, and "the temperature of the
    upper and lower rooms, through which the Sector passed", which changes the arc against the radius. A tenth of a
    second of either is a tenth in K, and no range sees it. Finding 5.
- Precession's bend about its own straight line is -0.03 to +0.12 second. Left to a bare line it would move v by
  +0.0047. Putting it in is right. The "0.4" of the amendment is the departure from the first year's tangent.

## 3. Line W1 (your item 3)

- The modern Sun is good to a minute. The program's elements and Newcomb's of 1900 (from my memory) differ by 0.02
  minute at most on his dates, and the March equinox of 1728 falls 0.03 hour from that of 2000 carried back by 272
  mean years. Neither has the planets' pulls (a quarter of a minute) or the nodding (0.3 minute).
- The count is rightly coded: 23 morning lines in the first twelve months, as your check has it.
- The trouble is in what the count is taken to mean. On those 23 lines the Sun moves 57 to 61 minutes between the
  two passages, but only 1 to 28 between the civil-day passage and noon of the date, and 29 to 60 between noon of
  the date and the day-from-noon passage. So longitudes reckoned for noon of the date stand nearer the civil-day
  passage on every line, WHICHEVER day he observed in. W1 then fails, and the program takes the civil day for every
  fit. Your own check shows it (noon of the date nearest in 23, the day from noon nearer in 0). Finding 2.
- A fourth instant: yes, noon of the NEXT day (the noon that ends the day from noon, and the nearer noon to a
  morning passage). It stands 1 to 28 minutes from the day-from-noon passage. It changes no word of W1, only what is
  learned. The passage a day earlier is 59 minutes the other way and would show in the medians.
- The afternoon and evening lines tell passage from noon without any doubt of the day: print the medians for them
  too.
- What hangs on the day, by the dates alone: read by the wrong day, K comes out 0.059 off and f 0.049 (gamma), 0.036
  and 0.103 (beta), and the leftovers gain 0.124 second.

## 4. S and the lines that hang on it (your item 4)

- S, W2, W3, W4 and W4b are told as one forecast in the sheet. The program prints them as five words; the tally is
  yours to keep to.
- W4b is S with a narrower band. By the dates alone "the standard error of f under 0.15" is "leftovers under 0.969 a
  line". With Busch's 0.7824 it would be 0.121. It adds nothing that S and a scatter you have seen do not give.
- W6 cannot hold as the program stands (the sign). Once mended it cannot fail on what the sheet fears: a column made
  by his rule gives 0.030 read by the right day, 0.126 to 0.138 by the wrong one, 0.062 to 0.129 if the Sun is taken
  at noon of the date. All are under 0.3.
- W7 cannot fail on the shape of his rule: 9.0 times the sine of the node from the star's right ascension, in
  tenths, leaves 0.076 against the modern nodding (0.4 is asked), with a multiple of 0.985.
- W1b nearly follows from W1: with 23 lines W1 needs 18, which leaves 5 at most for the civil day, and W1b allows 4.
- No line is shut out by the dates.

## 5. The ranges (your item 5)

Worlds of mine on his dates (0.8 second a line, 300 tables each, gamma Draconis; beta goes the same way).

| the world | v: true spread | standard error | years drawn again |
|---|---|---|---|
| errors that do not hang together | 0.0110 | 0.0099 | 0.0101 |
| a step of half a second at the start of 1732 | 0.0188 | 0.0099 | 0.0109 |
| a zero that wanders, 0.2 second a year | 0.0242 | 0.0101 | 0.0134 |
| each year a zero of its own, 0.3 second | 0.0160 | 0.0104 | 0.0160 |

- An error that lasts across years goes into v. K and f hardly feel it (f: true spread 0.121 to 0.138 in all four
  worlds, the standard error 0.124 to 0.130).
- By algebra, a step of half a second from the first day of 1730, 1731 or 1732 moves v by +0.0230, +0.0219 or
  +0.0165, and leaves 0.08 to 0.13 second in the leftovers, which nobody would see. A zero that sags by half a
  second in the middle of the twenty years moves v by -0.0234.
- The plain standard error sees none of it. The years drawn again see a zero that is new each year, and not a step
  or a wander, where v's true spread is about twice what either range says.
- Busch gave the line of collimation a constant in each of four periods (1727 to 1731, 1732 to 1735, 1736 to 1740,
  1741 to 1747: his p. 10, machine text) and found the last three 0.1692, 0.1303 and 0.3264 second from the first
  (his p. 23). With his four periods free the standard error of v for one second goes from 0.0124 to 0.0231, and K
  and f do not move (0.0965, 0.1554). Finding 4.
- The spread over years drawn again is a plain spread of 300 drawings. Of 20000 drawings 53 hold none of the five
  full years and 425 only one. It runs a tenth above the truth for K and f (0.085 for 0.076, 0.137 for 0.127).

## 6. The starred lines and the flags (your item 6)

The flags are coded as the second amendment's second sentence has them, and against its first ("a line is used if
its reduced figure stands"). The ten lines held to their own arithmetic:

- The four CORRECTED-OFF lines (left out): in each the reduced figure IS the measured one times 33.62 over 34
  (within 0.02 to 0.04). What misses is his next step, by 0.20, 0.40, 0.90 and 0.20. Their reduced figures stand,
  vouched for by their source.
- The two MEASURED-MISPRINTED lines (used): the reduced figure is 0.17 and 0.96 from what the measured one gives.
  That his next step goes on from it shows only that he went on from it. Whether the print's measured figure or his
  reduction slipped cannot be told from the line, and in one of them it is a whole second.
- The two MEAN-OFF lines (used) and the unfinished one (left out, his own "er." beside it): fair. Finding 3.

## 7. The program (your item 7)

- The signs of his corrections. In the print, for gamma Draconis, corrected = reduced + aberration when the star
  stands north (August), and mean = corrected - nutation in 1727, when the nodding carries the star south. So the
  northward aberration is MINUS (north-sign) x (its sign) x (his figure), and the nodding likewise. The program has
  plus for both. Your made-up tables give gamma's aberration a minus in all 169 lines of August and September and
  the nodding a plus in all 34 lines of 1727, the reverse of the print, so the check passes (W6 0.029). The same
  table with the print's signs, through your report: "multiple -19.980", "multiple -0.970", and "W6 FAILS ... rms
  26.733". W7's word is not touched, its multiple is. Finding 1.
- Nothing else found. No line lacks a reduced figure, so the amendment's "times 33.62/34" never comes into play. No
  sign of the zodiac is carried wrongly in his Sun's column (no step of his column is more than 4 degrees from the
  days between). The run's second half (from 1732) can say little: for one second K 0.296 and f 0.493.

## Findings

1. [REQUIRED] The signs of his two corrections in the program (the two lines that build his aberration and his
   nodding northward): turn both, build the made-up signs as the print has them, and hold the check to the first
   lines of pp. 302 and 309.
2. [REQUIRED] Say before the seal which day the fits use when noon of the date is the nearest instant, since the
   count then says nothing of the day and the program falls to the civil day. Add noon of the next day, and print
   the medians for the afternoon and evening lines.
3. [REQUIRED] The flags: use the four lines whose reduced figure follows from the measured one, and star the two
   where it does not (or use all six and tell both). Make the rule and its wording one.
4. [REQUIRED] v's ranges: say that neither sees a step or a wander of the zero, and fix now, as told beside, the fit
   with Busch's four periods each with a constant. After the seal it would be an after-look.
5. [SUGGESTED] Say with K that it takes any yearly error one for one, and name the three that cannot be put in (the
   latitude's yearly wander, and for beta refraction and the rooms' warmth, in Busch's words).
6. [SUGGESTED] Say that W4b is S with a narrower band, that W6 and W7 cannot fail on the day or on the shape of his
   rules, and that W1b nearly follows from W1.
7. [SUGGESTED] Print the middle two thirds of the drawings beside their plain spread.
8. [SUGGESTED] Say what hangs on the day: 0.059 in K and 0.049 in f for gamma, 0.103 in f for beta.
9. [SUGGESTED] Put Rigaud's sentence on the nephew's hand into the record and the program's head.
10. [SUGGESTED] "Bends by some 0.4 second": say from the first year's tangent. About its own line it is 0.15.
11. [SUGGESTED] Mark the run's second half (from 1732) as saying little of K and f.
12. [SUGGESTED] The sum of the two distances against the dots and today's places (235 falling to 190) is a check of
    sign and mark that the run could print.

## What I did not check

- The typing (I read compare.out and decisions.tsv, and two lines of the scan).
- The four columns of arguments in the print (the node among them): they are not typed.
- Busch in his scan for the two passages I quote from the machine text.
- desk and gather beyond the flags, the signs and the Sun's column. The seal's mechanics.

## Commands and files

In my folder s251 (each run as one process, one thread, low priority):

- data251.py -> out/data251.out: T1 empties and flags, T2 the signs of his corrections by month, T3 his Sun's column
  held to its own step.
- flags251.py -> out/flags251.out: the flagged lines held to their own arithmetic.
- design251.py -> out/design251.out: P1 counts, P2 the fit's standard errors and correlations, P3 what is left out,
  P4 the Sun and the instants, P5 his two corrections made up by his rules, P6 the screw and the dots, P7
  precession's bend.
- worlds251.py -> out/worlds251.out: V1 steps and bends by algebra, V2 the four worlds, V3 the drawings of years.
- extra251.py -> out/extra251.out: X1 Busch's four periods, X2 your program against mine on the dates, X3 your
  report on a made-up table with the print's signs.
- day251.py -> out/day251.out: the wrong day, by the dates alone.
- check251.py -> out/check251.out: your self-check run in work/own.
- scan251.py -> out/scan251.out: a record of what I read in the scan.
- mkrep251.py, wrap251.py, lookup251.py, close251.py: this report.
- start251.sha, start251.time: the fingerprints of your 11 files at my start.
- Borrowed: star248.py of report 95.

## Closing checks

- The 11 files of yours that I fingerprinted at my start (the sheet, SEEN.md, the program, the gathering and
  screw programs, check.out, screw.out, compare.out, decisions.tsv, the typed table and the star program): all 11
  unchanged at my close. One file appeared in the study's sheet folder during my read (by its name a record of
  what was known before); I did not open it. Nothing of mine lies in your folders, and your program, loaded in
  my process, left no file there.
- Every figure of this report above the commands was looked up by program (lookup251.py): of 178, eighteen are
  not found as they stand: twelve figures of the print written with its commas (they are in out/scan251.out),
  three round figures (190, 235, 236), the 300 tables of my worlds, the Sun's 59 minutes a day, and the number of
  this report.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. The pictures of the two scan pages and my copy of
  your typed table are in work/ only.

Counts: REQUIRED 4, SUGGESTED 8. Finished 09:53 UTC, 16 December 2026.

FINISH 12 (REQUIRED 4, SUGGESTED 8)
