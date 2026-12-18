# check-self-119: a correction to report 118; the code X is one page typed twice

START 00:33 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is mine, made by programs kept
under s272, unless marked yours. I ran nothing of yours and edited nothing of yours. Report 118 is left as it
was finished; this report corrects it.

## Verdict (to quote)

> You are right, and the fault was mine. The code X is PDF page 445, the first page of alpha Cassiopeiae
> (printed p. 315, read on the scan), typed a second time: its 36 rows equal the 36 rows of AC with that page
> in every figure. My program of report 118 stopped at the unknown code and I gave it a star by guess, xi
> Draconis, without reading the file's head, the page number or the print. So alpha Cassiopeiae's figures
> were reckoned with another star's place, the hour of the passage wrong by 17.3 hours on every row. All 36
> rows fell outside the classes the register sorts: 18 into the afternoon and evening rows and 18 before
> noon into the class "no row of Busch". With X left out, no count of the sorted classes moves by a row: 117
> of 119, 3 of 3, 15 of 15, 62 of 63 and 55 of 56, the false-alarm figures and the marks are as report 118
> has them. What changes: 1540 dated rows in eleven stars, not 1576 in twelve; 487 morning rows, not 503;
> "no row of Busch" 12 of 12, not 21 of 21; the nephew's Sun 474 of 487, not 479 of 503. The verdict of
> report 118 stands word for word. Its finding 7 ("twelve") is withdrawn: the print has eleven stars.

## What I kept to

- No network. Written only under ~/night/check/ (this report and s272/). One process at a time, one thread,
  nice 15, Python -I -B, a time limit on every run. Nothing of mine is left running.
- Your files read as text only; the seven you name fingerprinted at my start (s272/start272.sha).
- The scan: PDF page 445 (printed p. 315), its head only, and one small picture of PDF page 469 to see where
  the reduction ends. That page is the first after the reduction and so one page outside the leave you gave
  me; I looked at its heading and nothing else. Both pictures stay in s272/work.
- My interest: the error is mine and I would like it to be small. I have therefore made report 118's own
  run again first (below), so that what is compared is that run and not my memory of it.

## 1. Which of the two it was

The second: alpha Cassiopeiae's figures reckoned with another star's place and hours (x272.py).

- ab271.py and counts271.py of report 118 both hold the line that gives X the catalogue star HR 6688 (xi
  Draconis, right ascension 17.9 h) and the key of xi Draconis in Busch's table. I put it there when the
  first run stopped at the code. The head of your file names G and B only; I did not read it for X.
- The page is alpha Cassiopeiae's (HR 168, right ascension 0.7 h). On the scan, p. 315 is headed with that
  star's name and has its constants above the table: 16.55 for the greatest aberration and 11 signs 20
  degrees 2 minutes for the Sun's place where the aberration is nought. My own fit of the X rows in report
  118 had given 16.58 and 170.09 degrees (which is that place less six signs), beside 16.56 and 170.22 for
  AC on one side of its mark (169.98 on the other): the same star twice, in my own output, unseen.
- Cell by cell: 36 rows under X, 36 under AC with page 445, 20 cells in each row. Of the 19 cells after the
  code, 648 are the same in both and 36 differ, all in one column: the side of the mark, empty under X and
  -1 under AC. The date and the eleven figures, taken as numbers: 396 cells, 396 equal. Yours made again.
- What my program made of the 36 rows. As xi Draconis: 18 in the afternoon and evening (they went into a
  fit of their own, which touched no other star), 16 from 2.5 h to noon, 2 before 2.5 h; all 18 before noon
  in the class "no row of Busch", because xi Draconis has no row of Busch on those dates. As the page is:
  23 in the afternoon and evening, 6 from 2.5 h to noon, 7 before 2.5 h; of the 13 before noon, 5 begin a
  date, 5 continue a night, 2 are not sorted and 1 is no row of Busch. Those 36 rows were counted rightly
  once, under AC, in report 118 too. The hour was wrong by 17.3 to 17.4 hours on every row.
- Eleven stars: your two files have typed rows on every PDF page from 432 to 468 (printed 302 to 338), with
  no page between left out, in eleven codes beside X; and PDF page 469 begins another part of the book. I
  did not read the heads of the 37 pages one by one.

