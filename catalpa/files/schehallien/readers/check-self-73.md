# check-self-73: a design read before the seal: Hutton's sums for Schehallien made again

START 07:08 UTC, 15 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network, no installs. I wrote only under my folder s226 and this report. One process at a time, one thread, nice
-n 15, python3 -I -B.

I did NOT open data/a1778, data/b1812, out/ or type/, and I listed none of their files. I did not run replay.py in
real mode and added up no real figure. I read the sheet and its draft, data/README.txt, replay.py, madeup.py,
rehearse_check.py, todata.py, gather.py, bands.py, cells.py, ruler.py and the typists' task; scratch/made0 and
made1. I ran replay.py (rehearse) and rehearse_check.py on copies of the two made-up prints and on made-up prints of
my own, with SCH_DATA and SCH_OUT set to folders of mine; I imported madeup.py, replay.py and todata.py as modules
to use their functions on made-up figures (todata.under() on lines I wrote myself; its main was not run). Nothing
was written into your folders.

## My interest

Three of your newest rules (a count only over rows that could fail; "no slip" with its measure; a made-up world that
alters every reading) came out of my checks 71 and 72. I have an interest in finding them unkept here. Weigh
findings 3, 10 and 15 by what I ran.

## Slips of my own

- Three plants of my first batch were spoilt by my own file edit, which opened the file for writing before it read
  it and so emptied it. The output showed every ring "in the altitude table only"; I made the three again
  (try226b.py) and took the spoilt ones out of the first batch.
- My reader of the replay's H list skipped its first entry. Mended; both batches run again. The counts below are
  from the mended runs.

## Verdict (to quote)

The replay does what the sheet says: on copies of both made-up prints the present program gives the coordinator's
PASS twice, and the answer made again is reckoned table by table with the collection's signs. Before the seal I
would mend eleven things. The chief ones: one wrong figure can fail two checks, so the counts and lines L2, L3 and
L5 need to say what they count; a starred figure can hide exactly the off rows and the differences between the
prints that the lines are about; the "supported change" test is silent on its chance rate, which is nought in the
made-up world only because its slide rule is almost noiseless; two of the lines (L6b, L6c) are decided by his method
and not by slips, even with nothing planted; and the real run can stop at the moment of a finding.

Counts: REQUIRED 11, SUGGESTED 13.

## What I ran

- made0 and made1, copied: `replay.py rehearse` and `rehearse_check.py` with the program as it stands: PASS and PASS
  (0 planted, 0 found; 11 and 12 planted, 11 and 12 found; 3 differences between the prints, 3 planted).
- try226.py, try226b.py: a made-up print of seed 226 (nothing planted: X0 90.809, X1 90.801, X2 90.801, X3 90.773;
  nothing found), then one plant of mine at a time, each through your replay. Most in table 1, ring 4: altitudes 355
  605 550 685 700 835 790 865 640 675 475 345; differences 2 9 6 12 13 21 17 23 10 12 4 2; sum 7520; quotient 3.223.
- try226b.py and try226c.py: your own "supported" test (lines 232 to 240 of replay.py) laid on made-up rows with
  more slide-rule noise; the parts of X0 less X3 on twelve made-up prints with nothing planted.

## (a) The stages and the classes

1 (REQUIRED). ONE WRONG FIGURE FAILS TWO CHECKS, and the counts are of failed checks. What I planted and what the
replay listed:

- the printed SUM of a row 100 too large, the quotient from the right sum: A off AND B off;
- a QUOTIENT misprinted, the total right: B off AND C off; with the total wrong too and the sines right: B and E;
- a row's SUM OF DIFFERENCES misprinted, the total right: Drow off AND Dcol off;
- the FOOT of the column .001 too small: Dcol AND Dfoot; the LINE below .005 too large: Dfoot AND E.

