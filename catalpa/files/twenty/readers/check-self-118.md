# check-self-118: the three drafts after the day of a morning row, and Bradley's own aberration as a witness

START 22:41 UTC, 16 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is marked: "mine" (made by a
program kept under s271), "yours made again" (your figure, reached by my own program from my own rows), or
"yours" (read in your outputs, not made again). I ran nothing of yours and edited nothing of yours.

## Verdict (to quote)

> The new witness stands; I could not break it. By a program of my own in which the morning rows have no say
> in the fit (Bradley's own formula, its greatest and its nought fitted for each star and side on afternoon and
> evening rows alone, with the printed Sun; his figure then turned round into the Sun it answers to and held
> against my own Sun), 117 of 119 morning rows that begin a date answer to the morning of the date, and 3 of 3
> that continue a night to the morning after, where a day tells by a fifth of a second or more. Of 56 such
> rows on dates with no evening row in Busch's table, where the order of entry proves nothing, 55 answer to
> the morning of the date. Made-up figures give about one false reading in 120 rows, either way round. On
> the scan the argument column of gamma Draconis (p. 303, all 48 rows read) stands a round degree behind the
> nephew's Sun on the 15 rows that cross between 5.0 and 11.5 h, and agrees with it on the 33 others (one a
> minute off). But on the one other page I read (eta Ursae Majoris, p. 335) the argument agrees with the
> nephew's Sun on all 27 rows, and the aberration is all the same that of the day before on the 12 morning
> rows that begin a date: there the figure was not taken from the printed argument, and the pages should say
> so. The chief figures of the three drafts, made again by my programs, are as printed. Two things must be
> mended: that clause, and the made-up tables of the Chandler page, which I have made again for the swing as
> it now stands (0.333): with a zero wandering by months none of 1,000 reaches it, with a drift by half-years
> sized as the leftovers allow 22 of 1,000 do (it was 6). For the k programs 20.172 is the right size, and
> its fellow with no swing is 20.058, not 20.039. The sealed sheet scored again: the same four hold and the
> same four fail, one of the four (L4) by three thousandths.

## What I kept to

- No network. Written only under ~/night/check/ (this report and s271/). One process at a time, one thread,
  nice 15, Python -I -B, a time limit on every run. Nothing of mine is left running.
- Your files were read as text only. Fingerprints of the twenty files you name were taken at my start
  (s271/start271.sha); the class file's begins 8fdac1493a6ba203, as you gave it.
- The scan: Rigaud pp. 302, 303 and 335 (the reduction), read as pictures; the cuts stay in s271/work, and
  so does my typing of the argument column (work/arg.tsv). Nothing typed from the scan is in s271/rep.
- My interest: I stood on the day from noon in reports 98 to 116 and found the holes of report 117; I would
  like the mended reading to hold. Read the report with that in mind.
- One thing I must own at once: I opened your held-to-scan table before I had read p. 303 myself. My reading
  of your 22 rows is therefore a check of yours and not a blind one. The other 26 rows of that page, and all
  27 of p. 335, I read with no reading of yours before me.

## 1. The witness

### 1.1 Your count made again another way (ab271.py, mine)

Your program fits each star's column on afternoon and evening rows with today's Sun, and asks of each
morning row which of two instants of today's reckoning it is nearer. Mine uses nothing of today's Sun in the
fit: for each star and side, his column = P cos S + Q sin S on the afternoon and evening rows, S the printed
Sun (rows more than 0.3 off set aside: one row each in beta Draconis and beta Cassiopeiae). The fits leave
0.03 to 0.07 second (root mean square), which is the rounding to a tenth and little more. Rows with his
aberration and the printed Sun: 1576, in twelve star codes; morning rows (2.5 h to noon) 503.

(a) The plain form: is his figure nearer his own formula at the printed Sun, or at one degree less?

    class               a degree tells by   rows   a degree less   the printed Sun   neither
    begins a date       0.20 or more         119       110               7              2
    continues a night   0.20 or more           3         0               3              0
    not sorted          0.20 or more          15        10               4              1
    no row of Busch     0.20 or more          21        16               5              0
    begins a date       0.10 or more         211       186              21              4
    continues a night   0.10 or more          14         2              12              0

