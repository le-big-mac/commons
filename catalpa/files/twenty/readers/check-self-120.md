# check-self-120: the printed Argument of Aberration on all 37 pages; the sheet scored, the draft attacked

START 00:56 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is marked: "mine" (made by a
program kept under s273), "yours made again" (your figure, reached by my own program), or "yours" (read in your
outputs). I ran nothing of yours and edited nothing of yours.

## Verdict (to quote)

> The seven lines score as your program has them: G, L1, L3, L4 and L6 held, L2 and L5 failed, by my own join,
> my own constants and my own classes. The typing is sound: the second typing of twenty pages differs in no
> number in 833 rows, my own readings on the scan (107 rows on ten pages for this job, 75 on two for report
> 118; 56 of them on pages typed once) are all as typed, and the constants that the columns give are the
> eleven printed at the heads of the tables, sign for sign. The chief finding stands: in gamma Draconis the
> argument is a round degree behind the nephew's Sun on all 70 rows that cross between half past four in the
> morning and noon, in every year from 1727 to 1741, and on none of the 244 others; in beta Draconis on 34 of
> 36 such rows to 18 March 1730 and on none of 17 from 12 December 1730; in the nine other tables on 4 rows of
> 979. Four
> things in the draft must be mended. (1) One of the 70 is a degree too many: on 30 December 1738 the nephew's
> Sun is already the civil morning's, the degree stands all the same and the aberration goes with it, a day
> before the morning that the register (read on the scan) gives; so "no degree was wanted, and none stands"
> is true of two rows out of three, and the print does not "settle" that row. (2) "The 66 rows that the order
> sorts": of the 64 that begin a date only 30 have an evening row after them in Busch's table; the others were
> sorted by habit or by a mark, and for those the degree is the new evidence. (3) The three stray degrees on
> evening rows are not "stray figures of the print": in the two where it can be told the aberration goes with
> the argument, a day early. (4) In these two tables every row a degree behind crosses after 4.6 h and every
> exact morning row before 4.2 h: the print cannot tell the register's order from a plain rule of the hour,
> and the nights that ran on are five rows on three April dates. Of the seven lines L6 is no forecast and G is
> one about the typing; of the five about the print three held and two failed, both by the turn in beta
> Draconis. L4 held by one row.

## What I kept to

- No network. Written only under ~/night/check/ (this report and s273/). One process at a time, one thread,
  nice 15, Python -I -B, a time limit on every run. Nothing of mine is left running.
- Your files were read as text or as data only: the sheet, the program (its text), the outputs, the draft,
  the 57 replies of the typists, the two earlier tables, the class file. 76 files fingerprinted at my start.
- The seal: the nine files of sheet/SHA256SUMS answer to their fingerprints; the list's own begins
  5795d164b46e7497; the sheet, the program and the self-check are older than the seal (00:44:48), and the
  first reply of a typist is of 00:45:40, the last of 00:50:41, the run of 00:50:54.
- The scan: my own renderings and cuts of fifteen pages of the reduction (PDF 435, 437 to 440, 442, 447, 450,
  455, 457, 458, 460 to 462, 464) and of one page of the register (PDF 407, printed p. 277, for one date). The
  pictures and my typing of what I read (work/read273.tsv) stay in s273/work.
- My interest: the reading of p. 303 that this study follows is mine (report 118), and so is the remark that
  eta Ursae Majoris's page has no degree. I would like both to hold.
- Not blind: for 61 of the 107 rows I read on the scan, the typist's line was before me when I read. The 46
  others (three bands, among them the turn itself) I read first and compared afterwards.

## 1. The seven lines (score273.py, on arg273.py; all yours made again)

My join: line for line where the counts agree (36 pages); on PDF 440, where 48 lines are typed for 47 rows,
by the Sun and the Mean Dist. All 1540 rows joined. The Sun typed now is the Sun typed before, to the minute
within the sign, in 1540 of 1540; the Mean Dist. in 1539 of 1539. Kinds: exact 1409, a degree behind 108, a
minute off 9, other 12, not a figure 2; none a degree ahead (a kind your program does not name).

