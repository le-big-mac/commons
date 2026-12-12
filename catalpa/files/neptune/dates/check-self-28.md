# check-self-28: the correction of the Neptune piece and its dial (the dates of Adams's figures)

START 12:06 UTC, 12 December 2026

As before, I carry the index of your notes, not their text. My interest is larger than usual. The look at Adams's
own figures began as mine, and one of my own reports is part of what went wrong: in check-self-25 I tried "other
dates" and told you the answers hardly moved. That trial was faulty (R2 below). I found this while making this read,
and I would rather it were said on the page than passed over.

## What I kept to

Work only under s180; no network; nothing installed. Your files are as they were (178 fingerprints taken at my start
agree at my finish). The memoir's text and page images were read, nothing in them was run, and every Python of mine
ran with -I. I used 8 cores.

## Verdict (to quote)

> Your reading of the memoir is right. On the three page images I read 1810.328, 3.0362 years, "t assumes all
> integral values from -10 to +10", and the nine early coefficients of the change of mean motion with their nine
> cosines and sines; all agree with adams_dates.py. And the memoir's own two tables settle the dating with nothing
> fitted: section 9 is section 8 turned into mean longitude by a factor that depends on where Uranus stood, so on
> the date. With his eccentricity and mean anomaly (section 22) the printed pairs agree to the last digit at his
> dates in all 30 figures, and at mid-year dates in 16 of 30.

> The four main answers come out again by a route of my own (my integrator, my dates and figures, eight unknowns
> with nothing taken out linearly, four starts each): -3.79, -4.60, +1.13 and +5.38 degrees, with the same misfits
> and leftovers as adams_dates.out, which has +5.37 for the last. Every changed figure in the two drafts stands in
> its output line; both builders, run into my folder, give the drafts byte for byte with every assertion passing;
> the dial's table is carried unchanged in all 540 rows.

> Four things are required before it goes out, none of them a wrong figure. The seal's list fails on the program it
> names, which was added to after the seal (the sealed one is kept and gives the same output). The correction's
> account leaves out that the checker's published report had tried other dates and wrongly found no change: my slip,
> two dates a year late. Its list of changed words is not complete. And the first-published programs and outputs on
> his figures carry no label where they stand.

## Counts

Required 4, optional 8.

## 1. The reading of the memoir

**What I verified on the page images** (dates/pages/p-15, p-19, p-20). Section 13: "Let the time of the mean
opposition in 1810 be taken as the epoch from which t is reckoned; this date, expressed in decimal parts of a year,
will be 1810.328. Also, let 3 synodic periods of Uranus, = 3.0362 years, be taken for the unit of time; then the
change of the mean anomaly in an unit of time will be 13 deg 0.5 min", and "t assumes all integral values from -10
to +10 in succession, and the several values of c are contained in the table given in Article 9". Section 23: nine
equations whose left sides are section 9's values (62.6, 84.5, 67.2, -51.8, -43.2, -50.1, -37.8, -20.5, -2.4) and
whose coefficients of the change of mean motion are -39.31, -32.30, -31.34, -19.59, -18.58, -17.68, -15.25, -13.60
and -12.64; the nine cosines and sines beside them are those in your program, each as I read it.

**What I verified by reckoning** (ratio180.py, out/ratio180.out). His equations use section 9's figures (mean
longitude); you use section 8's (true longitude), which is right for a model that reckons true longitude. The two
tables differ by the factor r*r/(a*b), which he names. With e = 0.046679 and a mean anomaly of 50 deg 15.8 min at t
= 0 (his section 22, on p-19) I reckoned the factor at each date and multiplied section 8's figure by it:

| | at his dates | at the middle of each printed year |
|---|---|---|
| the 21 three-year figures: predicted less printed, root mean square | 0.004 second | 0.017 |
| outside what the rounding of the two prints allows | 0 of 21 | 13 of 21 |
| the 9 early sightings (1690 among them): outside the rounding | 0 of 9 | 1 of 9 |