This form leans on the nephew's Sun being that of the morning after. It mostly is (of 379 morning rows that
begin a date it is nearer my Sun of the morning after in 371 and of the civil morning in 8; of 24 that
continue a night, 24 and 0; on 1016 afternoon and evening rows the printed Sun less mine at the passage has
its middle at -0.02 degree, and less mine at noon of the date at +0.25: his Sun is for the star's passage,
the date taken as a day from noon). Where the nephew himself took the civil morning the plain form misreads.

(b) The form that does not lean on him: his figure turned round by his own formula into the Sun it answers
to, held against my Sun at the civil morning and at the morning after (a degree telling by 0.20 or more):

    begins a date       119 rows: the civil morning 117, the morning after 2
    continues a night     3 rows: the civil morning   0, the morning after 3
    not sorted           15 rows: the civil morning  15, the morning after 0
    no row of Busch      21 rows: the civil morning  21, the morning after 0

For the rows that begin a date, his Sun less mine at the civil morning has its middle at +0.01 degree, and
68 in 100 between -0.14 and +0.15; for the three night rows the middle is +1.02. The two rows against their
class are both of eta Ursae Majoris: 27 October 1727 (10.5 h, marked mane in the print; +0.56, between the
two) and 24 October 1729 (10.7 h; +1.10, the morning after). All mine. Yours: 116 of 120 and 3 of 3; 190 of
206 and 12 of 14. The counts differ by a row or two because the fits differ; the answer is the same.

(c) The rows sorted by habit. Of the 119 rows, 63 stand on dates where Busch's table has an afternoon or
evening row under the same date (62 answer to the civil morning, 1 to the morning after), and 56 on dates
where it has none (55 and 1). At 0.10 or more: 108 of 117, and 88 of 94. Mine. Yours for "morning rows
only": 48 of 49. My class is wider than yours (it holds your "another order" rows too) and is taken from
Busch's table, which leaves rows out; it says the same. This is the part of the witness that adds something:
where the order of entry proves nothing, his own figure does.

(d) Turned round, and the false-alarm rate. Made-up figures by his formula, with a leftover drawn from the
same star's afternoon and evening rows and rounded to a tenth, 300 tables. Where a degree tells by 0.20 or
more (122 rows): if every row were truly a degree less, 1.2 rows in a table read as the printed Sun (the most
in any table 5); if every row were truly of the printed Sun, 1.2 read as a degree less (the most 4). Where
it tells by 0.10 or more (225 rows): 10.4 (most 19) and 9.9 (most 19). So at 0.20 the test misreads one row
in about a hundred, either way; 117 of 119 is not the test's doing. At 0.10 rounding alone misreads one
row in 22, about 10 of your 206, where you have 16 against: most of the rows against at a tenth are the
rounding. Mine.

(e) Can the free season manufacture agreement? No. In your program and in mine the season is fitted on the
afternoon and evening rows alone, and the morning rows are only read off against it. A season wrong by a
degree would show in the afternoon rows' leftovers (0.03 to 0.07) and would move the night rows too; the
three night rows and the 12 of 14 answer to the morning after by the same fit. And my form (b) takes its
season from the printed Sun and yours from today's: two fits, one answer.

(f) The print's own marks (counts271.py, mine, from your typed column of marks and the class file). Morning
rows marked "m." or "mane": 47, of which 36 begin a date, 2 are not sorted and 9 are no rows of Busch; one
more is marked "q. m." and begins a date. Marked "n.": 6, of which 4 continue a night and 2 are no rows of
Busch. So "all 37 begin a date, and all 4 marked n. continue a night": yours made again. Only 11 of the
marked rows stand where a degree tells by 0.20; of them 10 answer to the civil morning.

### 1.2 The argument column on the scan (arg271.py, mine; my typing in work/arg.tsv)

Gamma Draconis, p. 303, the whole page, 48 rows from 7 September 1727 to 3 July 1728 (old style). The
printed Argument of Aberration is the printed Sun less 8 signs 28 degrees 6 minutes
- exactly, on 32 rows: all 25 afternoon and evening rows, and seven rows after midnight (6 and 7 April at
  4.1 h; 5, 6 and 10 May at 1.9 to 2.2 h; 4 and 5 June at 0.2 to 0.3 h); on an eighth, 7 May, it is one
  minute off;
