# check-self-104: the rest of Busch's Table V (all 23 stars), a design read before the seal

START 12:42 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The sense is right with four forms. By the sky alone (each star's place for 1730 against its heading; no line of
> the eighteen read) a star south of its mark has the polar distance's sense and a star north of it the reading's,
> and the forms your gathering counted agree in all 23, once xi Draconis's mark is read as 33 5 and not 33 0. The
> other-side forms occur in just the stars that the sky says cross their marks, and delta Persei's first lines on
> the scan are "minus seconds less sum" while the star stood south. Two of Busch's headings are wrong against the
> sky, xi Draconis and delta Persei: both are northward stars written as polar distances. A is his section III: for
> the five stars in hand his method from his lines stands 0.008 from his printed equations added. C's terms have the
> sign a northward displacement asks, in both senses; your made-up books assume that the form tells which way the
> reading grows, and the run should print the guard that tries it, for a wrong sense leaves no trace in the
> leftovers. On made-up books with the real stars' places C's K is told from the two yearly terms at almost no cost
> (plain range 0.042 for B's 0.039) and rests on no one group of stars; the instrument's terms as found pull B by
> -0.27 and C not at all; steps do nothing. What C cannot do: a term that goes with the hour of the passage is K
> itself, -0.65 for half a second, in C as in B. T1 can fail and T2 hold through "undecided". T7 is hardly a
> forecast: his print with the eight turned gives 20.079 and 9.308. T8 holds in every one of my worlds if today's
> constant and the found terms are the truth.

## What I kept to

- No network; I wrote only under my folder; one process, one thread, low priority.
- I did not open rest/data/table5rest.tsv, rest/type/typed/ or the desks, and made no sum or fit of the eighteen
  stars. I did not run "rest.py check" (it writes into your folder); I loaded rest.py as a module and called its
  joint and years_again on made-up books of mine. Nothing of mine was written into your folders.
- What I used of the eighteen stars: their headings, their counts of lines and of forms, and the lines that do not
  obey their own arithmetic, all as compare.out prints them; and five lines of delta Persei on the scan.
- For near-real dates in my made-up books I used the first study's dates of its five stars, and for eight stars the
  dates of Bradley's own reduction, through the second Wanstead program's loader with his columns dropped, as in
  report 102. Dates only; the readings are made up.
- Of the first study I fitted one thing: his method A on its five stars from their lines, against his printed
  equations for the same five. I print the difference only, not the levels, and nothing of B or C on real lines.
- My interest: the term by the degree and its sizes are my after-looks (reports 101, 102).

## 1. The sense with four forms

I find it right, and "one sense for every line of a star" right.

The sky (sense257.py; no line read). Busch's heading less today's polar distance for 1730 is smooth over the eleven
stars of report 102: -98.58 seconds and -1.167 a degree north of the zenith, 1.8 left at most (S1). Laid on all 23
(S2):

- 21 headings fit to 2.0 seconds or better. So the eighteen names are the right catalogue stars (46 Aurigae is HR
  2289, 18 Camelopardi HR 1828, 9 Aurigae HR 1637).
- A star that stands south of its mark in 1730 has the polar distance's sense by the forms, a star north of it the
  reading's: 22 of 23 (S4), and the 23rd is xi Draconis, whose heading is wrong (below).
- The other-side forms occur where the sky has the star cross its mark between 1727 and 1747 (S5): lambda
  Cassiopeiae 5 lines, alpha Cassiopeiae 25, tau Persei 12, alpha Persei 3, delta Persei 15, delta Aurigae 20. Three
  more stars come near their marks and have none (9 and 46 Aurigae, psi Ursae Majoris).

So the sense is the side of the mark on which the star stands at the epoch of the last column, 1730, and a line
taken on the other side is told by its form. That is what you take the forms for.

On the scan (scan257.out, R1 to R3): delta Persei's first lines, of October 1727 to July 1728, when by the sky the
star stood south of its mark, are "minus seconds less sum" (6.91, 6.26, 5.74, 5.77, 6.78, each to the hundredth);
its later lines are "seconds less sum" (report 101). The last column is the distance north of the mark throughout.

Two headings are wrong against the sky, both of northward stars:

- xi Draconis, "33 0' + 133"": by the sky the star stands 166 seconds south of 33 0, so the heading is off by 33.2
  as printed, and by 299.2 with the other sign. With the mark at 33 5 the star is 134 north of it, and "33 5' -
  133"" fits to 0.8 (S6).
- delta Persei, "43 5' + 7"": by the sky the star is 5 seconds NORTH of its mark; "- 7" fits to 2.1, the printed "+
  7" is off by 11.9 (S7).

In both he wrote the seconds as a polar distance's. Nothing in the fits hangs on it (the heading's seconds go into
x, and your z is from the sky), but it is the slip itself, in the heading. It belongs in SEEN.

