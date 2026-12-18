# check-self-117: are the dates of Bradley's register days from noon? The claim that they are not, attacked

START 21:26 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Whose figures: every figure below is from a program of mine under ~/night/check/s270/, run on my own rows of
Busch's table (report 106), my own stars (report 95) and my own reading of the register on the scan. Your class
file (register/out/mane.tsv) and your join were read as data; none of your programs was run. "Yours made
again" is said where a figure of yours comes out again; the rest are mine.

## Verdict (to quote)

> The claim stands on the scan, and I could not break it. I read the blocks you name and forty more dates
> of 1727 to 1731 on which rows of the morning and of the afternoon or evening stand under one date: in every
> one the morning rows come first, which a day counted from noon cannot give. No date needs the day from
> noon. The register's day turns neither at midnight nor at noon but at the observer's rising. A night that
> has begun goes on under the evening's date until before daybreak (rows as late as 6.1 h, in January). A session that
> begins after midnight takes the evening's date too: on 6 May 1728 the same four stars at the same hour
> stand under the 5th and again under the 6th. Rows of the dawn or of daylight take the new date, with "Mane"
> in the margin beside or under the date, as early as 2.9 h. Bradley's own words fix it in three places:
> "Friday, Aug. 25. Mane" (it was a Friday), "This morning" under "Mane. 4." and "Mane. 5.", "all this
> morning" under 8 August 1728; and his two notes of a broken wire give the order of a whole day. Your
> sorting is right in all 40 rows of my sample. Outside the sample its rule has two holes: a morning row that
> follows a morning row of a LATER hour under its date belongs to the next morning (9 rows classed first or
> mane, on 13 October 1727, 25 January 1728 and 28 December 1730), and one missed date mark (14 November
> 1727: 3 rows classed night that begin their date). Mended, nothing moves: the six zenith stars with the
> stretch give 0.333 on 2 March, 20.240, +0.801 (yours 0.331, 20.237, +0.797; by the day from noon 0.366 on
> 16 February, 20.219, +0.777); the 23 stars over twenty years 20.164, and 20.211 with the stretch; the two
> accounts of report 116 still tie (265.47 against 265.54). Nothing I can find speaks against the reading.
> The letter's computed column fits the sorted instants as well as the day from noon (0.126 and 0.135;
> civil for every morning row 0.188: all three yours made again); the old line of a day left free comes out
> near one day under EITHER reading when a yearly term stands beside it and near nought without, so it
> measured that trade and not the dating; and for all 23 stars the free day is -0.21 +- 0.14 by the day from
> noon and +0.09 +- 0.14 sorted. What falls in my reports 98 to 116 is every sentence that takes a MORNING
> row at the passage in the day from noon: 542 of the 1951 rows move a day. How Busch's column was made
> stands; that it runs most of a day early stands for the evening and night rows only.

## What I kept to

No network. Written only under ~/night/check/ (this report and s270). Nothing of yours edited or run. One thread,
nice 15, Python -I -B, a time limit on every run. The register read as pictures at 100 dots (37 of its pages or
parts of pages in this job, listed below); pictures stay in s270/work. Your named files fingerprinted at my
start (30) and at the close.

## 1. The reading on the scan

Hours are local hours of the star's passage in the civil day (tiny270.out; look270.py). Dates old style.

THE BLOCKS YOU NAME.
- 13 December 1727 (pp. 224-225): "13 Mane" the Great Bear (4.6 to 7.5 h), beta Draconis (11.2 h), Cassiopeia
  (17.7 h), the wire breaks, Capella (22.8 h). Morning, forenoon, evening, night: one civil day in order.
- 21 March 1728 (p. 233): beta and alpha Cassiopeiae (11.2 h), Capella (16.3 h), then epsilon to eta Ursae
  Majoris (0.1 to 1.0 h): the rows after midnight stay under the 21st. "22." beta Draconis (4.7 h), "Mane"
  on the next line beside iota Herculis, gamma Draconis (5.1 h), then Capella (16.2 h): dawn first.
- 6 and 7 April 1728 (pp. 233-234): under "6." the Great Bear (22.9 h) and then beta, iota, xi, gamma (3.7 to
  4.1 h); under "April 7." beta Cassiopeiae (10.1 h) FIRST, then alpha Persei (13.3 h), the Great Bear (23.8
  h), and the four of Draco again (3.6 h on). So rows of 3.6 to 4.1 h stand under the evening's date when the
  night ran on, where on 22 March the same stars at 4.7 h begin a new date.