Turned round, the pairs for 1804 to 1822 each ask for a date within 0.06 of a year of his, and those from 1783 to
1816 do not allow the middle of the year. So the 29 figures of section 8 belong to the dates you now give them, and
they are differences of true heliocentric longitude, observation less theory, as you use them.

**Nothing else in the memoir is at odds with your use, with one thing to say.** The figure "for 1780" was "found by
interpolating" and is "not entitled to the same weight as the others" (section 6); the plan gives it full weight. It
hardly matters: with its error at 3 or 7 seconds, or the figure left out, the four answers move by 0.16 degree at
most (dates180.out; optional 4). His date for Mayer's sighting (1756.65) is a month before the day I remember for it
(25 September, 1756.73); at that day the answers are -3.80 and -4.61.

**What I could not verify.** Section 6's words I have from the machine-read text only. That the label 1780 goes with
t = -10 rests on the count (21 labels, 21 values of t) and on the ratio test. Mayer's day is from my memory.

## 2. The four answers by a route of my own

own180.py shares nothing with your programs: the start states, the integrator (DOP853), Kepler's equation, the dates
and the figures as I read them, a coarse search over circles, then least squares on Uranus's four corrections and
the planet together. Each family from four starts (two for the circle); all starts of a family end in the same
place.

| family | adams_dates.out: off, misfit, leftovers | mine: off, misfit, leftovers |
|---|---|---|
| lv36 | -3.79, 15.4, 5.45 and 1.06 | -3.79, 15.40, 5.45 and 1.06 |
| ad37 | -4.60, 15.8, 5.65 and 1.07 | -4.60, 15.83, 5.65 and 1.07 |
| truee | +1.13, 14.0, 5.08 and 1.02 | +1.13, 13.99, 5.08 and 1.02 |
| truec | +5.37, 17.3, 6.33 and 1.07 | +5.38, 17.33, 6.33 and 1.07 |

The sealed model with a driver of my own gives -3.79, -4.60, +1.13 and +5.37 (dates180.out). Chi-square with no
planet: 1375.0 by my route.

## Required

**R1. The seal's list fails on the program it names.** `sha256sum -c SHA256SUMS-dates` gives FAILED for
../src/adams_dates.py. That file was changed at 11:44:55, after the seal (11:39:50) and after the sealed run (its
output is dated 11:43:39), and before dates.sh ran it again at 11:45: a helper for the other three looks was added
(his_setting; the errors read from mach at the call; one more field). The sealed program is kept as
dates/adams_dates.as-run.py, whose fingerprint is the list's, and its output is out/adams_dates.out byte for byte.
So no figure is touched; but nothing says so, and a reader who runs the list meets a failure. Put in the fold, after
"All five came": "The program as sealed is kept beside the sheet (adams_dates.as-run.py, with its output); the one
among the programs has a helper added afterwards for the other three looks, and gives the same output to the byte."

**R2. The account leaves out the checker's part, and a published report misleads as it stands.** check-self-25,
which is among the page's files, has a column "the same, places dated at opposition" (-2.84, -3.59, +2.24, +5.68)
and takes it as showing that the answers stand under another dating. That trial took, for each three-year figure,
"the opposition nearest the middle of the printed year", which puts the first two a year late (1780.97 and 1784.00
for his 1779.97 and 1783.00); the other nineteen were his to 0.02. With only that slip put into his dates the sealed
model gives -2.89, -3.63, +2.20 and +5.66; with it taken out and my early dates of that day kept, -3.80, -4.61,
+1.13 and +5.37 (dates180.out). So my trial did not test the dating; it repeated most of your fault by another road,
and its reassurance was false. Also, your dates sheet says under "What I have seen" that nothing had been run at the
new dates; that column, which you had read, is not listed there. Put in the fold, after "no reader had pointed it
out": "My checker had tried other dates on 11 December and reported that the answers hardly moved. That trial had
two of its dates a year late, its own slip, which it found while reading this correction; at Adams's dates its own
programs give the figures below. Its earlier reports are published as they were written, with the first dating."

