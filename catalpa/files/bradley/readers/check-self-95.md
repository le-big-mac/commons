# check-self-95: Bradley's two tables of 1728, a design read before the seal

START 07:19 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The signs, the calendar and the passage are right. I made them again my own way on his dates (the old style by the
> Julian calendar's own count, aberration from the Earth's velocity as a vector, nutation carried through the
> ecliptic), and your program agrees with mine to 3 seconds of time in the passage, to the fifth decimal in the unit
> aberration and to 0.03 second in the bend. I find nothing in the program that would print a wrong figure: I let
> the real run's lines go through on a made-up table in a folder of mine, twice, and every figure came back as
> planted. But the sheet is not ready for the seal, for four things that cost a sentence or a line each. The rule
> "by A and by L" hides a fixed number: by the dates alone K by L stands 0.38 above K by A for eta Ursae Majoris, so
> B8 is really "K by A between 19.8 and 20.42". Reckoning A supposes his yearly change equal to the modern chord:
> for eta his own printed 20 against the chord's 19.68 is worth 0.09 in K, and a straight line fitted beside the
> bend costs almost nothing. His own sentence that the dates are a choice ("most proper for my present Purpose") is
> not in your record, and picking sinks B7 with the bend there (5 in a hundred in my world) while it draws K to his
> own constant. And the list of what was seen leaves out one term of B6 and what the guard's three days mean for B5.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority.
- Nothing is reckoned on his figures: my reader of the typed table drops the two columns as it reads. I read his
  figures in your notes and on the two pages of the scan, as you allowed.
- I did not run `check` as a command, because it writes into your folder. I loaded your program as a module in a
  process of mine and called its functions on dates and on made-up tables. For item 6 I pointed its home at a folder
  of mine that holds a made-up table (his dates, my figures in both columns) and a made-up list, and let the real
  run's lines go through there. It wrote nothing in your folders.
- A slip of mine: the first dry run showed me the word of line B4 (holds or fails), which the dates alone fix. I
  masked it at once and do not give it here; its figure I did not see. And while thinking about the seasons I
  reckoned one star's swing roughly in my head (alpha Cassiopeiae). So my read is not blind on B4 and not wholly on
  B6. No size of either is in this report or in my outputs.
- I avoid two words in my files. Quotations are in plain letters.
- Pictures of two pages of the scan are in my work folder only; what I read is in out/scan248.out.

## 1. Signs and calendar (your item 1)

- Signs: right. In the scan (pp. 656 and 658) the first table is "how much more Southerly" from the farthest north,
  the second "how much more Northerly" from the farthest south. By my reckoning the unit aberration northward for
  gamma Draconis is +0.9618 on 7 September 1727 and -0.9688 on 7 March 1728 (old style); for eta -0.9036 on 17
  January and +0.8770 on 17 July 1728. So minus for table G and plus for table E, as coded.
- Calendar: right. All 29 dates by the Julian calendar's own day count stand 11 days behind the new style. "1728" is
  set over January in the print. The guard made again gives +3 and +0 days, as yours.
- Passage, one date my own way: gamma Draconis on 7 March 1728 old style passes at local hour 6.11 with the Sun's
  longitude 357.89. Over all dates and four readings of the calendar your passage and mine differ by 2.9 seconds of
  time at most, the unit aberration by 0.00000, the bend by 0.031 second at most.
- Which day: the passage falls within an hour of noon or midnight on 3 dates of table G (6 December, 5 June, 15
  June) and on 5 of table E. If he wrote the day reckoned from noon, the morning passages move a day and the others
  do not (table G from 28 December to 5 June). Your "a day either way" brackets that for K. Finding 10.

## 2. Reckoning A, and L (your item 2)

- A is a fair reading of the kind of thing that is left (the bend: -0.51 to +0.58 for G, -0.46 to +0.67 for E by
  mine). It supposes more than the letter says: that his yearly change is the modern chord through two instants.
  Whatever he was off by stays in his figures as a straight line. By the dates alone a line of 1 second a year moves
  K by A by +0.102 (G) and +0.278 (E), and f by -0.20 and -0.38.
- For eta the letter prints his yearly change, 20 seconds (p. 659, in your record). The modern chord is -19.68. If
  his allowance was 20.0 a year a line of +0.32 stands in his figures, K by A is 0.09 too high and f 0.12 too low.
  If it was 19.5 or 20.5, K is off by -0.049 or +0.230. The chord is not firm either: it runs from -20.10 to -19.59
  as its first day is moved within two months, it is -19.87 without the fortnightly and monthly terms, and a
  least-squares line over the year would be -20.34: in K at most 0.185.
- For gamma Draconis the same things are small: the chord -0.07, from -0.22 to +0.38, in K at most 0.047.
- So yes, for eta there is a plainer reading that differs by about a tenth: the bend put in AND a straight line
  fitted beside it. It costs little. For a scatter of one second the standard error of K goes from 0.399 to 0.412
  (G) and from 0.488 to 0.550 (E); that of f from 0.68 to 0.72 and from 0.79 to 0.88. In my worlds it brings f back
  to 0 and 1 whatever line is left in. Finding 2.