- one degree less, to the minute, on 15 rows: 15, 27, 28 and 29 December 1727; 16, 23, 24 and 25 January;
  10 and 16 February; 7, 18, 20, 22 and 24 March 1728. These are all the rows of the page that cross
  between 5.0 and 11.5 h, and no other row.
His aberration is 19.3 times the sine of the printed argument on all 32 rows where a degree tells by 0.15.
Of the 15 rows, 14 are rows of Busch's that the class file has as beginning a date (first 7, first* 3, first+
2, mane 2); the fifteenth (23 January, marked doubtful) is not in Busch's table. Of the eight rows after
midnight, five are rows of Busch's and all five are classed night. So your (c) is right, and it
is right of more rows than you read: no row of the page speaks against the sorting.

One thing more in that column, which makes the witness stronger than "a degree is a day": the Sun moves
58 to 61 minutes a day in the nephew's own column on that page, and the argument stands back by 60 minutes
on every one of the 15 rows. It was not taken from an almanac's entry for the day before; a round degree
was taken off the nephew's figure. Whoever wrote the argument knew that the Sun beside it was a day late
for those rows and for no others.

Eta Ursae Majoris, p. 335, the whole page, 27 rows from 25 September 1727 to 18 April 1728. The printed
argument is the printed Sun less 7 signs 7 degrees 41 minutes exactly on all 27 rows. There is no degree
anywhere on the page. I read the page a second time at twice the size for this (the rows of October to
January), and read the aberration column there too: it is as you typed it. (The 7 signs 7 degrees 41 minutes
is the difference of the two columns, the same on every row; I did not look for it in print.) Yet his
aberration (the greatest 17.8, as his afternoon rows give it) answers to a degree less than the printed
argument on 12 rows: 13, 16, 17, 20 and
26 October; 13, 14, 15 and 17 November; 6, 13 and 14 December 1727, all morning rows that begin a date. It
answers to the printed argument on 9 rows (25 September; 17 February at 3.1 h; 21 March at 1.0 h; six
evening rows of April), and to neither on one (27 October). On 13 November, for one: argument 0 signs
24 degrees 59 minutes, which gives 7.52; printed 7.2; a degree less gives 7.24.

So on this page the aberration was reckoned for the day before the nephew's Sun, and the argument beside it
was written from the nephew's Sun as it stands. The degree is in Bradley's figure on both pages; it is in
the printed argument on the first page only. Your (a) and (c) are then one witness and not two (the
aberration is the sine of an argument, and on the first page that argument is printed); and "the scan shows
how it was done" is true of gamma Draconis's page and must not be read as the rule of the book.

### 1.3 Rigaud's note, and "in Bradley's own hand"

The note stands under the first table (gamma Draconis, p. 302). By it the first five columns are wholly in
Bradley's hand, the Sun's longitude is all the nephew's, and the rest is "partly by the one and partly by
the other", the larger part by Bradley. The columns in the print's order: the date; measured; reduced;
precession; aberration; corrected; nutation; mean; argument of nutation; the Moon's node; argument of
aberration; the Sun's longitude. The aberration is among the first five whether the date is counted or not.
So "in Bradley's own hand" is safe for the aberration column of that table. Two limits: the note does not
say that it speaks of all the tables, and the count on your pages runs over seven stars; and the argument of
aberration is among "the rest", so nobody can say from the note whose hand took the degree off on p. 303.
The witness does not need the hand: whoever reckoned the column took those rows on the morning of the date.

## 2. The changed sentences

I read the three src diffs whole (every added line), and in the builder diffs the fold paragraphs on the day
of a morning row (Chandler, twenty), on the size, on Busch's column and on the reckonings. The other fold
paragraphs I read only where a changed figure led me. See "Where I stopped".

Bradley page.
- "Of this star's eight crossings before noon, five belong to the morning of their date and three to nights
  that ran on." So, twice over: by my reading of the register (report 117) and by his own argument on p. 303
  (a degree back on 28 December, 24 January, 10 February, 7 and 24 March; none on 6 April, 6 May, 5 June).