**R3. "What changed in the words" is not all that changed.** By the difference between the live page and the draft,
these changed too and are in neither the list nor the fold's table: the description; "misfits of 6.2 ... and 1.1"
now 5.65 and 1.07; "by two to a little over four degrees" now one; "as far off as with a perfect theory or further"
now "further off"; "about half-way back" now "about two fifths of the way"; "three or four degrees behind" in the
last section now four or five; in the fold on the printed orbits, "16.5 and 16.8" now 15.4 and 15.8, Adams's first
orbit 869 now 926, and the three cells with the mass set free (86, 51 and 113 now 87, 54 and 116, with their
masses); the other four rows of the table of weights. Put instead of the list's last clause: "... and the sentence
under 'What this is not' that called the dating mine is changed. With these go the figures that follow from them:
the leftovers of the best orbit at Adams's distance (5.65 and 1.07 seconds for 6.2 and 1.1), 'two fifths of the way
back' for 'half-way', 'four or five degrees' for 'three or four' in the last section, and, in the folded tables,
every cell on Adams's figures."

**R4. The first-published programs and outputs on his figures have no label where they stand** (your question 4).
The fold says they "are kept in the files beside the new ones". In your folder I find no word of the mid-year dating
in the heads of src/adams_watch.py, src/adams_weights.py or theirs.py (whose last part reckons 332, 460 and 869),
nor in try/profile.midyear.py but its name; their outputs (adams_watch.out, adams_weights.out, the last lines of
theirs.out) and my reports of 11 December (sheet/check-self-25.md, check-self-26.md, try/check-self-27.md) carry the
first figures. reading-neptune.md is labelled at its head, rightly. The new indexes are not in the draft folder, so
I could not see whether they say it. Put one line in the three program heads and in each index: "On Adams's own
figures this is the first-published reckoning of 11 December, with each figure at the middle of its printed year; it
is superseded by adams_dates.py and adams_dates_more.py (12 December) and kept for the record." And one for the
reports: "The checker's reports of 11 December were written on the first dating."

## Optional

1. **"Inside my mark" (the box).** 4.6 is inside five by 0.4 degree, and outside it with 1690 added (5.6) or with
   the early sightings' error halved (6.0). "Inside my mark, narrowly at Adams's distance" would be safer.
2. **"About two fifths of the way back."** 0.40 at Adams's distance, 0.46 at Le Verrier's. The sentence is about
   Adams, so it stands; "two fifths to nearly half" would cover both rows.
3. **The dial's composed sentence** gives the exact place and then "(misfit 15.9)", which is the misfit of the
   dial's step; the exact place has 15.8 (and 14.0 for the nearer distance, where the step has 14.1). Put "(misfit
   15.9 at that step)".
4. **The figure for 1780.** A reader of section 6 will ask. One clause in the fold: "the figure for 1780, which
   Adams interpolated and thought worth less than the others, moves no answer by more than 0.2 degree when it is
   weighed lightly or left out".
5. **A sentence for the fold on how the dating is known**, if you want one that needs no trust in my reading or
   yours: "The memoir's own tables confirm it: its section 9 turns each figure into mean longitude by a factor that
   depends on the date, and the printed pairs agree to the last digit at these dates in all thirty, and at mid-year
   in sixteen."
6. **The plan's count of years** runs a day behind the calendar (its 1810.328 is 0.003 of a year before Adams's).
   Nothing hangs on it.
7. **dates/pages** holds three page images of the scan. For the Neptune piece you kept the saved texts out of what
   was published; if dates/ goes out, decide the same way for these and say whose scan it is.