Two smaller things from compare.out's own lines (R4 to R6):

- zeta Ursae Majoris's fifteen lines of 1740 to 1747 that obey none of the four forms are "seconds plus 300 plus
  sum": the star read from the next division, five minutes on. Their last column is right as printed. The joint fit
  takes it as printed; only the first study's "mended" sums would be wrong for them, by 300.
- alpha Cassiopeiae's one line of "seconds less sum" is a sum printed -0.03 for +0.03.

## 2. The joint fit

A is what his section III does: each star its x, the three later periods' steps common to all, one i', one k, every
line of equal weight, a = lunar less twice solar. Adding the stars' normal equations is the same as one fit with a
constant for each star. Tried where both are in hand (five257.out): for the five stars together his method from his
lines gives a K 0.008 under his printed equations added, and a nodding 0.029 over; star by star the K differs by
0.018, 0.035 and 0.010.

The sign of C's terms. For a star of the polar distance's sense the observed distance is the mean one less the
northward displacement, and his last column adds his corrections back: last column = P'' - x - a i' - b k - e, e
being any further northward displacement. For a star of the reading's sense every sign turns, and n = sense x (last
column - P'') turns it back. So 0 = n + x + y + a i' + b k + e in both senses, e with the sign of a and b: as the
program has it. On made-up books with the real stars' places it gives back the planted K, the common term (+0.500,
+0.400) and the term by the degree (+0.0200, -0.1500) exactly, with the senses as they are, with every star given
one sense, and with every star given the other (trial257.out, J1 to J3).

Test or assume? Your made-up books make the reading from a northward position by the star's rule and the last column
by its form. So they try the program's algebra from the reading onward, and they assume one thing: that the form
tells which way the reading grows. Mine assume the same. What tries it is the real lines: the raw seconds, signed by
the side, against the aberration, star by star (finding 1). And section 1's test by the sky tries it without the
lines.

Why it matters (flip257.out): with one star given the wrong sense, B and C move by up to 0.08 (epsilon Ursae
Majoris: B +0.079; Capella: C -0.060, and the term by the degree falls from -0.148 to -0.040), and the leftovers
hardly move: B's stay at 1.093 or 1.091, C's go from 1.004 to 1.051 at most. The fit would not show it.

Books to add to the check:

- One with the four forms and a block read from the next division: the check's books have forms +1 and -1 only, so
  what load_rest does with 2, -2 and 0 is never tried.
- One with a term by the hour of the passage (section 3), so that the check itself shows what C cannot do.
- One on the real stars' places, if you want the ranges of section 3 in your own check.

One thing more about K. K = 20.255 (1 + k) supposes that his aberration column is 20.255 times the unit aberration.
Your first run's line M found it so for gamma and beta Draconis (0.9879 and 0.9889 of today's, where 0.9883 is due)
and short for the three stars far from the zenith (0.9819, 0.9845, 0.9842). If the twelve far stars all had a column
0.994 of its due, B and C would both come out 0.06 too high (col257.out, C1: 20.553 and 20.555 for 20.495). The run
prints each star's slope; K should be told beside in today's unit aberration.

## 3. C against its question

Made-up books of 1,953 lines on the 23 stars' real places, with their own aberration and nodding patterns, their
distances from the zenith and near-real dates (bk257.py), through your joint.

Can K be told from the two yearly terms? Yes, and cheaply. With unit scatter the plain range of K is 0.039 by B and
0.042 by C (K1). It rests on the stars standing round the clock, not on any one group (K2):

| left out | lines | range of K by C | by C from that group alone |
|---|---|---|---|
| nothing | | 0.042 | |
| gamma and beta Draconis | 531 | 0.048 | |
| the four at 18 hours | 650 | 0.053 | 1.838 |
| the three of Cassiopeia | 239 | 0.053 | 3.415 |
| the four of Perseus | 201 | 0.045 | 8.971 |
| the six at 5 to 7 hours | 348 | 0.047 | 2.199 |
| the six of Ursa Major | 515 | 0.055 | 0.354 |

No group by itself can tell K from the yearly terms; together they do. Leaving out the two Draconis stars, more than
a quarter of the lines, widens the range by a seventh.

What the instrument's terms do, each alone and without scatter (P1):