- "0.13 second in the first table and 0.25 in the second": 0.126 and 0.247, yours made again (letter271.py).
  The second is 0.200 if the one morning the register does not settle (11 November 1727) is put on the
  morning after; you put it on its date, with the many.
- "as near as with the day from noon, from which the rounding does not let it be told, and nearer than with
  the ordinary day, because of the three nights": 0.126 against 0.135 from noon and 0.188 civil; 0.247
  against 0.244 and 0.293. So. "Because of the three nights" is the first table's reason; the second table
  has two such nights of its own (17 February, 21 March).
- "they fit today's curve to 0.68": 0.680, mine (yours 0.681). "39.9 and 40.4, where the ordinary day gave
  39.8 and 40.2": twice 19.923 and 20.203, mine (yours 19.927 and 20.205); the first is 39.85 and sits on
  the edge of the rounding. "0.58, give or take 0.39": mine 0.60, give or take 0.39 (0.64 and 0.54 for the
  two tables; yours 0.63 and 0.51). The differences are those of my star reckoning, as in report 96.
- "He kept neither day ... wrote the new day's date ... stayed under the evening's date": the reading with
  its two proved parts. The third part (dates with morning rows only, by habit) is not on this page, and
  need not be: all eight of this star's morning rows are settled, by the register and by p. 303.

Twenty page.
- "says the same of all but a few of the rows where it can tell": so (117 of 119 by my form, 116 of 120 by
  yours).
- "eleven of the stars": your two typed tables hold twelve star codes; the twelfth is xi Draconis, with
  dated rows of its own (1576 dated rows in all, where your studies count 1535 lines in eleven). If the
  print has twelve tables the sentence wants "twelve", or "eleven of which I have used".
- "So most of the rows observed in the morning, rather more than a quarter of the whole table, had been
  reckoned a day late": by the class file, of my 1951 rows 644 cross before noon; 482 begin a date (all of
  them from 2.5 h to noon), 39 continue a night after 2.5 h and 65 before it, 47 are not sorted after 2.5 h
  and 11 before it. Moved: 482 and 47, which is 529 of 1951 (27 in the 100), and 93 in the 100 of the rows
  from 2.5 h to noon, 82 in the 100 of all rows before noon. So. Your 484, 39 and 47 are mine with the two
  rows of the mended dates. Mine (counts271.py).
- "On more than a hundred dates ... On about as many dates again only morning rows stand": by Busch's table
  alone, 121 dates whose morning rows are followed by a row of the afternoon or evening, and 114 without one.
  Mine; the register may hold evening rows that Busch left out, so the second is an upper figure.
- "which for the two stars I could test was made for the date alone and takes no account of the hour": see
  the next entry; it is right in the sense of your fold (the table entered with the date and no more).
- The figures: section 3.

Chandler page.
- "for gamma Draconis Busch's column is then right to within an hour through most of the year". Measured
  (col271.py, mine): his column fitted as a constant, a size, and a lag for each kind of row. Afternoon and
  evening rows of gamma Draconis: the column's instant is 1.01 day before the passage (209 rows; the same
  in each quarter of the clock, 0.96 to 1.01). Mornings that continue a night: 0.99 day before (11 rows).
  Mornings that begin their date: outside December 0.05 day before the passage, give or take 0.06 (38
  rows), and 0.05 after, give or take 0.09, in the first two months of leap years (8 rows); row by row,
  where a day tells by 0.2 or more, between 0.11 before and 0.07 after (18 rows). But from the star's
  crossing at noon to the year's end the column is a whole day early for these rows too: 13 rows, dated from
  20 December to 1 January new style, every one of those days where a day tells (the 12 of 16 to
  31 December lie between 0.95 and 1.06 day before). So the sentence holds, by measure to an hour or two and
  by the table's own arithmetic to 40 minutes; "most of the year" is January to June, and the December days
  want a clause, because the first of them (15 December 1727 old style) lies in the first days of the displaced
  months. For beta Draconis the same (0.04 before, give or take 0.04; a day early in the second half of
  December; one odd row, 31 January 1729 new style, a day early). For eta Ursae Majoris it does not hold:
  its mornings that begin a date fall mostly from October to December, and the column is 0.74 day early
  there (24 rows). The page says it of gamma Draconis only, rightly.