FORTY DATES OF MY OWN on which morning rows and afternoon or evening rows stand under one date. In all of
them the morning rows that begin the date stand first (page: dates):
205: 25 Aug 1727. 209: 4 Sept. 212: 14 Sept. 218-219: 13 Oct; 17 Oct. 221-222: 14 Nov. 223: 5 Dec. 231: 16
Feb 1728. 232: 7 March; 18 March. 236: 5 June; 8 June. 237: 22 June; 24 June. 240: 3 Aug. 241: 22 Aug; 24
Aug. 243: 11, 13, 16 Sept. 247-248: 11 Dec; 16 Dec; 21 Dec. 250: 6 Feb 1729; 25 Feb. 251: 17 March. 255:
30 June; 1 July; 21 July. 256: 11 Aug; 13 Aug. 258: 31 Aug; 2 Sept; 9 Sept. 259: 14 Oct; 24 Oct. 261: 7 June
1730. 262: 12 Aug. 264: 24 Dec. 265: 3 Feb 1731.
Some of them carry their own proof of the order:
- 25 Aug 1727: "Friday, Aug. 25. Mane, Capella" (6.0 h), then beta and gamma Draconis of the evening. The 25th
  of August 1727 old style was a Friday (tiny270.out).
- 4 Sept 1727: "Mane. 4. Capella", "This morning I put on an inch aperture"; then Draco of the evening, Cygnus,
  Cassiopeia past midnight; "As I went to lie down ... before I went to bed"; then "Mane. 5. Capella", "This
  morning I put on the inch aperture".
- 13 Nov 1727: after the evening of "Nov. 12.", "13." epsilon and zeta Ursae Majoris with the note that it was
  "near 1/4 after nine when they passed" (8.5 to 9.0 h by my reckoning).
- 24 June 1728: beta and alpha Cassiopeiae (5.0 h); "When I went to observe alpha Persei [8.2 h], I found the
  wire broke ... I immediately fixed on another, and then observed" Capella (10.0 h) and the Great Bear (15.8
  h on): the whole civil day in order, as on 13 December.
- 21 Dec 1728: gamma Draconis "Dr. Halley obs." at 11.1 h, first under its date, then the evening's stars.
- 8 Aug 1728: four rows of 5 to 8 h, "The stars fluttered very much all this morning".