| the term | B's K | C's K |
|---|---|---|
| the yearly term common to the stars as found (+0.545 cos +0.371 sin) | -0.184 | +0.000 |
| the term by the degree as found (+0.003 cos -0.148 sin) | -0.084 | +0.000 |
| a step of 1 second at the start of 1729, within his first period | -0.018 | -0.001 |
| a step of 1 second at the start of 1737, within his third | +0.004 | +0.008 |
| a step of -1.25 at the start of 1731, where his second begins | +0.000 | +0.000 |
| by the hour of the passage, 0.5 second on the sine | -0.594 | -0.653 |
| by the hour, 0.5 on the cosine | +0.089 | +0.112 |
| twice-yearly, common, 0.3 on the cosine | +0.022 | -0.016 |
| yearly, by the SQUARE of the distance from the zenith (0.02, sine) | +0.013 | -0.014 |
| yearly, by the distance either way, the side left out (0.15, sine) | +0.015 | -0.025 |

- The two terms as found pull B by -0.27 together and C not at all. Steps do nothing to either.
- A term in the distance either way, or in its square, does not pass for the term by the degree: it goes into C's
  common term (+0.454 and +0.291 on the sine) and leaves K alone.
- A term that goes with the hour of the passage is, for every star, nearly its aberration (which goes with the Sun's
  hour angle at the passage). C takes none of it out: -0.653 for half a second where B has -0.594. This is the kind
  of cause Peters named, by Chandler's telling. The first study speaks against its being the whole of the low
  constant (beta Cassiopeiae comes out high by the rule where gamma Draconis is low), but C cannot rule it out, in
  part or whole.

Worlds, 24 of each (V1, V2); the third kind has the two terms as found, the zero wandering by the year and walking
0.25 a month, and a step of 1 second at 1729. K's departure from the planted 20.4955:

| world | B: mean, true spread | B: plain, years again | C: mean, true spread | C: plain, years again |
|---|---|---|---|---|
| your kind, on the real stars | +0.004, 0.045 | 0.041, 0.042 | -0.005, 0.048 | 0.044, 0.052 |
| the zero wandering 0.6 by the year | -0.007, 0.055 | 0.047, 0.048 | +0.000, 0.077 | 0.051, 0.056 |
| as found, wandering and walking, a step at 1729 | -0.290, 0.100 | 0.057, 0.072 | -0.002, 0.076 | 0.058, 0.078 |

- A zero that wanders within his periods widens C's true spread from 0.048 to 0.077 and does not lean it.
- The range by years drawn again: honest in the first and third kinds, a quarter short in the second (0.056 for
  0.077; K beyond twice the range in 3 of 24, beyond twice the plain range in 6). In single books it ran from 0.024
  to 0.119. So: quote it, say it may be a quarter short, and do not quote the plain range alone.
- T9 held in none of the 48 worlds without the term and in all 24 with it (0.145 a degree on the mean).

## 4. The lines

- T1 and T2. "Judged by the sign alone" is not what the program does: the first study's reading gives +1 or -1 only
  if his constant over mine lies between 0.8 and 1.25 either way, and "undecided" outside. Undecided fails T1 and
  passes T2. In the first study iota Herculis (64 lines) was undecided at 0.65, by slips in its sums. The three
  stars of T1 have 51, 35 and 31 lines (count257.out, N3). So T1 can fail for a turned star, and T2 hold for one.
- T3 is failed, as you say. By the sky beta Ursae Majoris stands 362 seconds north of its mark: its sense is not in
  doubt.
- T4, T5: I found no wrong reason.
- T6. "Within 0.05" is fair: where both are in hand the lines stand 0.008 from the print. If anything it is priced
  low.