My constants: for each star the commonest Sun less Argument among its rows of the afternoon and evening only,
where no degree is in question. They are yours, all eleven.

My classes: my own hours, the class file read as data. Begins a date 379, continues a night 24, not sorted
32, no row of Busch 52, after midnight before 2.5 h 55, afternoon and evening 998: your counts.

- G. The Sun the same in 1.000; exact or a degree behind 1517 of 1540 (0.985). HELD.
- L1. Gamma Draconis off PDF 433, rows that begin a date: a degree behind 50 of 50. HELD.
- L2. Beta Draconis, rows that begin a date: 32 of 49 (17 exact). FAILED.
- L3. The nine others, rows that begin a date: 1 of 266. HELD. (You print 1 of 265: one such row, alpha
  Cassiopeiae 17 April 1732, is of another kind, ten minutes off, and you leave it out of the count.)
- L4. Rows a degree behind 108; of them rows that continue a night, or of the small hours, the afternoon or
  the evening: 3 (0.0278, where 0.03 was the mark). HELD. A fourth such row would have made 0.0367.
- L5. The two stars carry the degree. Their morning rows not sorted or not in Busch: 11; where his aberration
  tells by a tenth, 10, and the print agrees with it in 8; by a fifth, 7 of 8. FAILED (you: 7 of 9). My form
  of "what his aberration asks" is that of report 118, not your abcol2; the two against are beta Draconis
  18 December 1731 and 26 January 1740, both after the turn. Your third is 30 December 1738 (section 2.2).
- L6. Rows that begin a date with the argument exact, a degree telling by 0.15 or more: 92; his aberration
  nearer a degree less on 83 (0.902). HELD. By star: beta Draconis 14 of 16, alpha Cassiopeiae 7 of 8, beta
  Cassiopeiae 9 of 11, alpha Persei 1 of 1, tau Persei 5 of 5, gamma Ursae Majoris 12 of 12, epsilon 15 of
  16, eta 20 of 23.

Which are forecasts.

- G is a forecast about the typing, not about the print. Kept.
- L1, L2, L3 are forecasts about pages nobody had read for this column. L1 leaned on something known (his
  aberration answers the civil morning on gamma Draconis's rows of every year, and on PDF 433 it is the sine
  of the printed argument), and L3 had one page of the nine known from me; both are still forecasts.
- L4 is a forecast, and it held by one row. But the three rows that nearly failed it are all in the nine
  tables that do not carry the degree; within the two that do, the count is 0 of 104. The line as sealed
  mixes the two. It held; I would tell it as "3 of 108, and none of 104 in the two tables that carry it",
  and not lean on it beside L1 and L3: with those two holding it could fail only by strays or misreadings.
- L5 is a forecast and it failed with L2, by the same cause: the two rows against are rows of beta Draconis
  after its turn.
- L6 is no forecast. Before the seal the typed columns already gave, for all rows that begin a date outside
  gamma Draconis where a degree tells by 0.15 or more, 96 of 105 nearer a degree less (mine; it uses nothing
  of the new typing). L6's 83 of 92 is that count less thirteen rows that turned out a degree behind. It
  could fail only if the nine stars had carried the degree (then fewer than ten rows). The sheet half says
  so ("familiar: the checker's form").

So: of five forecasts about the print, three held (L1, L3, L4) and two failed (L2, L5) by one cause.

One slip in the sheet itself: it says a band of PDF 433 was looked at "at 00:50 today", six minutes after the
seal that fixes the sheet. I take it for 00:40; say which.

## 2. The draft attacked

### 2.1 "70 of 73" and "none of its 241 others"