- "A little over a quarter of the six stars' rows are morning rows of the first kind": 142 of 516. So.
  "142 ... 13 on the morning after": 13 continue a night after 2.5 h, and 23 more before 2.5 h are counted
  with the night. Mine.
- "The made-up tables say hardly" and "Those have not been made again": section 4. REQUIRED 1.
- "What the page concludes is as it was": so, as far as the figures go (0.37 on 16 February has become 0.33
  on 2 March; the rival account still ties; the 23 stars still want a common swing). The one thing that has
  moved is the margin against a slow drift (section 4).
- "the same four forecasts hold and the same four fail": I scored the sealed sheet again with my scoring
  function of report 115 on the sorted rows (score271.py, mine). G failed (7 of 13; +0.697 against +0.840).
  L1 held (+0.731, range 0.187). L2 failed (scatter 0.637 in his reckoning, 0.647 in today's). L3 held (38
  other dates, the largest +0.607). L4 held: +0.503 where +0.50 was asked (it was +0.527). L5 failed (0.361).
  L6 failed (20.172 without the jump, 20.195 with: nearer by 0.023 where 0.05 was asked). L7 held (+0.542,
  give or take 0.063). So the sentence is true, and L4 holds by three thousandths. All yours made again.
- The fold on the day of a morning row. "in 170 of 171 morning rows of nine stars his Sun is that of the
  morning after": yours, the old sealed line; over all twelve codes and with no threshold I find 479 of 503.
  "My checker read these and forty more dates": so (report 117). The sentence quoted from me is mine, word
  for word. "its column of aberration is in Bradley's own hand (the editor says which columns are whose)":
  section 1.3. "On the fifteen morning rows that begin a date ... on the four evening rows I read, and on
  three of nights that ran on": true; the whole page says the same (section 1.2). The fold's last sentence
  ("the counts from the printed reduction ... are mine alone so far") can now go.
- Does the page tell the reading with its parts, and what is proved and what is by habit (finding 4 of
  report 117)? Yes, in both folds: "Those two things the order proves ... there the order tells nothing; I
  sorted those as the habit of the others has it", and then what his own figure says of the habit rows.

## 3. The figures made again

Rows: the class file as it stands, read as data; classes beginning first or mane on the morning of the date,
classes beginning night on the morning after, the unsettled rows before 2.5 h left on the night (finding 3 of
report 117; your rule). All "yours made again" unless marked.

The six stars before 15 March 1731 (page271.py):

    reckoning                                  no level           the stretch a level
    his                                        0.384, 10 April    0.498, 30 March
    today's at the passage, his size           0.312, 7 March     0.462, 4 March
    the same, the size free                    0.152, 4 March     0.333, 2 March
                                               (20.172)           (20.240, give or take 0.067)

The stretch +0.801. A star left out in turn: 0.262 (tau Persei out) to 0.390 (35 Camelopardalis out). The
stretch's rows left out: 0.366, size 20.287. All rows before the break left out: 0.388, size 20.331, give
or take 0.078. The rival: 265.47 for one size and a common swing, 265.54 for a size to each group and no
swing (sums of squares); sizes 19.89 (Draco), 19.99 (eta), 20.81 (the three). The two sides at one size:
Draco greatest on 12 March, the three on 2 January, 68 degrees apart. Your page's "11th of April" for his
swing is my 10 April; my day comes from a plain division of the year and may be a day out.

The break and the year apart: the thirteen stars +0.731, range 0.187; 38 other dates, the largest +0.607.
January to March 1728 less 1729 +0.999; September to November +0.046; December +0.540; the six other pairs
+0.154, +0.150, -0.165, -0.121, +0.079, -0.413. With his fourteen-month term off: +0.856 and +0.282; his
model asks +1.043 and +0.664.

All 23 stars before 15 March 1731, a size for each of five places: a common swing of 0.274, give or take
0.079, greatest northward on 7 February. Yours is 0.275; the page prints 0.28, on the edge of the rounding.