- L is coded as the draft's words say (nutation whole, the star's motion, no precession). Your slow part and mine
  agree to 0.017 second. On a made-up table your K by L is 19.925 and 20.379 where mine is 19.921 and 20.383.

## 3. Lines that hang on one another (your item 3)

- "Held only if by A and by L" is coded for all seven lines the amendment names (B1, B1b, B2, B2b, B3, B8, B9).
  Read, and seen at work: with 20.6 planted, B8 fails with K by A 20.602 and by L 20.979.
- What the sheet does not say: the difference between A and L is fixed by the dates. K(L) - K(A) is -0.079 for G and
  +0.38 for E. The leftovers by L are those by A plus a fixed set of numbers (root mean square 0.195 and 0.401,
  largest 0.40 and 0.81), because L leaves in a straight line (for eta -1.37 a year) that his allowance took out. So
  B8 is "K by A between 19.8 and 20.42", B1 "between 19.88 and 20.8", B1b "K by A above 20.45". A fail of B8 or B9
  by L alone would say nothing of him. Finding 1.
- B7 is the same statement as "f above one half". It follows from the algebra, and the two never disagree in my
  worlds. So B7 and f are one piece of evidence, not two. Finding 5.
- B2 holding makes B2b hold. B1b can hold without B1 only above 20.8. The draft says both, near enough.
- B3 cannot fail unless the dates are new style, as the draft says. The guard has all but shown it already.
- B4 is fixed by the dates alone: any run of the program on any table prints its answer.
- B5 hangs on the phase of his column, and the guard's three days bear on it. Finding 4.

## 4. The made-up worlds for B7 (your item 4)

- The false-alarm rate is rightly reckoned. Mine (4000 worlds each, my own reckoning): with no bend 7.6 to 23.9 in a
  hundred for G and 12.1 to 27.4 for E. With the bend 74.8 to 92.2 and 74.3 to 89.0. By arithmetic, with no bend,
  7.9 to 23.4 and 11.3 to 26.7. Your 79 and 14 are within the chance of 400 worlds.
- Worlds in which B7 passes with no bend more often than that: none of weight. His allowance half a second a year
  too small: 21.9 (G) and 30.2 (E) in a hundred against 17.4 and 20.9 at scatter 0.75. A scatter that wanders, with
  a memory of 20 to 90 days: 14.7 to 21.6. The zero date: nothing. Rounding alone: f +0.06 and -0.07. Every date a
  day late: f moves by -0.064 and -0.147.
- The world that matters runs the other way. His p. 656, read in the scan: "I will therefore make Choice only of
  such as are most proper for my present Purpose". If the printed figure is the one of several nearest his
  hypothesis, then WITH THE BEND THERE B7 holds in 42.5 (G) and 43.1 (E) in a hundred with two to a date, and in 4.9
  and 6.4 with five. And K by A comes out 20.119 and 20.409 where the world has 20.4955: K with nothing put in goes
  nearly to his own constant in both tables, and the bend's multiplier then pulls A apart. Finding 3.
- The ranges printed for K and f suppose errors that do not hang together. With a memory of 45 days the true spread
  of K for G is 0.436, where leftovers of 0.59 would have the program print about 0.25. Finding 6.

## 5. Line B6 (your item 5)

- The amplitude function is right: yours (72 steps in the year) against mine (every day), the eight stars, 0.017
  second at most. I print no size.
- Identities: six of the seven stand by name in my own reading of the catalogue (HR 5191, 854, 1017, 168, 6536,
  1708). HR 2123 has no name in its line (HD 40873). My memory says what yours says, which is one kind of witness
  twice. What the letter adds: the star passes 0.04 degree from the zenith and stands farthest north on 2 March old
  style ("about the Beginning of March"). The three neighbours fit his words as well, as you say.
- Seasons: for six of the seven the season he names holds the modern farthest point. For alpha Cassiopeiae the
  modern farthest north is 1 December old style, four weeks before his "about the End of December". Finding 9.

## 6. The program (your item 6)

- The dry run: 96 lines, twice. On the made-up table every K and every leftover your program prints agrees with my
  own fit of the same figures to 0.011 at most (my bend has ten terms of nutation, yours 31): all five reckonings,
  both tables, the new-style part (6 lines, the right ones), the 18 1/4 part (1 line, table E's, with the figure of
  16 April changed), the two day-shifts, the list (seven differences and both root mean squares as planted) and the
  twelve lines.
- Your check does not go through `other_stars` or the filters of `real`. They work, by the dry run. Finding 7.
- `made_up` carries his "by the hypothesis" column into every made-up table, and `report` reckons on it (the figure
  of B5 and the constant that column asks for) and throws the result away unseen. Finding 4.
- For eta K(P) - K(A) is +5.4798 by the dates alone, so the run will print a K near 25 or 26. Finding 8.

## Findings