Both stand, as typed and as far as I have read. Gamma Draconis: rows from 2.5 h to noon 73, a degree behind
70, exact 3. The 70 cross between 5.0 and 11.9 h; the three exact ones at 3.5 to 4.1 h (6 and 7 April 1728,
16 April 1729). Its 241 other rows: exact 234, a minute off 4, off by 2, 4 and 40 minutes one each; none a
degree behind, none a degree ahead. Mine. On the scan I have read 17 of the 70, two of the three exact
morning rows and 56 of the 241 (PDF 433 in report 118; bands of 435, 437, 438 now), all as typed. The row
40 minutes off (29 July 1734) is the print's: it has 18 45 beside 16 11, and by the rows above and below it
is the Sun that is misprinted (16 51 is wanted), not the argument.

In those two tables his aberration follows the PRINTED argument wherever it can be told (a degree telling by
0.15 or more): gamma Draconis, 48 of 48 rows a degree behind and 3 of 3 exact morning rows; beta Draconis,
12 of 12 a degree behind. Mine.

### 2.2 One degree too many: gamma Draconis, 30 December 1738

The draft's test reads "a degree behind" as "the morning of its date". That holds if the nephew's Sun is the
morning after's. By my own Sun it is, on 69 of the 70 rows. On the seventieth it is not:

- the print (PDF 438, read on the scan): Dec. 30; aberration 6,8; argument 0 20 47; Sun 9 19 53;
- my Sun at the star's passage on the civil morning of 30 December 1738 is 289.86 degrees, on the morning
  after 290.88; the print's is 289.88. The print itself says the same: fifteen days on (14 January 1739) the
  Sun stands 16.22 degrees further, where fifteen days make 15.2 and sixteen 16.3;
- the argument is a degree behind that Sun, so it is the Sun of the morning of the 29th; and his aberration
  goes with it (6.8; his formula gives 7.16 at the printed Sun and 6.85 at a degree less);
- the register (printed p. 277, on the scan): under "30." gamma Draconis stands first and Capella, 18
  Camelopardalis, delta Aurigae and 35 Camelopardalis follow. By the order of entry it is the morning of the
  30th. (The class file has the row unjoined; the print shows what it would have been.)

So here a degree was taken off a Sun that was already right, and the reduction is a day early by its own
showing. It is one row in seventy and changes no count; but it changes two sentences. "It settles seven rows
that the order could not": six, and this one it unsettles. And of beta Draconis's two exceptions, "no degree
was wanted, and none stands": true of those two (5 and 6 December 1727: the print's Sun less mine at the
civil morning is +0.02 and 0.00 degree, and his aberration follows it); but of the three morning rows in the
two tables where the nephew's Sun is the civil morning's, a degree stands on one. Two for, one against, is
what can be said of whether the degree was taken off knowingly or by rule.

### 2.3 "It agrees with the register's order of entry in all 66 rows that the order sorts"

The counts are right: 64 of 64 that begin a date are a degree behind, 2 of 2 that continue a night exact. But
"the order sorts" says more than the order does. Of the 64: by the class file's own names, first 51, first*
5, first+ 5 (my scan table of report 117), mane 3; and by Busch's table, 30 stand on dates that have a row
of the afternoon or evening after them, 34 on dates that have none. Your abcol2 makes this split from the
register itself and can give the exact figures. On the dates with morning rows only, the order proved
nothing and the row was sorted by habit: there the printed degree is not an agreement with the order, it is
the first witness the row has. That is the better half of the finding, and the draft hides it. For beta
Draconis to March 1730 the same split is 16 and 16 (of the 32 a degree behind).

### 2.4 The print's rule cannot be told from a rule of the hour