IS THERE ANY DATE THAT NEEDS THE DAY FROM NOON? None that I found. It would be a date on which afternoon or
evening rows stand first and rows of full daylight (after sunrise) follow under the same date. In your class
file the rows called night at 7 h or later are four, and none is such a case: three are the missed date mark
of 14 November 1727 (section 2), and one (zeta Ursae Majoris, Busch's 16 December 1727 new style) stands in
the register under "6 Mane", a day later than Busch's date. The latest true night rows that I read are of
5.2 to 6.1 h in January 1731 and 5.0 h on 27 September 1727, all before the Sun was up.

WHAT "MANE" STANDS BESIDE. The date, in the margin: "Mane. 4.", "Mane, 17.", "13 Mane", "Friday, Aug. 25.
Mane"; or the line under the date ("18. beta Drac." and under the 18 the word, level with iota Herculis). It
marks the block that begins the date, not one star. It is often wanting where the order shows a morning all
the same ("16. Capella" at 4.8 h and then Draco of the evening, September 1728).

DOES BRADLEY SAY HOW HE DATES? Not as a rule. The N.B. of 23 August 1727 (p. 205) explains how he writes down
the index, not the date. What he says is in the words above ("This morning", "all this morning", "this
night", "before I went to bed", the weekday). The day turns when he rises.

WHAT THE REGISTER'S WAY IS, in three parts.
(i) Rows of the dawn or of daylight that begin a session take the new civil date.
(ii) A night that has begun goes on under the evening's date, past midnight and up to before daybreak; and the
date changes at daybreak even inside one vigil: on 24 January 1728 eta Ursae Majoris (4.6 h) ends the block
of the 24th and beta Draconis (8.4 h) of the same morning begins "Jan. 25."; on 3 January 1731 the Great Bear
(5.2 to 6.1 h) ends the block of the 3rd and gamma Draconis (10.3 h) is "Jan. 4.".
(iii) A session that BEGINS after midnight takes the evening's date. The one place that proves it: p. 235,
"May 5." the Great Bear (21.0 h) and beta, iota, xi, gamma (1.7 to 2.2 h); then "6." beta, iota, xi, gamma
alone. The same stars at the same hour cannot be twice in one night, so the block of the 6th is the small
hours of the 7th. By that, "16. 9th Aurig., Capella" (0.6 h, November 1727) and "17." the Great Bear (0.3 to
3.1 h, February 1728) are nights of the 16th and of the 17th.

## 2. The program's sorting

THE SAMPLE (sample270.out; drawn with my seed 270 from the rows that your join places): 20 first, 10 mane, 10
night. Held to the scan one by one: all 40 are right. Of the 20 first, 10 are proved by the order (afternoon or
evening rows of the same date after them, or "Mane"); 10 stand in dates that have morning rows only, where the
class is right by the register's habit and not by proof (7 of them rows of daylight, 3 of the dawn). One
remark on the join, not on the class: your join puts the two alpha Cassiopeiae rows of 15 and 16 September
1727 on p. 214 (rows 16 and 21); the second is on p. 215. Both are night rows as classed.

TWO HOLES IN THE RULE, found outside the sample (order270.out, and each read on the scan).
(a) The rule looks only for afternoon or evening rows before a morning row. A morning row that follows a
morning row of a LATER hour under the same date is by the order of time of the next morning. Nine rows:
- 13 October 1727 (Busch's 24 October): 9th Aurigae, Capella, 18 Camelopardalis at 2.6 to 3.0 h, classed
  mane, and the 35th at 3.6 h, classed first*. On pp. 218-219 the block runs eta Ursae Majoris (11.5 h),
  gamma Draconis, Cygnus, Cassiopeia, Perseus, and then these four: the end of a night. They are night rows.
- 25 January 1728 (5 February): epsilon, zeta, eta Ursae Majoris at 3.7 to 4.6 h, classed first. On p. 229
  they stand after beta and gamma Draconis (8.4, 8.9 h) under "Jan. 25.": night rows.
- 28 December 1730 (8 January 1731): epsilon and eta Ursae Majoris at 5.6 and 6.5 h, classed first and
  first*. On p. 264 they stand after beta Draconis (10.2 h) under "28.": night rows.
(b) One date mark missed: 14 November 1727 (25 November), epsilon, zeta, eta Ursae Majoris at 8.5 to 9.4 h,
classed night and night*. On p. 221 they are the first rows under "14."; Busch's three readings are the
register's (115.0, 134.0, 163.5). They are first rows.
That is 12 rows of the 570 sorted, four of them in the six zenith stars.

THE SIX ZENITH STARS' UNSORTED MORNING ROWS before 15 March 1731. Your file has 17 (15 unjoined, 2 unsure), not
16. By the scan:
- mane or first, proved by "Mane" or by the order (9): eta UMa 27 Oct 1727 ("Oct. 27. Mane"); eta UMa 13 Nov
  1727; beta and gamma Draconis 16 Feb 1728; beta Draconis and eta UMa 20 Jan 1729 ("Mane. 20."); eta UMa 21
  Jan 1729 ("Mane. 21."); beta and gamma Draconis 6 Feb 1729 (then Capella of the evening).
- first by the habit, the date having morning rows only (6): beta and gamma Draconis 10 Feb 1728 (7.4, 7.8 h);
  gamma Persei 12 July 1729 (6.7 h); the star at 35 Camelopardalis's place 29 Sept 1729 (4.5 h, before dawn);
  gamma Draconis 15 Dec 1729 (11.5 h); gamma Draconis 16 March 1730 (5.5 h).
- night (2): eta UMa 21 March 1728 (1.0 h, after Capella); eta UMa 17 Feb 1728 (3.1 h, in a block that begins
  at 0.3 h after midnight; night by part (iii) above).

## 3. The hour between the small hours and the dawn

There is no such hour in the register. Rows that go on with a night: 0.1 to 1.0 h (21 March 1728), 1.7 to 2.2
h (5 May), 2.6 h (tau Persei, 11 September 1727), 3.6 to 4.1 h (6 and 7 April 1728), 3.9 to 5.0 h (27
September 1727, Capella and the stars after it), 4.6 h (24 January 1728), 5.2 to 6.1 h (3 January 1731). Rows that
begin a new date: 2.9 h (beta Cassiopeiae, "Mane. 27.", July 1728), 4.7 h (22 March 1728), 4.8 h (16
September 1728, no "Mane"), 4.9 h ("Mane. 12. Capella", September 1727, two hours after the 2.6 h row of the
same morning that stands under the 11th). What divides them is whether he had lain down, and daybreak.
For a block that stands alone under its date the register's order cannot tell, and a line has to be drawn:
2.5 h is fair, and the one case that can be tested (6 May 1728, 1.7 to 2.2 h) falls on the night side of it.
Two cautions. A session must be sorted whole: the block of 17 February 1728 runs from 0.3 to 3.1 h and a line
at 2.5 h cuts it in two. And "the unsorted civil" is wrong for unsorted rows of the small hours: 12 of the 75
unjoined or unsure morning rows cross before 2.5 h. In your class file, between 0.5 and 4.5 h, there are 46
night, 2 night*, 26 first, 8 first*, 15 mane, 1 unsure and 16 unjoined.

## 4. What speaks against the civil reading

THE NEPHEW'S COLUMN. Not opened in this job. It tells how the reducer took the dates when he reckoned the Sun's
place, a generation later; it cannot tell how Bradley entered them. The register can, and does.

THE LETTER OF 1728 (letter270.out). His column "by the hypothesis" less 20.25 x today's aberration, a constant
out, root mean square: gamma Draconis, the passage in the civil day for every date 0.188; in the day from noon
0.135; sorted 0.126. All three are yours made again, the third with my own sorting of its eight morning dates
(five of the civil morning; 6 April, 6 May and 5 June of the night). A column printed to the half second
scatters by 0.144 from the rounding alone, so 0.126 and 0.135 are both at the floor and cannot be told apart;
0.188 is not, and it is the two night rows of May and June that make it (-0.25 and -0.52 if taken civil).
Eta Ursae Majoris: 0.293 civil, 0.244 from noon (yours made again); by my sorting 0.200 (your 0.267 has other
classes for two of its dates). So the letter speaks against "civil for every morning row", which nobody
claims, and not against the sorted reading; in eta it leans to it.

THE DAY LEFT FREE (day270.out). Today's aberration with its size free and a shift of the instant beside it:
- gamma Draconis, twenty years: +0.16 +- 0.23 of a day by the day from noon, +0.46 +- 0.23 sorted;
- the six zenith stars: -0.05 +- 0.18 and +0.24 +- 0.18; with a common yearly term beside, +0.94 +- 0.30 and
  +1.10 +- 0.30;
- all 23 stars, all years: -0.21 +- 0.14 and +0.09 +- 0.14.
So a free day of about one comes out under EITHER reading as soon as a yearly term stands beside it, and of
about nought without: your old line (1.28 +- 0.36) measured the trade of the day with a yearly term, as you
now think, and says nothing of the dating. (A day is 0.35 second of a term a quarter-year off a star's
aberration; 1.28 days are 0.45 second.) The 23 stars are the one place where the rows lean: by the day from
noon they ask the instants 0.21 of a day earlier, and 542 of 1951 rows a day too late make 0.28; sorted, they
ask nothing. One and a half ranges: a lean, not a choice.

DO THE OBSERVATIONS CHOOSE? No (fixed270.out): the six stars' sum of squares is 267.71 from noon, 266.46 by
your sorting, 265.47 with my mendings; a row's variance is 0.53.

## 5. What falls in my reports 98 to 116

The sentences (I name the kinds; the reports that hold them in brackets):
- "The dates are days from noon", said as a fact or taken as a condition (98; 100; 106; 107, which said "All of
  this supposes the lines were taken at the passage in the day from noon"; 109, which wrote "the dates are
  days from noon"; 110). It falls for the 542 morning rows that the register dates by the civil morning. It
  stands for the evening rows and for the night rows.
- "Today's aberration at the passage" in every fit from report 104 on (104 to 112, 115, 116): right for 1409
  rows, a day late for 542. Every figure made with it moves a little; the chief ones are in section 6.
- "Busch's column stands a third of a day to nearly a whole day before the star's passage" (107, 109, 110,
  111): measured against the passage in the day from noon for every row. For a row of the civil morning the
  passage is a day earlier, so the column stands that much less early or stands late: for gamma Draconis,
  whose star's part is 0.97 of a day, it is then right to 0.03 of a day. "A correction taken too early"
  stands for evening and night rows only. Of the six stars' 516 rows 142 are moved (gamma Draconis 48 of 171,
  beta Draconis 39 of 139, eta Ursae Majoris 29 of 88, the three opposite 26 of 118).
- What does NOT fall: how Busch's column was made (report 109: his table entered with the date and the year's
  fraction and without the star's part). That is a finding about his table and his column, whatever the dates
  mean. But report 109's count "by Bessel's rule in 33" rows and its reading that Bessel's rule would have
  been right were made with the day from noon; for the civil-morning rows Bessel's rule would have been a
  day late, and his plain entry nearly right.
- Report 107's season of the swing with today's aberration (20 February), and the page's "seven weeks": with
  the sorted instants the three reckonings are 0.384 on 10 April; 0.312 on 7 March; 0.152 on 4 March (size
  20.172); and with the stretch 0.498 on 30 March; 0.462 on 4 March; 0.333 on 2 March (size 20.240). The
  move from his April to today's reckoning is five weeks, not seven, and the swing shrinks by more (0.38 to
  0.31) than was said (0.38 to 0.36).
- Reports 115 and 116: the year-apart comparison uses no instant beyond the aberration and moves little; I
  did not make it again. The two accounts of report 116 still tie.

## 6. The chief figures with the sorted instants (fixed270.out)

N: every date from noon. S: your class file as it stands (first, first*, mane, unjoined, unsure: the civil
morning; night, night*: the morning after). S+: with my 12 mendings and my sorting of the six stars' 17
unsorted rows. S2: S+ with the other unsorted rows before 2.5 h taken for the night.

    the six zenith stars, the stretch a level     yearly term         aberration   stretch   two accounts
    N                                             0.366, 16 Feb       20.219       +0.777    267.71 / 268.20
    S                                             0.333, 2 March      20.238       +0.799    266.46 / 266.63
    S+ and S2                                     0.333, 2 March      20.240       +0.801    265.47 / 265.54
    yours                                         0.331, 2 March      20.237       +0.797    266.18 / 266.17

    all 23 stars, twenty years, at the passage    no level            the stretch a level
    N                                             20.137              20.186 (level +0.774)
    S                                             20.162              20.209 (level +0.749)
    S+                                            20.164              20.211
    yours                                         20.163              20.211

Yours are made again within 0.003 (the sums of squares within 0.5; I shift the Sun's place with the instant
and you may not). The dozen class errors and the unsorted rows are worth 0.002.

## Findings

1. REQUIRED. Mend the sorting rule: a morning row that follows a morning row of a later hour under its date is a
   night row (9 rows: 24 October 1727 new style S07, S08, S09, S11; 5 February 1728 S16, S17, S18; 8 January
   1731 S16, S18).
2. REQUIRED. 25 November 1727 new style, S16, S17, S18: first, not night (the date mark "14." was missed).
3. REQUIRED. Sort a session whole and do not set "the unsorted" civil when they cross in the small hours (12
   rows before 2.5 h; the block of 17 February 1728 runs from 0.3 to 3.1 h). The register's own case (6 May
   1728) puts a session that begins after midnight under the evening's date.
4. REQUIRED. On the pages, tell the reading with its three parts and say which rows are proved: dawn rows that
   head a date with later rows, or with "Mane" (proved); rows that go on with a night (proved); dates with
   morning rows only (by the habit: half of my sample of first rows). Not "the dates are civil days".
5. REQUIRED. "A correction taken too early" and "most of a day earlier, or more": true of evening and night rows;
   for the 142 civil-morning rows of the six stars Busch's column is not early by that. The page's table and
   "seven weeks" change (section 5).
6. SUGGESTED. Quote Bradley's own words for the dating: "Friday, Aug. 25. Mane" (a Friday), "This morning"
   under "Mane. 4.", "before I went to bed", and the two wire notes; they are better than any fit.
7. SUGGESTED. Drop the old line of the free day as evidence either way, and say why (it is near one day under
   both readings beside a yearly term). The 23 stars' lean (-0.21 +- 0.14 against +0.09 +- 0.14) may be told
   as a lean.
8. SUGGESTED. The letter: 0.126 and 0.135 are both below what rounding to the half second makes (0.144); say
   that the letter does not choose between the sorted reading and the day from noon.
9. SUGGESTED. Busch's date for zeta Ursae Majoris of "6 Mane" December 1727 is the 5th: one row where his date
   is not the register's. Worth a search for others before "Busch's table has the register's dates" is said.
10. SUGGESTED. The join places two rows of p. 215 and the rows of pp. 261-262 under pp. 214 and 260; the page
    heads were lost there. No class hangs on it that I found.
11. SUGGESTED. Your count of the six stars' unsorted morning rows is 16 in the message and 17 in the file.

## What I did not check

- The register beyond the 37 pages or parts I opened in this job (printed 205, 209, 212, 214, 215, 217, 218,
  219, 221, 222, 229, 231, 232, 234 to 237, 239, 240, 241, 243, 246 to 251, 255, 256, 258 to 262, 264, 265,
  268) and the five of the earlier jobs (223 to 226, 233). I did not read it through for a date that needs
  the day from noon; I searched your class file for the cases that could be one and read those.
- The nephew's column and Bradley's own reduction (Rigaud p. 302 on): not opened.
- Your programs parse2.py, mane.py, runfix.py, dawn.py, dawn2.py, letter2.py: not read beyond mane.py's head.
  Your re-made outputs under fixed/: only the figures you name were made again.
- The classes outside my sample and outside the cases of section 2: 40 of 570 sorted rows were held to the
  scan, and 13 more by the search.
- Report 109's table of Busch's column was not made again with the sorted instants; what I say of it in
  section 5 is arithmetic on the star's part of a day.
- The year-apart comparison of report 115 and the made-up tables of report 116: not made again.

## Commands and files

All under ~/night/check/s270/ (run as: timeout N nice -n 15 ~/ipd/.venv/bin/python -I -B NAME):
- sample270.py -> out/sample270.out: the sample of 40 and the 17 unsorted rows, with pages.
- order270.py -> out/order270.out: rows whose class the order of hours contradicts.
- look270.py -> out/look270.out: Busch's rows for a star and a stretch, to hold to the register's figures.
- counts270.py -> out/counts270.out: counts from your class file.
- letter270.py -> out/letter270.out: the letter's computed column under three readings.
- fixed270.py -> out/fixed270.out: the chief figures under N, S, S+, S2; the page's table; rows moved.
- day270.py -> out/day270.out: the day left free.
- tiny270.py -> out/tiny270.out: the weekday, the hours of the blocks read, the size of a day.
- crop270.py: cuts a part of a page. lookup270.py -> out/lookup270.out: this report's figures looked up.
- start270.sha, start270.time; end270.sha at the close.
- work/: pictures of the register's pages. None in rep/.

## Closing checks

- Your named files (30 fingerprinted): unchanged from my start to my close (start270.sha against end270.sha,
  the same). No file under ~/register, ~/step1728 or ~/busch/rest/after/fixed is newer than my start.
- The lookup (lookup270.out): 269 figures in this report, 19 not found as they stand (some twice, with and
  without a comma after them), each looked at by hand: 98, 104, 110, 111 and 117 are reports; 215, 218, 221,
  231, 235, 246, 255 and 302 are printed pages.
- Lines longer than 118: 0. Bytes outside plain ASCII: 0 (report, programs, outputs). The sweep for harness
  paths, addresses and identifiers: 0. The two avoided words: 0.
- The names pass: clean on s270/rep and on the whole folder.
- s270/rep holds the programs, their outputs, the fingerprints, the start time and this report; no picture.
- Nothing of mine is running; no run went past its time limit.
- My slips.
  1. The larger one is old. Report 109 wrote "the dates are days from noon" as a fact; report 107 had it as
     a condition; I took it from the earlier sheets and never held it to the register, which was shut to me
     then. And in job 115 I read pp. 224, 225 and 233 for their notes and did not see what the order of their
     rows says of the dating, though the 13th of December stands there with its morning first.
  2. sample270.py was first run with the system's Python, which has not the library my star reader loads;
     run again with the project's.
  3. letter270.py at first left two dates of gamma Draconis that cross after midnight out of my sorting, so
     that they fell to the civil reading and gave 0.192; set by the scan (pp. 235, 236) the figure is 0.126.
  4. The first draft of this report counted forty-one dates (one of them has a night row and no afternoon
     row after its morning: forty), gave "5.7 h" for the latest night row from an hour reckoned in my head
     for a star that is not in Busch's table (now 5.0 h and 6.1 h, from programs), and said 39 pages for 37.

Counts: REQUIRED 5, SUGGESTED 6. Finished 21:47 UTC, 16 December 2026 (the shell's clock).

FINISH 11 (REQUIRED 5, SUGGESTED 6)