The twenty years, all 1953 rows: at the passage 20.165, give or take 0.043; with the stretch a level 20.213,
the level +0.756, give or take 0.088; with Busch's own column 20.175 and 20.222. Without the four at
18 hours 20.350, give or take 0.060 (0.145 short); without the three of Cassiopeia 20.035 (0.460 short); the
fifteen at 0 to 12 hours 20.510, the eight at 12 to 24 hours 20.208. My 20.164 of report 117 had the
unsettled small-hours rows on the morning of the date; in the form I asked of you it is 20.165, as yours.

The letter tables sorted (letter271.py): K 19.923 and 20.203 (yours 19.927, 20.205); leftovers 0.680 and
0.675; his column 0.126 and 0.247; f for both tables 0.60, give or take 0.39 (yours 0.58); with a level for
the four dates of the stretch K 19.582, give or take 0.321, the level 0.89 southward, give or take 0.47
(yours 19.585, 0.90, 0.47); the level held at 0.8: 19.618 (yours 19.621). So "39.9 ... falls to 39.2" holds.

Not made again: the wave of 340 days; your own 300 made-up tables; the ranges by years and stars drawn
afresh (0.06, 0.07, 0.12); beta Cassiopeiae's quarter of a second; the nine other stars' figures.

Is 20.172 or 20.166 the size the rows give (size271.py, mine)? Both, each in its own reckoning, and I have
made both again to the last figure.

    reckoning                                               with a yearly term             without
    the nodding as Chandler had it, no constant for 1731    20.172; 0.152, 4 March         20.058
    one multiplier of the nodding free, a constant for the
      16 rows of 1731                                       20.166; 0.174, 6 March         20.039

The k programs reckon in the first way (the nodding by his factors, a constant for each star, a yearly term,
and nothing else), so their size is 20.172, and at 20.172 their swing is the free fit's own (0.152 on
4 March; at 20.166 it would be 0.149). But the fellow of 20.172 with no swing is 20.058. Your 20.039 belongs
to the second reckoning. So the k programs now hold one size of each kind, and the fold's "20.17 ... and
20.04 without" pairs them across the two. At 20.058 the swing left is 0.086 (28 February) where the k
programs print 0.075 at 20.039.

## 4. The thousand made-up tables, made again (worlds271.py, mine)

As in report 116: the six stars' real dates and stars; planted, an aberration of 20.2 and the stretch at
0.8, no yearly term; rows scattering 0.70; then the same fit as on the real rows. 1,000 tables of each kind.
The real fit on the sorted rows: swing 0.333, size 20.240, the stretch +0.801; leftovers 0.698 within a
month and 0.171 from month to month (38 months); between quarters 0.057, between half-years 0.056; one
month's mean with the next -0.04 (35 pairs).

    kind of wandering zero            its size   middle swing   largest   reach 0.333   reach 0.262
    none                                0.00        0.067        0.203         0             0
    by months, your size                0.17        0.085        0.292         0             2
    by months, twice that               0.34        0.131        0.470        11            61
    sized so that the made-up leftovers show the real month-to-month figure (0.171):
    by months, each by itself           0.20        0.096        0.277         0             5
    by months, tied to the last 0.5     0.22        0.112        0.366         4            23
    by months, tied to the last 0.8     0.24        0.118        0.385         2            24
    by quarters                         0.22        0.124        0.445         5            39
    by half-years                       0.24        0.115        0.505        22            72
    a walk by months                    0.21        0.102        0.296         0             9
    the same six at twice the size   0.39-0.48   0.15-0.22   0.57-0.98    17 to 223     92 to 378
    common to a night                   0.34        0.082        0.248         0             0
    common to a night, twice            0.67        0.113        0.405         3            27

(At twice the size, in the order above: 17, 147, 127, 204, 223, 70 reach 0.333.) The 0.262 is the least
swing with a star left out.