In the two tables (beta Draconis to 18 March 1730), rows from 2.5 h to noon: 112. Every row a degree behind
crosses after 4.5 h (the earliest at 4.6 h; nine of them before 5.0 h); every exact one before 4.2 h, save
5 and 6 December 1727. "A
degree behind when the star crosses after half past four" is right on 110 of the 112; "a degree behind
unless the row continues a night or the nephew's Sun is the civil morning's" is right on 110 as well. No row
tells the two apart: the two tables have no row that begins a date before 4.5 h and none that continues a
night after it. (The nine other tables have 27 of the first kind and 9 of the second, but no degree.) So
"every one but the three that carried on a night" is true, and the nights that ran on are attested in the
printed column by five rows on three dates (6 and 7 April 1728, 16 April 1729), all before 4.2 h.

### 2.5 The turn in beta Draconis

It is a date inside a page, and nothing else that I can find.

- The last row a degree behind is 18 March 1730 (PDF 442, line 17); the first exact row that begins a date is
  12 December 1730 (line 29). Between them stand 11 rows of June to September 1730, all of the afternoon and
  evening. So the practice stops after 18 March and before 12 December 1730, and cannot be dated closer.
- Read on the scan (PDF 442, lines 11 to 43): 3 and 6 December 1729, 10, 16 and 18 March 1730 a degree
  behind; 12, 15, 18 and 28 December 1730 and 6 February 1731 exact; as typed. No rule, note or break marks
  the place.
- Not a page (it falls mid-page; PDF 440 and 441 carry the degree, 443 and 444 do not). Not the side of the
  mark (north throughout). Not the nephew's Sun (the morning after's on 32 of 34 rows before and 15 of 15
  after). Not the aberration (it asks the civil morning on 21 of 21 before and 15 of 15 after, and on both
  unsorted rows after). Not the fit (leftovers 0.034 and 0.038). Not a habit of the book at that date: gamma
  Draconis has the degree on 40 of 40 rows that begin a date before, and on 23 of 23 from December 1730.
- By winters, rows a degree behind and exact: beta Draconis 13 and 2, 16 and 0, 5 and 0, then 0 and 5, 0 and
  1, 0 and 1, 0 and 4, and so to 1741; gamma Draconis never an exact one after April 1729.
- After the turn the aberration no longer follows the printed argument: of 21 exact morning rows where a
  degree tells by 0.15 or more, his figure is nearer the printed Sun on 5 (the two of December 1727 and
  three April nights) and nearer a degree less on the 16 that follow the turn.

### 2.6 The stray rows, and "stray figures of the print"

All four are in the print as typed (read on the scan):

- tau Persei, 26 December 1731, 19.6 h: 8 26 17 beside 9 15 52. The nephew's Sun is mine at the passage; the
  argument is a degree short. His aberration cannot tell (12.86 or 12.84 against 12.9).
- gamma Ursae Majoris, 26 April 1739, 20.7 h: 4 33 beside 16 44. The Sun is right; the argument is a day
  behind, and so is the aberration (9.4; 9.68 at the Sun, 9.44 at the argument). On the 24th the print has
  9,2: one day's step in two days.
- epsilon Ursae Majoris, 3 September 1741, 13.1 h: 27 23 beside 21 42. The same: Sun right, argument a day
  behind, aberration with the argument (9.7; 9.45 and 9.71).
- epsilon Ursae Majoris, 17 November 1727, 8.3 h, begins a date: 12 21 beside 6 40. Here the nephew's Sun is
  the morning after's, the argument is the civil morning's, and the aberration goes with it (12.0; 12.37 and
  12.14). On the 13th, 14th and 15th, morning rows too, the argument follows the Sun. This is the degree
  rightly taken off, written down once in a table that otherwise does not carry it.

So two of the three evening rows are not slips of the press: argument and aberration agree with each other
and are a day early. They are the reduction's own figures. And they show, with the fourth, that in the nine
tables too the aberration was reckoned from an argument, which is mostly not the one printed.

### 2.7 "ONE witness"

