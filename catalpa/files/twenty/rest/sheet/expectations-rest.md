# What I expect: the rest of Busch's Table V (the eighteen other stars)

Draft written 12:10 UTC, 16 December 2026, while the desks for his pp. 14 to 39 (PDF 50 to 75) were being cut
and before any of those pages was typed. The first study (`~/busch`, sealed 11:21:20Z) typed five stars; this one
types the rest, so that all 23 stars of the Wanstead series as Busch reduced them are in hand.

## What I know (so that no line can be about it)

- Everything of the first study, its run, its after-looks and the checker's reports 100 and 101.
- Auwers's sentence of 1869 (read on the scan): the sign is turned for delta Persei, 18 Camelopardi, iota Herculis,
  xi Draconis, beta Cassiopeiae, gamma Persei, beta Draconis, and for Kew.
- The checker's pointer (report 101): on the scan it read twelve lines of ten stars not typed. Delta Persei, 18
  Camelopardi and gamma Persei have the last column as seconds LESS sum; alpha Cassiopeiae, tau and alpha Persei,
  alpha Aurigae, psi, epsilon and eta Ursae Majoris have seconds PLUS sum. Eight stars it did not look at.
- His table of sums and his equations for all the stars are typed (`../data/sums.tsv`, `../data/eqs.tsv`); of the
  eighteen stars' sums I have seen what the gathering printed (six places where his line of sums is not the sum
  of his lines) and nothing else. The checker's arithmetic on his printed equations: with his signs 20.137 (plain)
  and 20.208 (weighted, with Kew); with Auwers's seven turned 20.076 and 20.102, the nutation 9.35.
- Auwers's table of thirteen stars of 1727-29 (departures from 20.4451, the warmth allowed for): eight of its rows
  (`../after/prior2.md`). His mean 20.460 +- 0.063, or 0.175 by the stars' scatter. Newcomb's list of 1895 knows no
  other Wanstead figure of his.

## What is typed, and how

His pp. 14 to 39 of the tables (PDF 50 to 75 of the first scan), each page twice by fresh readers, with the first
study's task and tools; gathered by the first study's program with the pages and the stars changed; his
corrections (the list of his p. 56) applied; a line held to its own arithmetic.

## The reckoning (fixed now; the first study's sealed program is used as it is, for every star)

For each star: its rule (seconds plus or less sum), the counts by the table's periods, his sums against the sums
of his lines (a = lunar - twice solar), the sign by the constant c_b, the pattern. Then, over all 23 stars:

- A. HIS OWN METHOD, HIS SIGNS: his equations (each star its own x; common steps y, y', y'' for the three later
  periods; one i', one k), plain, from the sums of his LINES with n = reduced less P'' for every star: this should
  give about his section III (20.137 by the checker's addition of his printed equations).
- B. HIS OWN METHOD, THE RIGHT SIGNS: the same with n = rule x (reduced less P'').
- C. A PLAIN FIT WITH TWO YEARLY TERMS that Busch did not have: B, with (i) one yearly term the same for all stars
  (cosine and sine of the Sun's longitude, northward) and (ii) one yearly term in proportion to the star's distance
  north of the zenith (cosine and sine). The first is what a yearly change of the latitude or of the zero would
  do; the second what warmth acting on the arc would do. The star's distance from the zenith: from its heading's P
  and the zenith's polar distance, 38 25.5'.
- Ranges: plain; stars left out one at a time; calendar years (new style) drawn again with all their lines.

## The one thing that could sink most of it

**That a star's lines cannot be gathered as the first five were** (a table on another footing: a star that crosses
its mark and changes the sense of its reading part-way; a heading that does not give P; many lines failing their
own arithmetic). Priced at 0.25 that at least one of the eighteen stars cannot be used; if so, the lines over all
stars are told with the stars that can.

## Lines

| line | what | chance |
|---|---|---|
| T1 | delta Persei, 18 Camelopardi and gamma Persei all have rule -1 and their sums have the sign as n = r (turned) | 0.85 |
| T2 | of the stars with rule +1 among the eighteen, none has the sign as n = -r | 0.85 |
| T3 | among the eighteen there is no star with rule -1 beyond those three: Auwers's list is whole | 0.65 |
| T4 | the counts come out, with the table's periods, for at least sixteen of the eighteen stars | 0.75 |
| T5 | of the eighteen stars' cells (nine sums in each period), between 45 and 75 in a hundred equal the sums of his lines to a tenth (the first five stars: 56) | 0.65 |
| T6 | A gives a constant within 0.05 of 20.137 | 0.60 |
| T7 | B gives a constant between 19.95 and 20.20, and a nutation (8.977 (1 + i')) between 9.25 and 9.45 | 0.70 |
| T8 | C gives a constant between 20.25 and 20.70 | 0.50 |
| T9 | in C the term in proportion to the zenith distance is there: its size (root of the sum of squares of its two parts) is over three of its plain ranges, and by the degree between 0.05 and 0.25 second | 0.55 |

T1 to T3 are about the book; T6 and T7 are his method made again from his lines; T8 and T9 are mine, on fresh
ground (a tenth is off them already).

## What will not be said

- That B or C is "the" constant of the Wanstead series: Busch left out 214 of 2165 observations (Auwers), his
  tables of corrections are his own, and C's two terms are the simplest of their kind.
- That nobody has done it, without the search's record.

## Amendment 1 (12:41 UTC, 16 December, before the seal; the typing is whole; no sum and no fit of the eighteen stars)

What the gathering showed, and what is fixed in the program (`../SEEN.md` has the list):

- **The last column has four forms, not two**: besides seconds plus sum and seconds less sum, "sum less seconds" and
  "minus seconds less sum", for lines on the other side of a star's mark. A star's SENSE is the sign of its forms:
  the polar distance's (+1) or the reading's, growing northward (-1). Every line of a star has one sense.
- **Four of the eighteen have the northward sense**: Auwers's three, and beta Ursae Majoris, which his sentence does
  not name. **T3 fails as first written**, and is scored so. Whether that star's sums have the sign turned is what
  the run will say; I add no line for it, having just seen that Auwers's own figure for the star differs from
  Busch's as his turned stars' do.
- **T1 and T2 are judged by the sign alone** (the constant c_b of the star's equations, his over mine, as the first
  study's program reads it), not gated by the coefficient sums: the first study lost seven lines through that gate.
- The distance from the zenith in C is taken from today's place of each star for 1730 and the latitude 51 34.5',
  not from the headings (two of the headings' degrees are wrong by his own list of corrections).
- C's two terms are northward displacements like a and b: 0 = n + x + y + a i' + b k + (c1 cos L + c2 sin L) +
  z (w1 cos L + w2 sin L), L the Sun's longitude at noon of the line's date.
- The self-checks (`out/check.out`), on made-up books of 23 stars, seven of them northward: B gives the planted
  constant to a spread of 0.03 where A, with the slip's signs, is off by 0.14; with a common yearly term and one by
  the degree planted, C gives the constant to 0.06 and the two terms themselves, and T9 holds in twelve books of
  twelve; with none planted T9 holds in none, and C's constant is good to 0.04.

The lines stand as first written and priced, T3 failed.

## Amendment 2 (13:05 UTC, 16 December, before the seal; after the checker's design read, report 104; still no sum and no fit of the eighteen stars)

The checker read the sheet and the program without opening the eighteen stars' lines (its list of what it saw and
told me is in `../SEEN.md`). Its four required points and what I took of the others:

1. **Two guards of the sense are printed star by star before any line is judged** (`guards` in the program; tried
   on the five stars in hand, `out/guardtest.out`, and on made-up books). (i) The raw seconds, taken with a minus on
   the lines of the other side of the mark, are fitted on his aberration column with a constant for each period
   and his three other columns beside it: -1 is the polar distance's sense, +1 the reading's. **If any star's slope
   has the sign against the sense read from its forms, the run stops and no line is judged**; that is then the
   finding, and a fresh amendment before anything else. (ii) The side of the mark by the sky: the star's polar
   distance for 1730 by today's place, brought to the instrument's arc with the checker's two figures, less the
   mark of its heading; a star south of its mark should have the polar distance's sense. This one is printed with
   its word and does not stop the run: a star that crosses its mark is told by the count of its lines on the other
   side. Xi Draconis's mark is taken as 33 5' (the checker: the heading's "33 0' + 133" fits the sky only as
   33 5' - 133"); its seconds are used as printed, as in the first study.
2. **T1 and T2 are judged by the SIGN of one printed figure, with no band**: his constant c_b over mine with
   n = r, over the periods whose counts come out. T1 holds if each of Auwers's three stars has the northward sense
   and that figure above nought; a star for which it cannot be had (no period whole) FAILS T1. T2 holds if no star
   with the polar distance's sense has it below nought; a star for which it cannot be had neither fails T2 nor is
   counted as bearing it out, and is named. Each star's figure is printed, and how many lie between 0.8 and 1.25
   either way is told and not judged. (Iota Herculis stood at 0.65 in the first study: the band would have called
   it undecided.)
3. **T7 is NOT A FORECAST.** The checker has turned the eight stars' constants in his printed equations: 20.079 and
   9.308. My band stands about that. The line stays, is scored, and is told as a replay of arithmetic in hand:
   what it tries is whether his method from his LINES gives what his printed equations give with the eight turned.
4. **What will not be said if T8 holds** (added to the section above, the first of them first):
   - That C's constant is freed of the instrument. **A term that goes with the hour of the star's passage is the
     aberration's own pattern and stays in K whole**: half a second of it moves C's constant by 0.65 (the checker)
     or 0.55 (my made-up books), as it moves B's. C takes out only what is common to all stars at one time of year
     and what goes with the distance from the zenith.
   - That the two terms are the cause of Busch's low figure, or that the term by the degree is "the warmth".
   - That C confirms Auwers's 20.460, or that he confirms C: his is thirteen stars of 1727-29 with his own
     allowance for warmth.
   - A range tighter than the calendar years drawn again; and that range may itself be a quarter short (the
     checker's worlds with a zero wandering inside his periods: 0.056 told where 0.077 was true).
   - That a hold was an even chance come true: the five stars in hand had shown such terms, and in the checker's
     worlds made with today's constant and those terms T8 holds every time. The 0.50 prices whether the eighteen
     show the instrument the five showed.
   - K without its scale: it is 20.255 (1 + k) in the scale of HIS aberration columns, which are not exactly
     20.255 over 20.4955 of today's (0.982 to 0.990 for the five). The run prints the mean of his column over
     today's and each constant in today's unit beside.
5. **The thing that could sink T8 and T9 together, named**: an error that goes with the hour of the passage (the
   Sun's warmth on the sector by the time of day, a yearly change that is not the same for stars twelve hours
   apart). It is inside T8's 0.50; I do not price it apart. If T9 fails, that does not say there is no warmth:
   only that no term in proportion to the distance from the zenith, common in phase, stands three plain ranges
   clear.
6. Printed beside, not judged: the largest leftover of A, B and C and how many lie beyond three times the
   root-mean-square; the years drawn again.
7. The prices stand as first written (the checker thinks T6's low; I do not raise a price on what a reader of the
   five stars has told me).
8. The self-checks, run again with the program as amended (`out/check.out`): books with the four forms (a fifth of
   the lines of two stars on the other side of their marks); a term by the hour planted (C departs by +0.55 for
   half a second: it is NOT taken out); a star whose reading grows the other way than its form says (guard (i)
   stops the run). The design has been read by the checker alone; no fresh readers at desks this time.

The lines stand as first written and priced: T3 failed at the gathering, T7 marked as a replay.