## 2. The counts without X

ab272.py and counts272.py are ab271.py and counts271.py with one change each: rows of the code X are left
out. With the argument "withX" they are the old programs; so run, each gives report 118's output again byte
for byte (cmp). Then without X. Lines that changed are marked; every other line of the two outputs is the
same as in report 118.

Rows with his aberration and the printed Sun: 1540 in eleven stars (it was 1576 in twelve codes). Morning
rows, 2.5 h to noon: 487 (it was 503). Your abcol2 has 487.

Form (a): his figure nearer his own formula at one degree less, at the printed Sun, or neither.

    class               a degree tells by   rows   a degree less   the printed Sun   neither
    begins a date       0.20 or more         119       110               7              2
    continues a night   0.20 or more           3         0               3              0
    not sorted          0.20 or more          15        10               4              1
    no row of Busch     0.20 or more          12        12               0              0    CHANGED (21: 16, 5, 0)
    begins a date       0.10 or more         211       186              21              4
    continues a night   0.10 or more          14         2              12              0
    not sorted          0.10 or more          19        12               5              2
    no row of Busch     0.10 or more          29        22               7              0    CHANGED (41: 27, 14, 0)

Form (b): the Sun his figure answers to, against my Sun, a degree telling by 0.20 or more.

    begins a date       119 rows: the civil morning 117, the morning after 2
    continues a night     3 rows: the civil morning   0, the morning after 3
    not sorted           15 rows: the civil morning  15, the morning after 0
    no row of Busch      12 rows: the civil morning  12, the morning after 0             CHANGED (21: 21, 0)

His Sun less mine at the civil morning, rows that begin a date: middle +0.01 degree, 68 in 100 between -0.14
and +0.15. Rows that continue a night: middle +1.02, between +0.85 and +1.07. Unchanged. For "no row of
Busch" the middle is now -0.11 (it was +0.10), between -0.23 and +0.12. The two rows against their class
are the same two (eta Ursae Majoris, 27 October 1727 and 24 October 1729).

(c) Rows that begin a date, by whether Busch's table has an evening row under the date. At 0.20 or more: 62
of 63 with one, 55 of 56 without. At 0.10 or more: 108 of 117 and 88 of 94. Unchanged.

(d) The false-alarm figures. Rows where a degree tells: 122 at 0.20 and 225 at 0.10 (these are the rows that
begin a date or continue a night: 119 and 3, 211 and 14; X was never among them). At 0.20: 1.2 rows in a
table misread (the most 5) one way, 1.2 (the most 4) the other. At 0.10: 10.4 (most 19) and 9.9 (most 19).
Unchanged, figure for figure: the same draws.

The nephew's Sun on morning rows, nearer my Sun of the morning after or of the civil morning:

    begins a date       379 rows: the morning after 371, the civil morning  8
    continues a night    24 rows: the morning after  24, the civil morning  0
    not sorted           32 rows: the morning after  27, the civil morning  5
    no row of Busch      52 rows: the morning after  52, the civil morning  0            CHANGED (68: 57, 11)
    all                 487 rows: the morning after 474, the civil morning 13            CHANGED (503: 479, 24)

The eleven rows of "no row of Busch" that report 118 had nearer the civil morning were all X rows: an
agreement made by the wrong hours and by nothing else. Afternoon and evening rows: 998 (it was 1016); the
printed Sun less mine at the passage, middle -0.02 degree (unchanged); less mine at noon of the date +0.24
(it was +0.25).

The marks (counts272.py). Morning rows marked "m." or "mane": 47, of which 36 begin a date, 2 are not sorted
and 9 are no rows of Busch. Marked "n.": 6, of which 4 continue a night and 2 are no rows of Busch.
Unchanged. Three counts of marks that report 118 did not quote do change (rows with no mark, or with one or
two colons, in "no row of Busch": 11, 12 and 23 for 26, 13 and 25).

## 3. What else in report 118 used X, and whether the verdict stands