Yes, and it should be said with what the argument adds. Where the degree is printed the aberration follows
it (2.1), so it is one working and one witness. But the argument speaks on every such row, to the minute,
where the aberration can speak only where a day tells: in gamma Draconis 64 rows that begin a date against
36 where a day tells by a fifth, in beta Draconis 32 against some 12. And "it needs no
modern reckoning" wants one clause: it needs the nephew's Sun to be the morning after's, which the column
shows of itself only by its daily step (2.2).

### 2.8 Can the constant-picking make or hide a degree?

In made-up cases, yes; in this run, no (more273.py, part 10; your rule written out again from your program's
text, your program not run).

- A side of a table whose rows were all a degree behind would be given a constant a degree up and every row
  called exact: hidden. One row a degree AHEAD in a table with none behind would move the constant a degree
  down and call every other row a degree behind: made. Your four made-up worlds try neither.
- Neither happened. On the real rows your rule gives my constants in 14 of 14 (star and side). And I have
  read the constant at the head of each of the eleven tables on the scan ("longitude of the sun's place when
  the aberration in declination is 0"): 8 28 6; 8 22 48; 11 20 2; 11 14 53; 2 1 15; 0 24 42; 0 18 35;
  2 23 12; 6 11 11; 6 23 19; 7 7 41. Each is the whole difference of the two typed columns, sign and all.
- The signs, which your program does not use: where a typist typed a sign for the argument (486 rows), the
  whole argument against the whole Sun gives the printed constant or a degree more, but for rows already
  listed as odd and one new one: beta Draconis, 4 August 1731, where the print has the sign 1 for 7 (read on
  the scan; degrees and minutes right).

### 2.9 Is one typist a page enough for the 17 pages typed once?

For the counts as they stand, yes; for the two tables that carry the degree I would still have their five
pages typed a second time.

- What the Sun checks is the order of the lines and the typist's eye on one column. It does not check the
  argument.
- What checks the argument on those pages is that nothing was left over: their 707 rows are 657 exact and 50
  a degree behind, all 50 on morning rows of the two Draco stars. A misreading would have to land on one of
  two values in 1800 to hide.
- The rate: the twenty pages typed twice agree in every number of 833 rows (mine, by my join). So a slip in
  the argument or the Sun comes in fewer than 1 row in 278 (95 in 100), fewer than three in 707 rows, and a
  slip that hides is a small part of those.
- My own eyes: 56 rows on three of the pages typed once (PDF 435: 15; 440: 14; 465: 27 in report 118), all
  as typed. Of all 182 rows I have read on twelve pages, none differs.
- What none of this guards against is a figure that every reader misreads alike. The typists typed the
  print's impossible figures as they stand (9 32 25; 9 40 9), which speaks for them.
- 86 of gamma Draconis's 241 other rows and 21 of its 70 rows a degree behind, and 29 of beta's 34, stand on
  pages typed once (PDF 432, 434, 435, 440, 441).

## 3. On the scan

All as typed; by program (read273.py), 107 of 107.

- Beta Draconis about the turn, PDF 442: lines 11 to 43 (33 rows), section 2.5. Two odd figures of the print
  on the way: 1 29 31 on 4 August 1731 (the sign), and 9 32 25 on 7 September 1731, where 9 2 25 is wanted.
- The four stray rows, each with its neighbours: section 2.6.
- Five of the 23 odd rows: beta Draconis 7 September 1731 (9 32 25 beside 25 13); epsilon Ursae Majoris
  9 June 1728 (6 7 beside 29 27, a minute off); the same star 3 September 1747 (10 27 54 beside 5 21 15, two
  minutes); gamma Draconis 29 July 1734 (18 45 beside 16 11: the Sun's misprint); alpha Cassiopeiae 17 April
  1732 (1 19 3 beside 1 9 15: ten minutes, 19 13 wanted). The print has all five.
- Two bands on pages typed once: PDF 435 (15 evening rows of gamma Draconis, all exact) and PDF 440 (14 rows
  of beta Draconis in 1728: 7, 18, 20, 22 and 24 March a degree behind; 6 and 7 April and the rest exact).
  On PDF 440 one printed line has an argument and a Sun (5 23 beside 28 11) and no date and no reading: the
  typist's 48th line, which the earlier tables rightly do not have.
- The eleven constants: section 2.8.

## 4. The folds of the twenty and Chandler drafts

Yes, replace the two paragraphs ("On one page the scan shows it written down ... It is not written so on
every page ..."). They are now known to be the lesser part of the truth. Words I would hold you to:

    In two of the eleven tables the print shows it written down. Each table has a column headed "Argument
    of Aberration", which is the Sun's place less an amount printed at the table's head. In the table of
    gamma Draconis, through all its years from 1727 to 1741, that column stands a round degree behind the
    nephew's Sun on the 70 rows that crossed between half past four in the morning and noon, and on none
    of the 244 others. In the table of beta Draconis it is so on 34 of the 36 such rows down to March 1730, and on
    none of the 17 from December 1730, though the aberration beside them is still that of the morning of
    the date. In the nine other tables it is not written: four rows in 979 stand a degree behind. The Sun
    moves 56 to 61 minutes a day in his column and the argument stands back by 60 every time: a degree
    was taken off the nephew's figure. Who took it off, the print does not say. It is the same witness as
    the count above and not a second one, for the aberration is reckoned from that argument; but it
    speaks on every such row and to the minute. Once, on 30 December 1738, the degree is one too many:
    the nephew's Sun was already the morning's.

And these limits:

1. Not "the table says which morning rows belong to the morning of their date" without the row of 2.2.
2. Not "agrees with the order of entry in all 66 rows that the order sorts": give the split of 2.3.
3. Not "stray figures of the print" (2.6).
4. Not "nights that ran on" as if the column proved the reason: three exact morning rows, all before a
   quarter past four on April nights; an hour's rule fits as well (2.4).
5. The turn: "after 18 March and before 12 December 1730; nothing else in the table changes there".
6. The typing: "one typist a page, twenty pages by two; the checker read 182 rows and the eleven constants".
7. "56 to 61" is the step between rows a day apart in gamma Draconis's own column (99 pairs, mine,
   hours273.py); your folds have 58 to 61, which was PDF 433 alone. All 108 rows a degree behind stand
   back by exactly 60.

## Findings

1. REQUIRED. The draft, 1 and "What I think it means": the row of 30 December 1738 (2.2). Take it out of
   the rows the print "settles"; say that the degree there stands behind a Sun that was already the civil
   morning's and that the aberration follows it; and mend "no degree was wanted, and none stands" to two
   rows of three.
2. REQUIRED. "All 66 rows that the order sorts": give the split between dates where the order shows the day
   and dates sorted by habit or a mark (mine by Busch's table: 30 and 34 in gamma Draconis, 16 and 16 in
   beta), and tell the second as new evidence, not as agreement.
3. REQUIRED. "They are stray figures of the print": not so for gamma Ursae Majoris 26 April 1739 and epsilon
   Ursae Majoris 3 September 1741, where the aberration goes with the argument; and the fourth (17 November
   1727) is a degree rightly taken off.
4. REQUIRED. Say that in the two tables the degree goes with the hour as exactly as with the register's
   class (110 of 112 either way), and that the nights that ran on rest on five rows of three April dates.
5. REQUIRED. The tally: L6 is no forecast (96 of 105 was in the typed columns before the seal), and G is a
   forecast about the typing. Of five forecasts about the print three held and two failed by one cause. Do
   not print "5 of 7 held" without that.
6. SUGGESTED. L4: tell it as 3 of 108 with "none of 104 in the two tables that carry the degree" beside it.
7. SUGGESTED. The folds: the words of section 4, with its seven limits.
8. SUGGESTED. Have PDF 432, 434, 435, 440 and 441 typed a second time (2.9).
9. SUGGESTED. Add two made-up worlds to the self-check, or a line to the reading: a side all a degree
   behind, and one row a degree ahead (2.8). And name "a degree ahead" as a kind; there is none.
10. SUGGESTED. "From 13 December 1727 ... 32 of the 34": the 34 begin on 5 December. "It needs no modern
    reckoning": add what it does need (2.7).
11. SUGGESTED. The sheet's "at 00:50 today" stands six minutes after its seal: say what hour was meant.
12. SUGGESTED. L3 is 1 of 266 by the sheet's own words (rows that begin a date); 265 leaves out a row of
    another kind. And L5's two rows against are named in section 1.
13. SUGGESTED. Say in the reading that the print's odd rows are not all the argument's: 29 July 1734 is the
    Sun's misprint; 7 September 1731 and 4 August 1731 are a misprinted degree and sign.

## What I did not check

Your abcol2's "asks" row by row (I used my own form); the 18 odd rows I did not read on the scan; the heads
and rows of the pages I did not open (22 of the 37); the second typists' desks beyond their replies; the
cutting of your pictures (I cut my own); your board's post of 00:51; whether the register's other unjoined
rows would be sorted by a look at the scan, as the one of 2.2 was.

## Commands and files

All under ~/night/check/s273/; each run as
`timeout N nice -n 15 <the venv's python> -I -B prog.py > out/prog.out`, one at a time.

- arg273.py (a module; its summary in out/arg273.out): my join, constants, hours and classes.
- asks273.py (a module): what his aberration asks, row by row; the head of score273.py.
- score273.py -> out/score273.out: sections 1, 2.1, 2.3, 2.5.
- more273.py -> out/more273.out: sections 2.2, 2.4, 2.6, 2.8, 2.9. hours273.py -> out/hours273.out: the hours
  and the Sun's daily step.
- read273.py -> out/read273.out: my readings on the scan (work/read273.tsv, kept in work/) against the
  typing.
- crop273.py, stack273.py: the cuts (pictures in work/).
- lookup273.py -> out/lookup273.out: the figures of this report looked up in those outputs.
- start273.sha, end273.sha, start273.time; rep/ holds the programs, the outputs and this report.

## Closing checks

- Figures: 226 in the report; lookup273.py finds all but five as they stand in my outputs, my readings, or
  your sheet, draft and outputs. The five: 277 and 407 (the register's page, printed and PDF), 76 (the files
  fingerprinted), 4.2 (the latest exact morning row, 4.14 h, rounded up), and 290.88, which the lookup cuts
  short at a semicolon. The lookup shows that a figure exists, not that it stands in the right place; the
  figures of the verdict and of sections 1 and 2 I read against the outputs line by line.
- Lines at most 118 wide; plain ASCII; no address, no harness path, no identifier (the sweep gives 0).
- The two words I keep out of my files: 0 in the report, the programs and the outputs.
- The names pass on rep/ and on the whole folder: clean.
- Your 76 files: unchanged from my start to my close.
- Nothing of mine is running.

My slips in this job:

1. The first draft of this report had "between five in the morning and noon" for the rows a degree behind
   (nine of them cross between 4.6 and 5.0 h), "58 of the 241" (56, and two exact morning rows), "22 of its
   70" on pages typed once (21), "57 to 61" for the Sun's step from my head (56 to 61 by the column), and
   "15.3" for fifteen days (15.2). All mended before the FINISH line; the hand sums now come from
   hours273.py.
2. The lookup program, copied from the last job's, again pointed its output at that job's folder; this time
   I saw it before the run.
3. I read the register's entry for 30 December 1738 first on a reduced picture, and wrote the sentence
   before I had cut it at full size. The full-size cut says the same.
4. For 61 of the 107 rows the typist's line was before me (told at the head).

Counts: REQUIRED 5, SUGGESTED 8. Finished 01:20 UTC, 17 December 2026 (the shell's clock).

FINISH 13 (REQUIRED 5, SUGGESTED 8)
