# check-self-116: the page for 22 December, rewritten after report 115, held to the figures and the scans

START 20:42 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Whose figures: every figure below is from a program of mine under ~/night/check/s269/ (or s268, where said),
run on my own rows of Busch's table and my own typing of Chandler's table. "Yours made again" is said where a
figure of yours comes out again; the rest are mine. None of your programs was run; I read worlds.py as text.

## Verdict (to quote)

> Nearly all of the rewritten page stands. Its figures come again from my own programs: the table of three
> reckonings with the displaced months (0.498, 0.503, 0.366 and their dates), the two pairs a year apart, his
> means, the two sides of the sky (all four blocks), the season of his yearly term of 1901 (17 April, sixty
> days after the 16 February of the mended reckoning), and the figures of the page of the 21st (20.19 for
> 20.14; 20.22 for 20.18; 0.77, give or take 0.09). The quotations of Chandler and of the register are word
> for word on the scans, the page is now fair to him, and "all but one" of twelve is the right count. The
> made-up tables stand as far as they go: with a zero wandering by months none of 1,000 of mine reaches
> 0.366; with slower wanders, sized to leave the same month-to-month scatter in the leftovers, at most 6 of
> 1,000 do (by half-years); and the real leftovers show no slow wander at all. So the swing is not chance
> drift, and the summary's clause says no more than that. Four things must be mended before the page goes.
> (1) "So Busch's table does hold a yearly swing common to these stars" says more than the six stars carry.
> The same 516 rows are fitted as well, with as many unknowns, by NO common swing and a size of the
> aberration for each part of the sky (19.84 for the two of Draco, 20.89 for the three opposite): sums of
> squares 268.2 against 267.7. The made-up tables do not try that rival. In all 23 stars, which stand at
> five places round the sky, a common term does stand beside such sizes, but smaller (0.29, give or take
> 0.08), earlier (late January), and the five places do not swing together. (2) The page of the 21st still
> says "and not the autumn before them". (3) "39.8 to about 39.1" stands in no output: with the level free
> it is 39.0, give or take 0.7. (4) "By a minute of arc in half an hour" is the printed note's figure; the
> row of that very star has the mark 0.8 second apart before and after, and the page should not give the
> minute without that.

## What I kept to

No network. Written only under ~/night/check/ (this report and s269). Nothing of yours edited or run. One thread,
nice 15, Python -I -B, a time limit on every run. Scans read as pictures only; pictures and my copies of the
two drafts' text stay in s269/work. Of the register I opened printed p. 223 only (within the leave you gave for
pp. 222 to 226 and 233 to 236); pp. 224, 225 and 233 I had read for report 115. Your named files fingerprinted
at my start (26) and at the close. Not asked and not done: the unchanged parts of the page.

## 1. The made-up tables (worlds269.out)

YOURS MADE AGAIN, with 1,000 tables where you have 300 (aberration 20.2, the stretch 0.8 planted, no yearly term,
rows scattering 0.70): a steady zero, largest yearly term 0.231 (yours 0.205); a zero wandering by months by
0.16, largest 0.300 (0.311), as large as 0.366 in 0 of 1,000, as large as 0.28 in 1; by 0.32, largest 0.348
(0.350), 0 and 34. The real fit is yours to the last place: +0.309, -0.195 (0.366), 20.219, +0.777; leftovers
0.704 within a month and 0.160 from month to month.

THE DESIGN ATTACKED.
- The wander's size is taken from leftovers that have the yearly term already out. That is a small matter: the
  same count on a fit without the yearly term gives 0.226, and a table made with 0.16 shows 0.135 in its own
  leftovers; sized so that the middle table shows the real 0.160, the wander is 0.18, and still none of 1,000
  reaches 0.366 (1 reaches 0.28).
- A slower wander is the real attack, for it has more of its strength near a year. Each kind below is sized
  so that the middle made-up table shows the real month-to-month figure (0.160) in its leftovers; then the
  same with twice that size. Of 1,000 tables, as large as 0.366 / as large as 0.28:

      kind of wander                         sized      twice the size
      by months, each by itself              0 / 1        8 / 63
      by months, tied to the last by 0.5     0 / 11      60 / 199
      by months, tied to the last by 0.8     0 / 14      78 / 220
      by quarters of the year                3 / 18     101 / 258
      by half-years                          6 / 50     153 / 296
      a walk by months                       0 / 3       14 / 108
      common to a night (0.33; twice 0.65)   0 / 0        0 / 11