1. [REQUIRED] Say in the sheet what "by A and by L" does, since the dates fix it: K(L) - K(A) is -0.079 (G) and
   +0.38 (E), and L's leftovers carry a fixed 0.195 and 0.401. Give the bounds as they then are (B8: K by A from
   19.8 to 20.42), price B8 and B9 knowing it, and say how a fail by L alone will be told.
2. [REQUIRED] Say that A supposes his yearly change equal to the modern chord, and add, told beside A for both
   tables, the bend with a straight line fitted (K, leftovers, the line, f). For eta add his own 20 (p. 659). After
   the seal either would be an after-look, and for eta they differ from A by about a tenth in K.
3. [REQUIRED] Put his sentence of p. 656 into the record, and say before the seal how a choice bears: a fail of B7
   or B7b will not be told as "the bend is not there", and a K near his own constant may be his hypothesis coming
   back. A sign to print, weak with these ranges: K with nothing put in near 20.25 in both tables while K by A
   stands apart.
4. [REQUIRED] The record of what was seen and run. (a) The check printed twice the modern amplitude for the faint
   star, 19.34, and his figure is 19: one of B6's seven terms is seen. (b) The guard's three days bear on B5: a
   column that runs a day off the modern reckoning leaves 0.25, two days 0.49, three days 0.74, and 0.5 is asked.
   The farthest north in LATITUDE falls on 6 September old style, a day from the date he names. (c) The sentence "No
   reckoning on his figures has been made" is true of what was seen, not of what ran: give `made_up` a made-up third
   column, or say it as it is. (d) SEEN.md stops before the check was run.
5. [SUGGESTED] Say that B7 is "f above one half", and give the rates' ends by more worlds: 74.8 to 92.2 and 74.3 to
   89.0 with the bend, 7.6 to 23.9 and 12.1 to 27.4 without.
6. [SUGGESTED] Say beside each range that it supposes independent errors. A sector whose error wanders over weeks
   makes K's true spread nearly twice what the leftovers say.
7. [SUGGESTED] Let the check go through `other_stars` with a made-up list and through the filters of `real`, and let
   the run write its lines as it goes: a crash near the end would lose a sealed run's output.
8. [SUGGESTED] Small things in the output: mark P as not a reading for eta (it will print a K near 25); say that B5
   is judged on table G alone.
9. [SUGGESTED] Alpha Cassiopeiae: decide now whether it is told beside the count by the dates of his words, as tau
   Persei is. And say that HR 2123 stands on memory, the zenith and the season, not on the catalogue's name.
10. [SUGGESTED] In the two day-shift lines print f as well as K: a day late moves f by -0.064 (G) and -0.147 (E).

## What I did not check

- His figures in any way; the typing beyond reading compare.out and decisions.tsv; the doubtful 18 1/4 in the scan.
- Busch and Rigaud; the two searches; desk.py, gather.py and the seal's mechanics.
- The sizes of B4 and B6, kept unseen on purpose.
- The star catalogue against a second catalogue: my places of the two stars from memory agree with its lines to half
  a second, and that is a model's memory.

## Commands and files

In my folder s248 (each run as one process, one thread, low priority):

- star248.py -> out/star248.out: my own reckoning on his dates (S0 the two stars, S1 the calendar and the hours of
  passage, S2 one date and the guard, S3 what the dates alone fix, S4 your program held to mine, S5 the list's
  stars: names, seasons, the amplitude function).
- worlds248.py -> out/worlds248.out: my made-up worlds (W0 the sheet's rates, W1 his allowance off, W2 a scatter
  that wanders, W3 picking, W4 small things by arithmetic).
- dry248.py -> out/dry248.out and, with 20.6 planted, out/dry248b.out: the real run's lines on a made-up table in
  work/fake (a masked copy of what it printed is in work/).
- extra248.py -> out/extra248.out: the two date-only figures beside B5.
- scan248.py -> out/scan248.out: a record of what I read on two pages of the scan.
- mkrep248.py, wrap248.py, lookup248.py, close248.py: this report.
- start248.sha, start248.time: the fingerprints of your 10 files at my start.

## Closing checks

- The 10 files of yours that I fingerprinted at my start (the sheet, held-to-scan.md, prior.md, SEEN.md, the
  program, check.out, the typed table, compare.out, decisions.tsv and the star program): all 10 unchanged at my
  close. No file appeared or changed in the study's folder during my read. Nothing of mine lies in your folders,
  and your program, loaded in my process, left no file there.
- Every figure of this report above the commands was looked up by program (lookup248.py): of 157, three are not
  found as they stand: two bounds made by adding a fixed difference to the sheet's (19.88 and 20.45; the 20.42 is
  made the same way) and the number of this report.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. The pictures of the scan pages, the made-up table and
  the masked copy of the dry run are in work/ only. My outputs print no size for B4 or B6.

Counts: REQUIRED 4, SUGGESTED 6. Finished 07:42 UTC, 16 December 2026.

FINISH 10 (REQUIRED 4, SUGGESTED 6)