A slip that is carried on fails one check; a misprint that is not carried fails two. So L2 ("at least one division
off") can hold on a misprinted sum whose division was right; L3 ("a figure off in C, D, E") on a misprinted
quotient; and L5 counts a misprint twice and a carried slip once. Change: say on the sheet that what is counted is a
failed check; let the list say of each failed check whether the figure it tests is itself the wrong one (for B the
program already has "from my own sum": a division off from the printed sum that fits my own sum is a misprinted sum,
not a division); and fix for L2 whether such a row counts.

2 (REQUIRED). THE FOOT AND THE LINE. As programmed the column is held to the foot, the foot to the line, and E uses
the line. So the reprint's foot of table 1, which the sheet calls "one off figure of its own", will be listed twice
(Dcol and Dfoot) if its rows add to the line's 2.796. I would judge it so: the column "agrees" if it gives either
printed total; the foot against the line is one check of its own; E "agrees" if the tangents less either printed
total give the sines, saying which. Then one misprinted foot or line is one off figure.

3 (REQUIRED). STILL IN A COUNT THOUGH IT CANNOT FAIL (your rule on rows that could fail). Three kinds:

- rows with ONE difference are counted among the "rows of differences" (135 on the sheet): their sum is the
  difference itself. In my base print 3 of 56 such rows, in made0 2 of 42. Set them apart as the rows of one entry
  are;
- a row or total that holds a STARRED figure cannot fail on that figure (finding 15);
- the cells of the four tables printed without differences are judged in H's blank classes (finding 19).

4 (SUGGESTED). THE DIVISION is judged the right way: by the exact radius, "agrees" if rounded or cut. (A quotient in
thousandths is 3S/(2k-1); it can never stand at an exact half while S is whole, so "rounded" has no doubtful case.)
Two things to say before the seal. A quotient wrong by one in the last place is "a unit off" and never "off", so it
can never make L2 hold: say so in L2. And the printed radius: for ring 3 a quotient above 7.5 moves by more than 1.5
thousandths between 1666 2/3 and 1667 (ring 4 above 10.5), so a row he divided by the printed radius could come out
"off". The program shows that quotient beside; say now that such a row is counted apart.

5 (SUGGESTED). H AT ITS TWO ENDS. In my plant of two slips that cancel (835 printed 885, 355 printed 305) the small
cell was listed "off" (printed 2, exact 1.1) and the large one was only "wide" (printed 21, exact 24.7) and not
listed. With a real slide rule the list will fill with ones and twos, while a misprint of 6 in 100 at a large
difference is counted "wide" and never shown. List "wide" for differences of 10 or more, and the small "off" ones
apart.

## (b) The "supported change" test

What it did with my cases: a misprinted altitude in a cell with a large difference: supported, the right cell and
figure (935 -> 835). A misprint of the printed SUM: not supported, and told rightly by "his quotient fits the
printed sum: False, fits my sum: True". An adding slip carried on: not supported. So far as it should be.

6 (REQUIRED). ITS CHANCE RATE IS NOT ON THE SHEET, AND THE MADE-UP WORLD CANNOT SHOW IT. I laid your test on made-up
rows whose altitudes are all right, with a gap that belongs to the sum (so every "supported" is false), and gave the
slide rule more noise than madeup.py's 3 in 100:

| Slide-rule noise | Differences that "agree" | Rows in 100 with a false "supported" (gaps of 10 to 100) |
|---|---|---|
| 3 in 100 (madeup.py) | 100 in 100 | 0 |
| 8 in 100 | 92 to 94 in 100 | 4 to 21 |
| 15 in 100 | 74 to 81 in 100 | 18 to 50 |

If "supported" asked the printed altitude to be "off", and not merely not "agrees", the three rows would read 0, 0,
and 0 to 10. Change: (i) define it so on the sheet; (ii) print with every off row the same test, with the same gap,
laid on the rows of that table that DO add up, and how many of them show a "supported" change: that is the chance
rate from his own slide rule; (iii) hold plant 1's verdict in rehearse_check.py.

7 (SUGGESTED). IT MISSES THE PLAIN CASE WHEN THE GAP IS SMALL. One altitude printed g too large (made-up altitudes
doubled, to have large differences), noise 3 in 100, cells with a difference of 10 or more: the cell is named in 8
rows of 100 for g = 10, 17 for 20, 49 for 50, 89 for 100, 100 for 200 (cells with a smaller difference: 4, 11, 35,
66, 88). With noise of 8 in 100 another cell is named as well or instead in 24 to 35 rows of 100. Say on the sheet
that the test speaks only for misprints of some 50 feet or more.

8 (SUGGESTED). TWO SLIPS IN ONE ROW (col 6 +100, col 1 -30): the test says "supported: col 6: 935 -> 865". The cell
is right, the mended figure is not (835). "Supported" should be read as "this cell", never as the figure.

9 (SUGGESTED). A BLANK DIFFERENCE IS MUTE. A misprint in a cell with no printed difference (738 of 1,756 cells) can
never be supported, and its line reads exactly as an adding slip carried on does (fits the printed sum: True; my
sum: False). The blank could be made to speak: a change that would call for a difference of 1.5 or more in a blank
cell is contradicted by the blank. Print that, or say that for two fifths of the cells the test cannot tell a
misprint from a slip in the adding.

## (c) The made-up world

10 (REQUIRED). IT DOES NOT ALTER EVERY READING THE RECKONING USES. Not altered by any plant: the ring's number and
its radius; the letters A or N and O or P of the collection, which give X its signs; a starred figure; a foot that
differs from the line in the FIRST print; a blank sum; any form of a figure but ".851", "1.364" and "333 1/3". made0
has no row of one entry (that class is judged 0 times), and its slide rule is so quiet that H says "wide" or "off"
only where something is planted. What the replay did with what I planted:

- a ring given a wrong number in the table of sums only: found (two A lines and one R);
- in both tables alike: found (R twice, B off, 12 cells off in H);
- a ring's two lines both set in another table: found, but only through C and Dcol of both tables;
- the sign of a table typed wrong in the collection: found in F (two lines); X moves from 90.8 to 64.5;
- two slips that cancel in a row with no differences: not found (the sheet says so); in a row with differences:
  found only because a small difference happened to be "off" (finding 5);
- the differences of a row set one column to the right: found (H: 8 cells off, and the row's sum).

Change: plant at least a ring number, a sign, a star, a first-print foot and a figure without its point in
madeup.py, and let rehearse_check.py hold them.

11 (SUGGESTED). rehearse_check.py holds the PLACES of the list (stage, table, ring) and nothing more: not the
counts, not the "supported" verdict, not the flags on the quotient, not X0 to X3. Marks that could be added: with
nothing planted X1 within the rounding of X0 and X2 equal to X1; with the sum 10 short, X1 less X2 equal to 10 over
that radius.

12 (SUGGESTED). The saved rehearse.out of made0 and made1 are from the program one edit before the present one
(replay.py is of 07:07:51, the logs of 07:07:11; the label of the E0 line differs). The edit is a label; my rerun
with the present program gives the same figures and PASS twice. Run it once more after the last edit, as your rule
on a program mended after its rehearsal asks.

## (d) X0 to X3

13 (REQUIRED). X is reckoned as the sheet says: X1 from the printed sums over the exact radius less the printed
differences cell by cell; X2 the same from the altitudes; X3 the exact sines; each table with the sign its line of
the collection has. I found no bookkeeping of yours that would decide a line. But L6b and L6c are decided by HIS
METHOD even where there is no slip. Twelve made-up prints with nothing planted (try226b.out): X3 runs from 0.26 in
100 below X0 to 0.27 above; it is within 0.1 in 100 in 7 of 12 and the smaller in 7 of 12. The parts: the blank
cells (one way within a table, then signed by the collection: +0.006 to +0.032), the printed differences less the
exact ones (the reading of the rule and the rounding to whole thousandths: -0.158 to +0.070), the rounding of the
quotients (under 0.006). In the real prints the four tables without differences come on top. So promise NOW, as a
print, X0 less X3 in five parts, table by table and in all, each with the collection's sign: his arithmetic and
rounding (X0 less X1); rows that do not add up (X1 less X2); blank cells; the four tables printed without
differences; printed differences less exact. Without it the reading of L6, L6b, L6c and L8 will be made of
after-looks. One thing in the draft: its reason for L6c ("the blanks leave out differences that are all of one
sign") holds within a table, not across them. In a negative table a blank makes his figure the smaller, and if the
real collection has the signs madeup.py gives its own, tables 3, 4, 9 and 10, which have no differences at all, are
all negative.

14 (SUGGESTED). A ring that stands in one table only: X1 takes its sum over the radius and leaves its differences
out, X2 takes the altitudes and leaves the differences out (my plant: X1 88.784 and X2 90.932 against 90.801).
Harmless once mended; say that X is told only when no such ring is left.

## (e) The starred figures

15 (REQUIRED). THE RULE CAN HIDE WHAT THE LINES COUNT. My trial: the first print has an altitude 100 too large, the
second has it right. As typed: stage A lists the row, the change is supported, the prints differ in one figure. With
the same figure "not surely read" and set down starred as the second print has it: stage A 128 of 128 agree, nothing
listed, the prints differ in 0 figures; only count mode's list of stars shows the place. The rule is honest in being
told and listed, and the code treats both prints alike (one path; compare() strips the star on both sides). It is
not alike in its effect: each star takes the OTHER print's figure, which in the reprint may be his own mending, so a
misprint of 1778 can vanish from L1, L1b and L5; and the reprint's "20.101" under table 14 is, on its face, an off
figure of the reprint in E and F that the star removes, which bears on L5. Change: a row or total holding a starred
figure is "not judged on that figure" and counted apart in every stage; and for each star say what each reading you
thought possible would do (adds up with the one, not with the other), without choosing.

16 (REQUIRED). "A STARRED figure in an off row is said in the same breath" is kept in stage A only. I starred a sum
of sines that fails E, and a quotient that fails B: the E line says nothing; the B line shows the star only inside
the printed figure ("3.323*"). Carry the note to B, C, D, E and F.

17 (SUGGESTED). Two things I cannot see and you can. Is any place starred in BOTH prints (then "as the other print
has it" has nothing to take)? And todata.py stars any radius that is a beginning of the wanted one ("166" for 1667):
that also takes a radius the PRINT has short for one the scan has lost. Radii are outside every line, so this costs
nothing; say it in the list.

## (f) The lines

18 (REQUIRED). L5 HAS NO RULE FOR ITS COUNT. "Fewer off figures over stages A to E": failed checks or wrong figures
(finding 1)? Is the foot against the line in it (finding 2)? Are "a unit off" divisions, rows of one entry, rows
with a star, the radii (stage R, which is in the program's table and not among the sheet's stages)? With a handful
of off figures a side, each of these can turn the line. Write the count down, and that "equal" fails it.

19 (REQUIRED). L7b, L8 AND THE FOUR TABLES WITHOUT DIFFERENCES. Every cell of tables 3, 4, 9 and 10 is blank by his
design, and the program judges them with the rest. I set one table of my base print without its differences: 53
cells came out "left out". If any cell of those four tables has an exact difference of 1.5 or more, L7b holds on his
choice of method and not on a cell left out. Say whether the four tables count; I would set them apart, as E does.

20 (SUGGESTED). L1 "in part seen" is fair as worded. Add that the tally flags L1 and L1b as it does L4: the 0.85 was
priced before the two rows were known, and you now think 1778's row of table 14 the wrong one.

21 (SUGGESTED). "Its lines and chances are repeated here word for word": the chances are; the words are shortened
(L5's "Equal 0.35, more 0.20", L6c's reason, L9's '"9 to 5" stands', L4's "by the scans" are gone). Say "in sense",
or put them back.

22 (SUGGESTED). L8 leans on the blanks. The exact differences are added over every cell with an altitude, the
printed ones over the cells that have one: with nothing planted and an unbiased rule your made0 gives 2.103 printed
against 2.173 exact, and my base print 37.311 against 37.431. Print the exact sum over the cells with a printed
difference as well, so that "less" can be laid on the rule or on the blanks.

## (g) What could stop the real run or mis-read a printed form

23 (REQUIRED). TWO WAYS THE REAL RUN STOPS AT THE MOMENT OF A FINDING.

- A row whose division is not "agrees" and whose radius is typed in any form but a whole number or "n 1/3", "n 2/3":
  cell(rs['radius']) raises ValueError. I tried "2333.7", "23332/3" and "233?": the replay stopped each time. Count
  and compare never parse a radius, so the forms in the data are untried.
- An altitude of 0 in a cell with a difference of 10 or more: ZeroDivisionError at ratios.append(d / e).

Guard both.

24 (SUGGESTED). Forms that count mode has already ruled out in the data as it stands, but that a later mend could
bring in: a difference typed with a point (".021") and an altitude with a fraction as todata.py writes it
("835_1/2": it turns the space into an underscore, and cell() looks for a space): both stop read_print. Read
rightly: "851", "0.851", ".851"; a blank sum of perpendiculars (B "wanting", A off, no stop). And todata.under()
takes the FIRST number of a line under a table: "Sum of the tangents of table 2 = 21.600" gives 2, and "27.591 -
2.796 = 24.795 sum of the sines" gives 27.591. If any line of the prints has a number before its figure, your
decisions must have caught it; let under() refuse a line with two numbers.

## Under each letter, plainly

(a) five findings, one of them a rule proposed for the foot and the line; the division is judged rightly. (b) the
test does not call a misprinted sum supported and does find the plain large case; it has an unknown chance rate,
misses small gaps and names a wrong figure when two slips share a row. (c) the made-up world leaves six kinds of
reading unaltered. (d) the reckoning is as the sheet says; two lines turn on his method. (e) the rule is told
honestly and coded alike for both prints; it hides off rows. (f) two lines lack a rule for their count; the sentence
on L1 is fair. (g) two stops in the replay's own path.

## What I did not check

- The real figures, the typing, the decisions, the list of stars, the counts the sheet gives of them: by your rule
  for this read.
- gather.py and the image helpers beyond reading them; todata.py's main (it reads type/).
- The collection's real signs: I know them only as madeup.py sets its own.
- Whether Hutton's rings and radii are as the sheet says (666 2/3 feet broad; the middle radius).
- The prior search and the errata leaf.

## Commands

All from my folder, each as one process, nice -n 15, python3 -I -B: your replay.py rehearse and rehearse_check.py on
copies of made0 and made1 (SCH_DATA and SCH_OUT set to my folders); try226.py, try226b.py, try226c.py (which call
your replay.py the same way and import madeup.py, replay.py and todata.py for their functions); `sha256sum -c` on my
list of your files.

## Files

In s226: try226.py (the first batch of plants), h226.py (its helpers and base print, for the others to import),
try226b.py (the plants made again, the chance rate, the parts of X0 less X3, a table without differences, stars in
other stages), try226c.py (the power of the test; under() on lines of my own); their outputs in out/; the made-up
prints and the replay's outputs on them in work/; start226.sha; copies of the programs and outputs in rep/.

## Closing checks

- Every figure of this report looked up by program in my outputs, the replay's outputs on the made-up prints, the
  sheet and its draft (38 figures; the one not found, 1.364, is a form of figure in your made0 file).
- Of the fourteen files I fingerprinted at my start (the sheet, its draft and the draft's fingerprint, the programs,
  the typists' task, the README) thirteen are unchanged at my close. One changed during my read: src/cells.py,
  yours, the cropper of page images; it is outside the replay. src/ruler2.py and some pages under lit/ are new,
  yours; I opened none. The sheet and replay.py are as I read them, and the sheet is not yet sealed.
- No process of mine is running; no python process at all at my close. My error files are empty.
- The sweep for addresses, harness paths and identifiers over this report and rep/: 0. Lines over 118 columns: 0.
  Characters outside plain ASCII in the report and rep/: 0. The two words I avoid: 0. The names pass over rep/ and
  over this report: totals: {}.
- No real figure of the tables is in my folder or in this report; the made-up prints stay in work/.

Counts: REQUIRED 11, SUGGESTED 13. Finished 07:23 UTC, 15 December 2026.

FINISH 24