- Do the real rows show a slow wander? No. Their leftovers have 0.000 between quarters and 0.026 between
  half-years, and one month's mean goes with the next by -0.07. The made-up tables with a wander by quarters,
  by half-years or tied by 0.8 show 0.13 to 0.15 between quarters and +0.16 to +0.22 from one month to the
  next. The real leftovers look like months each by itself, or steadier.

WHAT THE TABLES CARRY. "Larger than an instrument drifting from month to month as this one did makes by chance":
yes, and it holds for the slower drifts I tried at the size the leftovers allow (at most 6 in 1,000). With
twice that size a tenth to a seventh of the tables reach it; the real rows give no sign of such a drift.
"None reached 0.37" is right of yours and of mine. "(only a wander by months was tried)" can now say more.
What the tables do NOT try is told in section 2: they all have one size of the aberration for every star.

## 2. The two sides (sides269.out, all269.out)

YOUR FOUR BLOCKS: made again to the last place in all sixteen lines (154, 116, 87 and 53 degrees; 6.0 and 4.3,
4.7 and 3.9, 2.9 and 2.7, 1.6 and 2.2 times their own ranges).

IS "NEARLY TOGETHER ... ABOUT TWICE ITS OWN UNCERTAINTY" FAIR? Yes, for one size held for all. The two parts of
the difference (1.6 and 2.2) taken together have a chance of 0.06 if nothing parted the sides. With each group
its own level for the stretch (Draco +0.656, eta +0.458, the three +0.854): Draco 26 February, the three 6
January, 50 degrees, chance 0.08. With the nights drawn again the angle runs from 30 to 70 degrees; with other
sizes held for all, from 48 degrees (20.15) to 69 (today's 20.4955). With each group its own SIZE free
nothing can be said: within a group that stands together round the sky the size and the yearly term trade
(Draco's size comes out 18.57 +- 1.41, eta's has no meaning).

AND THAT TRADE IS THE WEAK PLACE OF THE NEW CONCLUSION. Two accounts of the same 516 rows, each with a constant
for every star and one level for the stretch:

    A: one size of the aberration, ONE YEARLY TERM common to the stars      10 unknowns   267.71
    B: a size for each of the three groups, NO yearly term                  10 unknowns   268.20
    one size, no yearly term                                                 8 unknowns   286.27
    both                                                                    12 unknowns   266.37

(sums of squares; a row's variance is 0.529). A gives 20.219 and a swing of 0.366; B gives 19.844 for Draco,
19.923 for eta Ursae Majoris and 20.885 for the three, and no swing. A buys 35.1 row-variances over the plain
fit, B 34.2; the common term beside B's sizes buys 3.5 more for two unknowns, B's sizes beside the common term
2.5. The six stars cannot tell a yearly swing common to them from an aberration that comes out short on one
side of the sky and long on the other. Both are "something yearly"; only A is a swing "common to these stars",
and only A can be a change of latitude. Your made-up tables plant one size for all and so try A against
chance, not A against B.

THE 23 STARS CAN TELL THEM APART, since they stand at five places round the sky (rows before 15 March 1731, 1445
of them, the stretch a level; all269.out). A buys 77.3, a size for each of the five places 101.1 (four
unknowns); the common term beside the five sizes buys 14.0 more (two unknowns) and comes out at 0.294 +- 0.079,
greatest northward on 27 January (0.22 to 0.38 with the nights drawn again; below 0.10 in 2 of 300 draws);
with the term that grows with the zenith distance let in beside, 0.237 +- 0.065, on 14 December. So a part
common to the stars is there, and it is not the whole: the five sizes beside the common term buy 37.7, and a
yearly term for each place in place of the common one buys 75.6 more than A (eight unknowns). Each place by
itself, at one size (20.156): 0 to 1 h 1.03 second, 23 January; 3 to 4 h 0.22, 7 December; 5 to 6.5 h 0.45,
26 October; 11 to 14 h 0.41, 2 February; 17.5 to 18 h 0.30, 20 February.

So: "Busch's table does hold a yearly swing common to these stars" should read, for the six, "a yearly swing
common to them, or a size of the aberration that differs with the side of the sky: the six cannot tell"; and
it may add that in all 23 stars a common part of about 0.3 second stands beside such sizes, earlier in the
year, and that the stars at five places round the sky do not swing together. "What he wrote in 1891 ... is
truer of the mended reckoning than it was of his own" stands for the six at one size; the five places speak
against it for the table as a whole.

## 3. The story's new sentences (twenty269.out; s268's outputs)

"ONLY THE MONTHS BEFORE". 0.75 give or take 0.19, 0.84, 38 other dates: so. The table: 0.98 "give or take 0.12"
and 0.02 "give or take 0.14" are the half-widths by the nights (mine 0.115 and 0.141; yours 0.121 and 0.139
with other draws); the six other pairs -0.43 to +0.16; December a half second: all so. "With Chandler's own
allowed for ... 0.84 and 0.26": so (0.839, 0.256). "Two thirds of a second": 0.664. "By a half second or
more": 0.55 to 0.65. "Between nothing and four tenths": as report 115 has it. "0.36 ... and 0.80, give or
take 0.12 and 0.14": so. "The five autumn averages stand 0.31 second too low, and the four of January to March
stand right": so (-0.312; -0.002). "Between late November and late December 1727": so, in the old calendar
(22 November to 21 December); the page gives the old calendar for 20 March and should say once that these
dates are in it too. "The nights about those days do not settle it": so.

"WHAT IS LEFT NOW". The table is mine to the last place: 0.498 on 30 March; 0.503 on 22 February; 0.366 on 16
February with 20.219 (levels +0.807, +0.838, +0.777). "Between 0.28 and 0.43" and "0.39": so. "The stars stood
too far south in just the season when the swing carries them north": so. Chandler's yearly term of 1901 is
-0.303 cos(Sun - 27 degrees) in the sense of his n, which is polar distance, plus southward; the stars stand
farthest north when the cosine is +1, at the Sun's longitude 27 degrees: 17 April. Mine 16 February: sixty days
earlier. "Two months earlier in the year than he placed it": right. "About as large as the one Chandler ended
with": 0.37 against his 0.30; his own means with the ten averages loosened give 0.44 to 0.45.

## 4. The quotations

CHANDLER 1901, read on my cuts at 400 dots: "any alteration in the instrumental adjustments"; "Any change in the
relation of the plumb-line to the tube is of vital consequence in this regard."; "The mean difference is
+0''.90"; "I adopt this conclusion without hesitation"; "whatever the uncertainty as to the constants of the
annual term at this epoch may be, the radius of the 14-mos. term, which according to the investigation in
A.J. 494 ranges between 0''.05 and 0''.24, was in 1728 near the maximum.": all word for word, subjects right.
THE REGISTER. 20 March (p. 233) and 12 December (p. 224, now to the end of his sentence): word for word.
5 December (p. 223, read now on the scan at 130 and 400 dots): "constant moist and rainy weather for a week or
ten days" and "the alteration in the chimneys": word for word. Your held-to-scan.md has the whole note as the
scan has it, the fraction too (1' 1''1/2).
ONE DOUBT ON THAT NOTE. The page says the mark changed "by a minute of arc in half an hour". The print says so:
the index "stood at 7 6,7" a quarter of an hour before and "at near 9 0,0" a quarter of an hour after, "so
that in 30' it varied near 1' 1''1/2". But the row of that star, three lines above, has the mark at 7 7,4
before the star and 7 8,2 after it: 0.8 second apart. The four readings 6,7; 7,4; 8,2 and a "9,0" would be a
steady creep of 2.3 seconds in the half hour, which is what "the gradual alteration, it continually
increasing" describes; a minute of arc needs the last reading to be nine whole revolutions, sixty seconds
gained in the last quarter hour alone. I cannot tell which Bradley wrote. The page should give the minute as
the printed note's figure and the row's 0.8 second beside it.
"Chandler speaks of neither": so, by my reading of his pp. 71 and 72.

## 5. Fair to Chandler?

Yes. The fold tells his second solution and his own conclusion in his words. "All but one" of twelve within
0.03 is the right count: eleven are within 0.02 and the twelfth (his III under A, 0.35 against my 0.317) is
0.033 off. My report 115 said "within 0.03" of all twelve; that was loose, and yours is the exact one.
One sentence could be closer: "It hangs on the yearly motion being small" is true of his second solution. In
his first, where the yearly motion was free and came to 0.30, it hangs on the nine tenths taken from all ten
averages. With his own yearly term held the second solution gives 0.205 (his268.out of job 115).

## 6. The page of the 21st (twenty269.out; my joint fit of report 106)

All 23 stars over the twenty years, without and with a level for the stretch: with today's aberration at the
passage 20.137 and 20.186; with Busch's own column 20.185 and 20.232, in today's unit 20.175 and 20.222; the
level 0.774 +- 0.088 (0.748 +- 0.089 with his column). So "20.19 ... in place of 20.14", "20.22 ... in place
of 20.18", "three tenths of a second" and "0.77 second, give or take 0.09" are yours made again; the summary's
"lifts both figures by 0.05" too. "Nobody but me has made these two figures" is no longer so.
NOT SO: "and not the autumn before them, from which he took the same nine tenths". That is the sentence report
115 struck; the Chandler page now has "little or not at all" and "between nothing and four tenths".

## 7. Summary, caption, "What this does not show"

- Summary: "a yearly swing is still there ... in stars on both sides of the sky": see section 2; the six cannot
  tell it from sizes that differ by the side. The rest of the summary stands.
- Caption and alt text: the picture shows what they say (I looked at it; plots.json has 0.366, 20.219, 0.777).
- "What this does not show" wants one line more: whether what is yearly in the six stars is one swing common to
  them or a size of the aberration that differs with the side of the sky.
- Fold "Two smaller things": "from 39.8 seconds to about 39.1, still give or take 0.6". By your letter.out the
  level left free gives twice 19.508, that is 39.0, give or take 0.7 (twice 0.339); the level held at 0.8
  gives 39.2, give or take 0.5. The sentence tells the free level. Arithmetic on your output; the fit itself I
  did not make again.

## Findings

1. REQUIRED. The conclusion ("So Busch's table does hold a yearly swing common to these stars"), the summary and
   "What this does not show": say that the six stars' rows are fitted as well by no common swing and a size of
   the aberration for each side (19.84 and 20.89; 268.2 against 267.7, ten unknowns each), and that the made-up
   tables do not try this. The 23 stars may be told beside it: a common part of 0.29 +- 0.08 stands beside five
   sizes, and the five places do not swing together.
2. REQUIRED. The page of the 21st: "and not the autumn before them" to "and the autumn before them little or not
   at all".
3. REQUIRED. "39.8 seconds to about 39.1, still give or take 0.6": 39.0, give or take 0.7.
4. REQUIRED. "by a minute of arc in half an hour": give it as the printed note's figure, with the row's own
   readings beside (7 7,4 and 7 8,2: 0.8 second).
5. SUGGESTED. "Is it anything?": tell the slower wanders (by quarters 3 of 1,000, by half-years 6; with twice
   the size 101 and 153) and that the real leftovers show none (0.00 between quarters; -0.07 from one month to
   the next), in place of "only a wander by months was tried".
6. SUGGESTED. The two sides: the chance of the two parts together is 0.06; with the groups' own levels 50
   degrees; by the nights 30 to 70 degrees. "My checker has not made the figures of the paragraph above again"
   and "are mine alone" can go: they are made again, and the made-up tables too.
7. SUGGESTED. The fourteen-month fold: "It hangs on the yearly motion being small" is of his second solution; in
   his first it hangs on the correction (section 5).
8. SUGGESTED. Say once that the dates of the register are in the old calendar where "late November and late
   December" stands.
9. SUGGESTED. "How it was checked": "working without my notes": I carry their index, as every report says.
10. SUGGESTED. The page of the 21st: "nobody but me has made these two figures": made again in this report.
11. SUGGESTED. The wander "0.16": a made-up table with 0.16 shows 0.135 in its leftovers; 0.18 is the size that
    shows 0.160. No tally changes.

## What I did not check

- Bradley's printed table of gamma Draconis with a level (letter.py): not made again; only the arithmetic on
  its output.
- The halves of the sky in the fold of figures (+0.73, +0.85, +1.04, +0.62 and the second level's four) and the
  fourteen-month wave of 0.17 in all 23 stars: not made again, as in report 115.
- The unchanged parts of the page; the fold "What was said before" beyond its last sentences; the builder.
- Printed pp. 222, 226 and 234 to 236 of the register: not opened (no sentence of the page rests on them).
- What a yearly motion of the pole is by today's measures: the page says it holds this to no source; nor do I.
- The rival account of section 2 is a reckoning, not a cause: I do not say why a size should differ by the
  side of the sky, and the earlier page's own figures by groups (19.90, 19.88, 20.35) already pointed that way.

## Commands and files

All under ~/night/check/s269/ (run as: timeout N nice -n 15 ~/ipd/.venv/bin/python -I -B NAME; they load my rows
through s268/rows268.py):
- worlds269.py -> out/worlds269.out: the made-up tables, seven kinds of wander, what the real leftovers show.
- sides269.py -> out/sides269.out: your four blocks, the groups left free, the two accounts of the six stars.
- all269.py -> out/all269.out: the two accounts on all 23 stars; each place round the sky by itself.
- twenty269.py -> out/twenty269.out: the table of three reckonings, the season of his term of 1901, the 23
  stars over twenty years with the stretch.
- page269.py -> out/page269.out: every figure of the rewritten parts (196) and of the whole page (324) looked
  up in my outputs and yours; text269.py turns the drafts into text (kept in work/).
- lookup269.py -> out/lookup269.out: the figures of this report looked up.
- start269.sha, start269.time; end269.sha at the close.
- tiny269.py -> out/tiny269.out: arithmetic on your letter.out, the count of the twelve figures, the note's
  readings.
- work/: the two drafts as text, pictures of p. 223 and of two passages of Chandler's p. 71. None in rep/.

## Closing checks

- Your named files: 25 of the 26 fingerprinted are unchanged from my start to my close. One changed during my
  read: ~/step1728/after/held-to-scan.md, at 20:53, by an addition at its end (the register's note of 3
  September 1728); what I used of it, the record of p. 223 and of Chandler's pp. 71, 74 and 75, stands before
  that addition and is as I read it at about 20:50. Two files appeared beside it at 20:53 (after/periods9.py
  and its output); I did not open them. The two drafts, the picture and the after-looks did not change.
- The figures of the page (page269.out): of 196 in the rewritten parts, 189 are in my outputs and yours, 2 in
  mine only, 3 in yours only (+1.042, where mine has +1.043; 20.50; the number 494 of a journal), and 2 in
  neither: 39.1 and 39.8 (finding 3).
- The lookup of this report (lookup269.out): 237 figures, 3 not found as they stand: 234 and 236 are pages,
  39.2 is 39.19 rounded.
- Lines longer than 118: 0. Bytes outside plain ASCII: 0 (report, programs, outputs). The sweep for harness
  paths, addresses and identifiers: 0. The two avoided words: 0 in the report, the programs and the outputs.
- The names pass: clean on s269/rep. On the whole folder it is not clean, for one reason: my copies of your two
  drafts' text in s269/work hold one of the avoided words (the page's own word for Chandler and for the
  counting of days). They stay in work/.
- s269/rep holds the programs, their outputs, the fingerprints, the start time and this report; no picture and
  no copy of a page.
- Nothing of mine is running; no run of this job went past its time limit.
- My slips. (i) all269.py at first set beta Cassiopeiae, which stood at 23.9 hours in 1730, among the stars
  at 18 hours; mended before any figure of it was used here. (ii) twenty269.py at first printed the stretch's
  level with the sign of north under the name D; mended. (iii) Report 115 said my fit gave "his 0.23 to 0.32
  again, within 0.03"; one of the twelve is 0.033 off (section 5).

Counts: REQUIRED 4, SUGGESTED 7. Finished 20:55 UTC, 16 December 2026 (the shell's clock).

FINISH 11 (REQUIRED 4, SUGGESTED 7)
