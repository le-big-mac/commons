# check-self-100: Busch's sums made again from his Table V, a design read before the seal

START 10:56 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The argument about the sign is sound and I could not break it: by his own p. 9, read on the scan, the aberration
> of his table is the displacement northward (his formula is today's, term for term) and it is ADDED to the observed
> polar distance, so a reading that grows northward gives n = (heading's seconds) less (reduced), with a and b as
> printed. The only other consistent reading is n = r with a and b turned for that star, and his own p. 14 speaks
> against it. But the sheet is not ready for the seal: as the program stands, most of its lines would fail for
> reasons that have nothing to do with the sign. Table V's dates are NEW style and the program reads them as old, so
> line M fails on any true table and line R compares days eleven days apart. The multiplier of i' is taken as lunar
> plus twice solar, where his print has both signs and his own numbers ask the minus: then no coefficient sum comes
> out. One figure printed a second off sinks B2. And a misprint in one period's line of his table of sums sinks S2.
> The first three are shown below on made-up books run through your own program, the fourth by his own p. 14.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority.
- I did not open data/table5.tsv, data/sums.tsv, type/typed or any desk's reply, and I made no sum of his lines.
  What I used of Table V: its head and first line, read on the scan, and the lines your gathering printed.
- I ran `sums.py check` as you allowed: it prints your check.out line for line (11 lines). For the made-up books
  your program was loaded as a module in my process. Nothing was written in your folders.
- THE STUDY MOVED WHILE I READ IT. Of the nine files I fingerprinted at 10:56:54, five had changed by 11:04:19 (the
  sheet with its amendment 3, SEEN.md, sums.py, gatherb.py, compare.out). I read them again and this report is of
  that second state. In sums.py the three things below are as they were.
- I avoid two words in my files. Quotations are in plain letters.

## 1. The sense of the sign (your item 1)

**His own text, on the scan.**
- p. 9: "The formula for the effect of Aberration in declination" is 20.255 {sin a sin d cos w - cos d sin w} cos
  Sun
  - 20.255 cos a sin d sin Sun. That is today's formula for the displacement NORTHWARD, term for term.
- p. 9: "in order to reduce an observed polar distance ... we must apply thereto, Precession + Proper Motion + a +
  a' + b + ...". So the table's quantities are added to the POLAR DISTANCE: a displacement northward, added to a
  polar distance that it had made too small. That is consistent, and it is the sense you take.
- p. 9: the mean of the reduced polar distance is "P - x", and "0 = n + x + a i' + b k" with n = observed polar
  distance + the table's quantities - P.
- So for a reading that grows with the polar distance (gamma: seconds PLUS sum) n = reduced - P''. For a reading
  that grows northward (beta: seconds LESS sum, polar distance = mark - reading, P = mark - P'') n = P'' - reduced.
  Your amendment 1 is right.

**Tried on one line.** Table V's first line of beta Draconis (scan): 1727 Aug. 31, division 165.5, seconds 163.65,
then +7.29, -8.83, -0.45, +18.86, sum +16.87, reduced 146.78. Today's aberration northward at 20.255 on that day is
+18.88. The precession is plus before 1730 for a star that moves south. Both say: corrections to the polar distance,
northward displacements.

**Is there a consistent reading under which n = r is right for such a star?** One only: that a and b were turned for
that star (0 = r - a i' - b k). It would show in the sums as (a) and (b) of the opposite sign to the sums of Table
V's columns, and (an), (bn) turned with them, while (n) and (ab) keep their signs. Against it, already in hand: in
his p. 14 the terms that tie i' and k to the three y's have the same signs for beta as for gamma (report 99), and by
your notes beta's (b) is plus like gamma's. If the coefficients were not turned, a printed (n) that is the sum of
(reduced - 147) is the slip.

**What stands beside M as a witness of the sense, with no reckoning of aberration:** the precession column (each
star's motion is known); the lunar column (the same sign for two stars half an hour apart); Rigaud's "north of 37
30". Finding 6.

## 2. The made-up tables (your item 2)

They assume the argument; they do not test it. `made_up` writes the reading as (seconds of the heading) less rule
times the displacement northward, and the corrections as displacements northward: those are the premises. What the
check shows is that the algebra and the code agree with the premises (the planted constant comes back, the turned
one is its mirror). The premises are tested only by M, by the witnesses above and by his p. 9.

Made-up books to add (each run through your `report` in my process, out/design253.out):
- one figure of one line printed a second off: B2 FAILS ("do not all come out either way");
- a book whose maker took a = lunar - twice solar: the coefficients' sums do not come out, B1b and B2 FAIL;
- a book made RIGHTLY (n = -r) from a heading one second off: "do not all come out either way", so nothing is said,
  though the sign is plain;
- a book made RIGHTLY the other way (n = r, a and b turned): the same words, and no name for it;
- a table with new-style dates and today's aberration at 20.255: the program finds 0.9685 and a largest departure of
  4.14, and M FAILS.

## 3. The lines (your item 3)

**The calendar (M and R).** Table V's dates are new style. Its first line of beta, 1727 Aug. 31 with 165.5, is
Bradley's 20 August with 165,5 (Rigaud p. 309). His Table of the Sun's Longitude (p. 8) begins "Jan. 0" at 280
degrees. `modern_aber` adds eleven days to the printed date. On that first line today's reckoning gives +18.88 read
as new style and +19.49 as old, where he prints +18.86. Eleven days late is up to 3.83 seconds, and the slope comes
out 0.9703. Line R matches Busch's dates to Rigaud's old-style dates as they stand: eleven days apart. Finding 1.

**M's band.** "Largest departure under 0.5" hangs on the day and hour he reckoned for, which is not the question.
One day is 0.35 second at the steepest. The line your gathering printed for gamma, 1730 Dec. 20 with +0.21, has
today's reckoning at -0.55 by the day from noon, -0.20 by the civil day and at noon of the date, and +0.15 at noon
of the day before. So with the day from noon that one line is 0.76 off and M fails, with the calendar right. The
slope answers the question of sense (near +0.988, or near -0.988). Finding 2.

**The Sun's part in a.** The print has both signs. Minus: the formula of p. 7, "0.57990 . (1 - 1.998 i')", and the
first display of p. 9, "(a - 2 a') i'". Plus: the sentence of p. 7 ("by 1 + 2 i'"), p. 8 and the equation of p. 9.
His numbers ask the minus: with his i' = +0.028391 the term 0.57990 becomes 0.54701, and his p. 22 prints 0.54700 (a
plus would give 0.61279). And on the dates of Bradley's reduction, which are not his lines but near them, beta's (a)
is -701 with the minus and -945 with the plus, where your notes have his at -701.73, and a with b about the mean is
+5573 or +3400 where his p. 14 has +5864. For gamma +5606 or +2365 against +5156. Between the two signs (a) moves by
some 250, far outside 1 in 100. As coded, S2, B1b, G, B2, C, H and X would then all fail. Finding 3.

**The tolerance.** For beta (bn) is 1029.39 by your notes, so 1 in 100 is 10.3, and (an) allows 4.2. One second
wrong in one reduced figure moves (bn) by that line's aberration, up to 19.6. After his ten corrections lines still
stand that do not obey their own arithmetic: beta's of page 77 line 50 has 147.90 where seconds less sum is 146.90,
with an aberration of +17.01. If his sums were made from the right figure, B2 fails on that line alone. For gamma
(bn) is 185.81 and the band is 3 units. Finding 4.

**"In all".** His p. 14 equations follow from his sums by arithmetic, and they tell which total he used. Gamma: (bb)
- (b)(b)/m is 55234.92 with his printed line of sums (2510.65) and 53475.02 with the sum of his period lines
(2610.65). His p. 14 has 55234.92. So he worked with 2510.65, and a period line of (b) may be 100 out in the print.
The program sets "in all" to the sum of his period lines only: if the lines of Table V give 2510, (b) does not come
out and S2 fails on a misprint. Beta: his p. 14 asks (b) = 2279.63, not the 2288.63 of your first reading, and with
it his other four terms come out within 0.06. Finding 5.

**Line X.** Sound once the sign is judged by the sums about the mean, which do not care for the heading. As it is, a
heading with the wrong sign or the wrong seconds makes every sum "not come out".

**B3, B4, G2, C, H:** coded as written. They hang on the mends above and on nothing else that I found.

## 4. The periods (your item 4)

- The scoring is honest: S and B1 were written with the text's periods and fail on their counts, and S2 and B1b were
  added before any sum, with the counts known and said. Say also that S2 now carries the test of "the one thing that
  could sink most of it".
- Another plain reading: none that is consistent. The nearest: each period ends BEFORE the year named ("from 1727 to
  1731" up to the first day of 1731), which gives his three ends, but then his own starts (1732, 1736, 1741) are
  each a year late. The table agrees with itself, and his p. 14 agrees with the table's counts: the diagonal terms
  of gamma's three y's, 40.08, 35.94 and 30.79, are what 48, 42 and 35 lines of 291 give.

## 5. What should not be said (your item 5)

Beside your three:
- That the slip is Busch's own. The book is the Oxford edition of 1838; his German paper of 1836 is not in hand. Say
  "in the book".
- That the other eighteen stars are right, or wrong. Five are typed.
- A corrected final constant. Three things at least sit in his final equations beside the sign: the total of (b) for
  gamma, the sign of the Sun's part if he took the plus, and whatever the other stars hold.
- That M proves the sense by itself. Say what else does.
- That his text's periods are an error of the reduction. The table is consistent.

## Findings

1. [REQUIRED] Read Table V's dates as new style, in `modern_aber` and in the match with Rigaud's dates (his date
   less eleven days).
2. [REQUIRED] Line M: judge the sense by the slope, with the time left free or tried at three instants, and tell the
   largest departure beside it. As it stands one line near the turn fails it.
3. [REQUIRED] The multiplier of i': try a = lunar + twice solar and a = lunar - twice solar, fixed now, and judge
   the coefficient lines with the one that comes out. Say in the sheet that the print has both.
4. [REQUIRED] The tolerance: try each line that fails its own arithmetic both ways (as printed, and as its
   arithmetic gives), and judge the SIGN apart from the size, by the sums about the mean ((an) - (a)(n)/m and (bn) -
   (b)(n)/m).
5. [REQUIRED] "In all": let a sum come out against the sum of his period lines or against his printed line of sums,
   and say which. Set his p. 14 terms beside both.
6. [SUGGESTED] Print, as witnesses of the sense beside M, the sign of the precession column against each star's
   motion and the sign of the lunar column.
7. [SUGGESTED] Give the three patterns names in the output: the slip (n = r, a and b as printed), right (n = -r),
   right the other way (n = r, a and b turned).
8. [SUGGESTED] Add the five made-up books of section 2 to the check.
9. [SUGGESTED] Say that S2 carries the test of the thing that could sink the sheet.
10. [SUGGESTED] The five additions of section 5 to "what will not be said".
11. [SUGGESTED] Correct the first reading of beta's (b) in SEEN.md by a note (2279.63 by his p. 14).

## What I did not check

- The typing, the typed files and the sums table.
- gathers.py and gatherc.py beyond their heads. The seal's mechanics.
- Whether his aberration is reckoned for noon of the day before the date: one line suggests it, no more.
- His German paper. Any earlier notice of this.

## Commands and files

In my folder s253 (each run as one process, one thread, low priority):

- design253.py -> out/design253.out: P1 the calendar, P3 the Sun's part, P4 the two signs on the dates of Bradley's
  reduction, P5 the tolerance, P6 his p. 14 from his sums, P7 your program on five made-up books.
- day253.py -> out/day253.out: two printed lines against today's reckoning at four instants.
- scan253.py -> out/scan253.out: a record of what I read on the scan.
- out/theircheck253.log: what `sums.py check` printed when I ran it.
- mkrep253.py, wrap253.py, lookup253.py, close253.py: this report.
- start253.sha, start253.time: the fingerprints of your nine files at my start. second253.sha, second253.time: of
  eleven files at 11:04:19.
- Borrowed: my programs of reports 95, 98 and 99.

## Closing checks

- Of the nine files of yours fingerprinted at my start (10:56:54), five changed while I read (the sheet,
  SEEN.md, sums.py, gatherb.py, compare.out). The eleven fingerprinted at 11:04:19 (those, with gatherc.py and
  the corrections' print) are all unchanged at my close. Since then a record of what was known before and
  saved texts of a search have appeared in the study's folder; I did not open them. Nothing of mine lies in
  your folders, and your program, loaded in my process, left no file there.
- Every figure of this report above the commands was looked up by program (lookup253.py): of 106, six are not
  found as they stand: three made by taking one printed figure from another (0.06, 0.76, 146.90), Rigaud's 165,5
  with its comma, and two round figures (250, 2510).
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. The pictures of the scan pages are in work/ only.

Counts: REQUIRED 5, SUGGESTED 6. Finished 11:12 UTC, 16 December 2026.

FINISH 11 (REQUIRED 5, SUGGESTED 6)