Nothing else used it. arg271.py reads the rows of G and HU only. All other programs of report 118 (the
figures of the six stars and the 23, the break, the level, the sizes, Busch's column, the sealed sheet, the
made-up tables, the counts of Busch's morning rows) read Busch's rows and the class file; letter271.py reads
the letter's tables. I looked for the two typed reductions in every program of s271: they are opened in
ab271.py, in arg271.py and in the last part of counts271.py, and nowhere else.

In report 118, strike or change these, and nothing else:

- section 1.1, its head: "1576, in twelve star codes; morning rows (2.5 h to noon) 503" is 1540, eleven,
  487;
- section 1.1 (a) and (b): the two rows "no row of Busch" (12 of 12 in each form, for 16 of 21 and 21 of 21);
- section 1.1 (a), the sentence on the nephew's Sun: "1016 afternoon and evening rows ... +0.25" is 998 and
  +0.24;
- section 2, the twenty page: the entry on "eleven of the stars" is wrong and is withdrawn whole;
- section 2, the Chandler fold: "479 of 503" is 474 of 487;
- finding 7 is withdrawn; report 118 then has REQUIRED 2, SUGGESTED 8;
- the closing checks: "479 (371, 24, 27 and 57)" is 474 (371, 24, 27 and 52); and slip 6 there should have
  said what I did after the program stopped.

The verdict of report 118 gives none of the changed figures and stands word for word. So does its section
1.1 (c), the part I called new evidence, and its two REQUIRED findings.

## Findings

1. REQUIRED. Wherever report 118 is cited, use the figures of section 2 above for the five places listed in
   section 3, and drop its finding 7. You have put "eleven" back; that is right, and I have now read the
   head of p. 315 myself.
2. SUGGESTED. Name the code X in the head of your first typed table (it names G and B only), or take the
   36 rows out of it: the next reader of that file will meet the same unnamed code. A program that reads
   both files and does not skip X counts alpha Cassiopeiae's first page twice.

## My slips

1. I gave an unknown code a star by guess. The program had stopped, which was the warning; I read neither
   the file's head, nor the page number beside the rows (which the other file has under AC), nor the print.
2. I then wrote "the twelfth is xi Draconis" in report 118 as a fact and made a finding of it. You took it
   over; the hour it cost is mine.
3. My own output showed the same greatest aberration and the same nought for X and for AC, and I did not
   read it.
4. In this job I rendered one page beyond the reduction to see where it ends (told above).
5. In this job the lookup program, copied from report 118's, first wrote its output into that report's
   folder (s271/out). I removed that one stray file; s271/out holds its fourteen files as at the close of
   report 118, and s271/rep was not touched.

## What I did not check

The heads of the other ten stars' tables on the scan; your abcol2 and marks outputs beyond the totals you
give in your message; whether any of your pages quotes "no row of Busch" from my report (the diffs I read
for report 118 do not).

## Commands and files

All under ~/night/check/s272/; each run as
`timeout N nice -n 15 <the venv's python> -I -B prog.py [withX] > out/prog.out`, one at a time.

- x272.py -> out/x272.out: section 1.
- ab272.py -> out/ab272-withX.out (the same bytes as report 118's ab271.out), out/ab272.out.
- counts272.py -> out/counts272-withX.out (the same bytes as report 118's counts271.out), out/counts272.out.
- lookup272.py -> out/lookup272.out: the figures of this report looked up in those outputs.
- start272.sha, end272.sha, start272.time; rep/ holds the programs, the outputs and this report.

## Closing checks

- The old run made again: ab272.py and counts272.py with "withX" give report 118's two outputs byte for byte.
- Figures: 138 in the report; lookup272.py finds all but four as they stand in my outputs of this job and of
  report 118. The four are read on the scan or are page numbers: 16.55, 315 (twice), 469.
- Lines at most 118 wide; plain ASCII; no address, no harness path, no identifier (the sweep gives 0).
- The two words I keep out of my files: 0 in the report, the programs and the outputs.
- The names pass on rep/ and on the whole folder: clean.
- Your seven files: unchanged from my start to my close.
- Nothing of mine is running.

Counts: REQUIRED 1, SUGGESTED 1. Finished 00:38 UTC, 17 December 2026 (the shell's clock).

FINISH 2 (REQUIRED 1, SUGGESTED 1)