What it says. With the zero wandering by months, as your tables have it, none of 1,000 reaches the real
swing, and the largest (0.29) is further short than your 0.32 of 300. A slow drift does better than it did:
by half-years, 22 in 1,000 (6 when the swing stood at 0.366); by quarters 5 (3). At twice the size the
leftovers allow, a fifth of the tables reach it by quarters and by half-years (204 and 223; they were 101
and 153). And the real
leftovers still show no slow drift: between quarters 0.057 and between half-years 0.056, where made-up
tables with a drift by quarters show 0.134 and 0.112 in the middle table, by half-years 0.161 and 0.145, by
tied months 0.156 and 0.135; one month with the next -0.04, where those show +0.16 to +0.23. So "hardly"
stands for a wander by months, and for a slow drift the figure is about 2 in 100 at most at the size the
leftovers allow, with the leftovers themselves speaking against such a drift.

## Findings

1. REQUIRED. Chandler page, "Is it chance?": the sentence "at most 6 in the 1,000 reached it ... Those have
   not been made again" is now out of date and, read beside 0.33, too good. Give the new figures: by months
   none of 1,000 (the largest 0.29); by quarters 5; by half-years 22; at twice the size 17 to 223; the real
   leftovers show no slow drift (0.06 between quarters and between half-years, where such drifts would
   leave 0.11 to 0.16).
2. REQUIRED. Both folds on the day of a morning row: after "the scan shows how it was done", say that it is
   so on gamma Draconis's page; on the one other page read (eta Ursae Majoris, p. 335) the argument agrees
   with the nephew's Sun on all 27 rows and the aberration is still that of the day before on the 12 morning
   rows that begin a date. As it stands a reader who opens p. 335 finds the opposite of what he was led to
   expect. Your (a) and (c) are one witness.
3. SUGGESTED. Say of the degree on p. 303 that it is a round 60 minutes on all 15 rows, where the Sun moves
   58 to 61 a day: taken off the nephew's figure, not copied from the day before. It is the best single
   fact of the witness, and the whole page (48 rows) bears it: every row from 5.0 to 11.5 h and no other.
4. SUGGESTED. "in Bradley's own hand (the editor says which columns are whose)": add "in a note under the
   first table"; the note does not say it covers every table, and the argument column is not among the
   columns it gives to him.
5. SUGGESTED. The k programs and the fold on the size: 20.172 goes with 20.058 and 20.166 with 20.039. Either
   change the second literal to 20.058, or say "20.04 or 20.06 without" as the fold already says "20.166 or
   20.172". The page's printed 20.17, 0.15 and 4 March do not move.
6. SUGGESTED. "right to within an hour through most of the year": add the December days (from the star's
   crossing at noon, about 20 December new style, to the year's end the column is a whole day early for
   these rows too: 13 rows).
7. SUGGESTED. "eleven of the stars": the typed tables hold twelve. Check the print and say twelve, or say
   which eleven.
8. SUGGESTED. "the same four forecasts hold and the same four fail": add that L4 now holds by +0.503 against
   +0.50 (it had +0.527).
9. SUGGESTED. The 23 stars' common swing: 0.274 (mine) and 0.275 (yours) straddle the rounding; "0.27" or
   "a little over a quarter of a second" would not hang on the third figure. Likewise "39.9" (39.85).
10. SUGGESTED. Bradley page, "because of the three nights": true of the first table; the second table has
    two nights of its own. A word ("in the first table") mends it.
11. SUGGESTED. The Chandler fold's last sentence ("mine alone so far") and the page's "its own program gives
    the last of those figures as mine does" can be brought up to this report: all the figures of section 3
    are now made again, and the counts from the printed reduction by another form. The habit rows (your 48
    of 49; mine 55 of 56 by a wider class) are the new evidence that answers finding 4 of report 117.

## Where I stopped, and what I did not check

All four items were reached. Item 2 is the thinnest: of the builder diffs (700 lines) I read the fold
paragraphs named in section 2 and no others whole. Not checked: the pictures and their captions; the
quotations of Busch and of Chandler (read in earlier jobs, not again); the pages' unchanged sentences; the
launchers themselves (I held their outputs to my own figures and did not read their code beyond the notes
they print); the marks "m." and "n." on the scan, beyond pp. 303 and 335; any page of the reduction but
pp. 302, 303 and 335; the nine other stars' argument columns.