- T7 is hardly a forecast. B is his printed equations added with the constants of the northward stars turned, to
  within what the first bullet of section 2 shows; and that arithmetic, with the eight, gives 20.079 and 9.308
  (print257.out, Q1; with Auwers's seven it was 20.076 and 9.313, beta Ursae Majoris moves it by 0.003). The band
  stands 0.12 either side of it.
- T8 is a forecast. But see what its price prices: if today's constant and the two terms as found are the truth, C
  lay within the band in all 72 worlds of section 3. So 0.50 is the chance that the instrument, over the other
  eighteen stars, is of the kind the five showed. What could sink it most plainly is a term by the hour. A short
  aberration column for the far stars (section 2) would lift C by some 0.06.
- T9 is mostly a forecast: the five stars already fitted carry 218 of the 953 lines more than 3.4 degrees from the
  zenith, and 0.26 of the weight for such a term (N1, N2). The band is sound: over three plain ranges is implied by
  0.05 or so. A fail would not mean no warmth: a term in the distance either way hides in the common term.

## 5. What should not be said if T8 holds

Beyond the sheet's two lines:

1. Not that K is freed of the instrument. C takes out what goes with the date; what goes with the hour of the
   passage stays in K whole. Nothing is thereby said for or against Peters.
2. Not that the two terms are the cause of Busch's low figure, or that the term by the degree is "the warmth". They
   are four yearly numbers fitted to the same lines; the yearly change of the refraction and of the arc go by the
   degree too; and a term in the distance either way would hide in the common one.
3. Not that C confirms Auwers's 20.460, or he C: other stars (23 against 13), other years (twenty against three),
   Busch's choice of 1,953 lines against his own, and his own allowance.
4. Not a range tighter than the years drawn again, and that may be a quarter short. The band is 0.45 wide and was
   set knowing today's value: a hold is not agreement to better than the range.
5. Not that a hold was an even chance come true: given today's constant and the terms of the five stars it was near
   sure. What a hold adds is that the other eighteen stars show the same two terms.
6. Not K without its scale: it is 20.255 (1 + k) in the scale of his aberration columns.

## Findings

1. [REQUIRED] Print two guards for the sense, star by star, before any line is judged: the slope of the raw seconds
   (taken with a minus on the other-side forms) on his aberration column, which should be -1 for the polar
   distance's sense and +1 for the reading's; and the side of the mark by the sky. A wrong sense leaves no trace in
   the leftovers.
2. [REQUIRED] T1 and T2: say what "undecided" does to each, print each star's ratio, and either judge by its sign as
   the amendment says or name the band.
3. [REQUIRED] T7: mark it as a replay of arithmetic in hand (20.079 and 9.308), or price it as one.
4. [REQUIRED] Put the six points of section 5 into the sheet's "what will not be said" before the seal, the term by
   the hour first.
5. [SUGGESTED] Tell K beside in today's unit aberration, or print the lines' mean of his column's slope, so that a
   short column does not pass for a constant.
6. [SUGGESTED] SEEN.md: the two headings wrong against the sky, zeta Ursae Majoris's fifteen lines from the next
   division, and that I have told you 0.008 for the five stars' A.
7. [SUGGESTED] The check: a book with the four forms and a block from another division; a book with a term by the
   hour.
8. [SUGGESTED] The ranges: quote the years drawn again and say it may be a quarter short where the zero wanders;
   print the largest leftover and the count beyond three times the root mean square for A, B and C.
9. [SUGGESTED] T8: name the term by the hour as what could sink it. T9: say that a fail is not "no warmth".
10. [SUGGESTED] T6: the price could go up; the five stand 0.008 from the print.

## What I did not check

- The typing and the gathering of the eighteen stars, and their file. Whether beta Ursae Majoris's sums are turned:
  that is the run's.
- The first study's program as it will read the eighteen stars (the counts, the sums, the sign): I read rest.py's
  use of it, not its working on these stars.
- That the dates I borrowed for ten stars are like their own. They are a neighbour's in right ascension.
- Whether the instrument has a term by the hour, and what the real columns' slopes are for the eighteen.
- "rest.py check" itself: I did not run it; its printed figures are of the same kind as my worlds'.

## Commands and files

All under my folder s257/ (copies of programs and outputs in rep/; one picture in work/ only).

- r257.py: loads rest.py as a module, the names, the catalogue stars, the headings and the forms from compare.out.
  sense257.py -> out/sense257.out: the headings and senses against the sky (S1 to S7).
- bk257.py: the made-up books on the real stars' places. trial257.py -> out/trial257.out: what is planted comes back
  (J), what K rests on (K), the answers to each term (P), the worlds (V).
- flip257.py -> out/flip257.out: one star's sense wrong (W). col257.py -> out/col257.out: a short aberration column
  (C). five257.py -> out/five257.out: A from the lines against the print, five stars, differences only (F).
  print257.py -> out/print257.out: his printed equations with seven and eight turned (Q). count257.py ->
  out/count257.out (N). scan257.py -> out/scan257.out: the lines read (R).
- start257.sha, start257.time: the fingerprints of your twelve files at my start.
- Borrowed: my loader of report 102 for dates; my typed equations of beta Ursae Majoris of report 101.

## Closing checks

- The twelve files of yours fingerprinted at my start (12:42:25) are all unchanged at my close, and no file
  has appeared or changed under rest/ since. Nothing of mine lies in your folders; your programs, loaded in my
  process, wrote nothing.
- Every figure of this report above the commands was looked up by program (lookup257.py): of 196, one is not
  found as it stands, this report's own number.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report and in rep/: none; no line over 118 columns; the names pass gave an empty
  total.
- No process of mine is running; my error files are empty. The one picture is in work/ only.

Counts: REQUIRED 4, SUGGESTED 6. Finished 12:58 UTC, 16 December 2026.

FINISH 10 (REQUIRED 4, SUGGESTED 6)