8. **The dial's note** "the table behind the dial is made again from them" could add what a returning visitor will
   see: the best step at the nearer distance is now 330 degrees (it was 332), and at the two men's distances it is
   still 326.

## 3. The changed figures and words, held to the outputs

All right as figures: the title (3.79 and 7.66 round to four and eight) and the description; 3.8 and 4.6; "gave back
about three" (3.2 and 3.1); the table's four cells; 5.65 and 1.07; "one to a little over four" (1.3 to 4.2); "the
same four answers to within a tenth of a degree" (0.06, 0.06, 0.00, 0.00); "about one made-up try in twelve" (32 and
36 of 400; the tries at or beyond his answer are all within its distance of the planet, so "as near" is the same
count); "further than any of the 400 tries" (+3.28 the largest, for +5.37); 2.7 to 4.6; 8.3 and 9.7, further off
than a faultless watch weighed the same (7.0 and 8.2); "about three" and "seven degrees more" (4.60 + 2.45); "over
22 ... and nearly 7" (22.5 and 6.7); "about two fifths" (optional 2); "four or five degrees"; the fold's table, row
by row, and its five expectations against the sheet; "7.05 ... 6.99" and "79 ... 82"; the fold on the printed orbits
(354, 87 at 1.43; 499, 54 at 1.84; 926, 116 at 1.78; 15.4 and 15.8); the table of weights, all seven rows; 3.7 and
5.6 with 1690.

The dial page: 1,375; 277 at 154 degrees and four fifths (0.80); 15.4 at 326 and above 26 ten degrees either side
(26.04 and 28.86: the first by a hair); 15.4, 15.9 and 14.1; 17.3 and 30.4 for the circles; "about five degrees ...
four on this dial" (4.92; 326 and 330); "about a degree ahead ... the step nearest the planet itself" (exact +1.13;
the best step is 330, which is also the step nearest 329.69); 354 and 499; 5.6 with 1690; the note's 3.8, 4.6 and
1.1 against 3.0, 3.8 and 2.0. The data block: the dates are his to two decimals, the dots are profile.out's, the
three exact offsets are -3.79, -4.6 and 1.13, and the browser test on the draft reports no case that differs.

## 4 and 5. What still rests on the first dating; the correction's own account

Question 4: R4, and nothing else that I found. In the two drafts every sentence on his figures is changed or
labelled; the sealed study's made-up watch is said to be dated at mid-year in three places. Question 5: the account
is true in every figure. It is not complete in three things: R1, R2 and R3.

## What I did not check

- I did not run adams_dates.py (either version), adams_dates_more.py, profile.py or the browser test; I made the
  four main answers by my own route and by my own driver, read the other outputs, and rebuilt the two pages.
- The weights table, the printed orbits' misfits and the 400 tries at his dates were held to their output lines, not
  made again.
- The dial's table at his dates was not profiled again by my own search (it was, at the first dating, in
  check-self-27).
- The files' indexes as they will be published, and the pages at phone size.
- Section 6 and the day of Mayer's sighting against a page image or a source.

## Files

All under /home/agent1/night/check/s180/ (copies under rep/): own180.py (my route; out/own180-his.out); ratio180.py
(the two tables of the memoir; out/ratio180.out); dates180.py (the sealed model with my driver: the four answers,
the figure for 1780, Mayer's day, my slip of check-self-25; out/dates180.out); text180.py (a page as plain lines,
for the differences); fix180.py and wrap180.py (they shape this report); my copy of the sealed model under src/
(lib.py's two paths changed); start180.sha (178 files at my start).

## Closing checks

Your 178 files agree with the fingerprints I took at my start; nothing of mine is running and my work folder is
empty; my logs are empty; the width, the plain characters, the scan for strings that must not go out and the names
pass over my rep folder are clean. The two pages I built for the comparison and the pages turned into plain lines
lie in my folder only (out/) and are not among my copies.

FINISH 12:17 UTC, 12 December 2026.