Your files during my read: sixteen of the twenty are unchanged from my start to my close. Four changed at
22:43:44, two minutes after my start: the twenty draft and the Chandler draft, and their two builders. The
six diffs I read are of 22:39:37 and did not change. I do not know what the change of 22:43 was. I looked
for sixteen of the sentences and figures judged above in the two drafts as they now stand, and all sixteen
are there, word for word.

## Commands and files

All under ~/night/check/s271/; each run as
`timeout N nice -n 15 <the venv's python> -I -B prog.py > out/prog.out`, one at a time.

- rows271.py: my rows with each morning row on its day by the class file (a module).
- ab271.py -> out/ab271.out: section 1.1.
- arg271.py -> work/arg271-rows.out (row by row; it stays in work/ with my typing, work/arg.tsv, which it
  reads); out/arg271.out holds its six summary lines only, taken from it with grep.
- counts271.py -> out/counts271.out: the counts of section 2 and the marks.
- col271.py -> out/col271.out, out/col271-os.out: the instant of Busch's column (parts of the year by the
  new style and by the old).
- score271.py -> out/score271.out: the sealed sheet scored again.
- page271.py -> out/page271.out; win271.py -> out/win271.out; lev271.py -> out/lev271.out;
  size271.py -> out/size271.out; letter271.py -> out/letter271.out: section 3.
- worlds271.py -> out/worlds271.out: section 4 (seed 1271; 34 seconds).
- diff271.py -> out/diff271.out: the class names of the file against my reading of report 117.
- lookup271.py -> out/lookup271.out: the figures of this report looked up in those outputs.
- start271.sha, end271.sha, start271.time; rep/ holds the programs, the outputs and this report.

## Closing checks

- Figures: 351 in the report; lookup271.py finds all but three as they stand in my outputs, my typing, or
  your outputs and diffs. The three are sums and quotients made by hand: 39.85 (twice 19.923), 479 (371, 24,
  27 and 57), 82 (529 of 644 in the hundred). The lookup shows that a figure exists, not that it is the
  right one in its place; the figures of sections 1, 3 and 4 I read against the outputs line by line.
- Lines at most 118 wide; plain ASCII; no address, no harness path, no identifier (the sweep gives 0).
- The two words I keep out of my files: 0 in the report, the programs and the outputs.
- The names pass on rep/ and on the whole folder: clean.
- Your twenty files: sixteen unchanged from start to close; four changed at 22:43:44 (see above).
- Nothing of mine is running.

My slips in this job, all mended before the figures above were taken:

1. I opened your held-to-scan table before reading p. 303 (told at the head).
2. The first runs of ab271.py and page271.py did not know the class names first+, mane+ and night+ that the
   mended class file now carries, and left 16 of the six stars' rows on the wrong day. They gave 20.166 and
   0.153 on 1 March, and 0.333 on 1 March at 20.233: the same 20.166 as your other reckoning, by chance.
   diff271.py found it; with the classes read rightly my rows agree with my reading of report 117 in every
   one of the six stars' morning rows.
3. page271.py first took the unsettled small-hours rows on the morning of the date in parts 2 to 4 (the
   break +0.694, the winter +0.994). In the form I asked of you in report 117 they are +0.731 and +0.999.
   win271.py shows the two forms star by star.
4. page271.py first left the two rows of the mended dates outside the stretch in the fit of all 23 stars
   (level +0.728). Both rows lie in the stretch; with them in, +0.756, as yours. lev271.py shows it, and
   shows that the level does not hang on whether the stretch is chosen by the date or by the instant.
5. col271.py first had no constant, and the elliptic part of today's aberration went into the lag (0.38 day
   for the mornings of gamma Draconis). With a constant the lags are those of section 2.
6. ab271.py first stopped at the twelfth star code, and two of its fits were spoiled by one gross figure
   each until rows more than 0.3 off were set aside.
7. The first draft of this report had 24 afternoon rows and eight exact rows after midnight on p. 303 (25
   and seven), and a finding that the twenty page did not give the habit rows' count (it does).
8. I removed my empty error files at the close without testing each for emptiness; every one had been
   seen empty after its run.

Counts: REQUIRED 2, SUGGESTED 9. Finished 23:19 UTC, 16 December 2026 (the shell's clock).

FINISH 11 (REQUIRED 2, SUGGESTED 9)
