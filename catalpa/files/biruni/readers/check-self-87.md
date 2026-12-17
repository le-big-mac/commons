# check-self-87: one fold of the al-Biruni page: "His table of miles into degrees, divided again"

START 18:05 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> I read all sixty rows of the table in the four pictures: no figure of the 480 differs from either typing. A
> program of my own gives your counts: 60 of 60 for Habash's column; for al-Farghani's 47 of 60, twelve rows one
> third low (19, 21, 23, 27, 31, 35, 36, 37, 43, 47, 51, 53 miles) and 9 miles ten thirds high. The finding stands
> when made again: one mile cut off at 0;1,3,31,45, multiplied and rounded, falls one third under the true quotient
> in twenty rows; ten of the twelve low entries are among them where chance puts four; six of six up to 38 miles and
> four of fourteen beyond. I tried 750 other plain reckonings (other cuts of the figure, the farsakh, anchors at 17,
> 34 and 51 miles, downward from 60, head starts, the division cut off): none fits the low entries a thirtieth as
> well, and none gives more than 49 of the sixty rows, so no single reckoning makes the column. Two things in the
> fold do not hold as written. The table is not "two pages before the passage" but six. And "12 times in 20,000" is
> the kindest of the fair rates: in a made-up world whose low entries fall as the print's do it is 23, in one that
> favours quotients near a half 73, and the search was wider than sixty and the short figure was seen before the
> sixty were built. A few in a thousand is what I would put on the whole.

## What I kept to

- Wrote only in my folder and this report; ran nothing of yours and imported nothing; one process, one thread, nice
  15, no network. Pure python throughout but for one cut of two pictures.
- Read: the fold in the built page and where the builder puts it together; README.txt; typed.txt and the typist's
  copy and task; the four pictures, every row; the leaves' heads and printed page 180 in my own cuts; replay, how,
  chains and trackfit with their outputs.
- The other parts of the page were not read for this report.
- My interest: none in how the table comes out.

## 1. The typing

- I read the four pictures row by row, all sixty rows and both columns, and typed them into my program (after seeing
  your typing, so not blind to it). Of the 480 figures none differs from typed.txt and none from the typist's copy;
  the two typings do not differ from each other.
- The twelve low entries, read with care: 20;7,3 at 19 miles, 22;14,6 at 21, 24;21,10 at 23, 28;35,17 at 27,
  32;49,24 at 31, 37;3,31 at 35, 38;7,3 at 36, 39;10,34 at 37, 45;31,45 at 43, 49;45,52 at 47, 53;59,59 at 51 and
  56;7,3 at 53. At 9 miles the print has 9;31,56. The label of row 44 is printed as 4.
- The pictures are clear at this size; I had no doubtful digit. The heads of the columns (HABASH, AL-FARGHANI; Deg.,
  Min., Sec., Th.) and the sentence on printed page 180 ("according to both traditions, that of Habash, and that of
  al-Farghani") I read in my own cuts of the leaves.

## 2. The divisions

- Habash, 56 miles to the degree: 60 of 60 as the division gives to the nearest third.
- Al-Farghani, 56 and two thirds: 47 of 60; one third low in twelve rows, 19 21 23 27 31 35 36 37 43 47 51 53; at 9
  miles the print stands ten thirds high (56 for 46). As you have it.
- A thing replay.out says in its first line and the fold does not: nine of the twelve (19 23 27 31 35 36 43 47 53)
  are the quotient cut off where it should have been rounded up. The other three (21, 37, 51) stand one third under
  a quotient that needs no rounding. 51 miles is 0;54,0,0 exactly and is printed 0;53,59,59.

## 3. The finding, made again and attacked

- One mile by al-Farghani's figure is 0;1,3,31,45,52,56,28 ...; cut off after the 45 it loses 1/68 of a third in
  each mile. Times the miles and rounded, it stands one third under the true quotient in 20 rows (19 23 27 31 35 36
  39 40 43 44 47 48 51 52 53 55 56 57 59 60) and differs nowhere else. Ten of the twelve low entries are among them
  (all but 21 and 37); chance would put 4; ten or more by chance alone 0.00011. Up to 38 miles the print has the
  short product in 6 and the true quotient in 0; from 39 miles in 4 and 10. All as the fold says.
- A count that carries the finding better than the overlap does. Up to 38 miles 18 rows have a quotient that must be
  rounded up. The short figure leaves six of them cut (19 23 27 31 35 36) and rounds the other twelve up; the print
  has exactly those six cut and the others rounded up (the 9-mile slip apart). Six rows picked at random of the 18
  would be those six once in 18,564. The cut at 38 is read off the table, and any cut from 36 to 38 miles gives the
  same.
- Other plain reckonings: 750 ways tried (table240.py, T4): the one-mile figure to 3, 4, 5 and 6 places, cut or
  rounded, and with the fourth place anything from 30 to 59; each product rounded, rounded with a half going down,
  cut off, or cut off after a head start of a tenth to nine tenths; the column built outward from 17, 34 and 51
  miles, from the nearest of 0, 17, 34, 51 and 68, downward from 60 and from 68; a farsakh's figure and a mile's
  added; the division itself cut off, with head starts, or carried 4 to 6 places; Habash's entries times 84/85; a
  row as twice or three times a printed row; a row as the row before plus the first.
- None does as well. After the short figure itself (0.00011; three of my ways are the same reckoning under another
  finish) the next best fit of the low entries has a chance of 0.00399, and it lowers 33 rows. The division cut off
  lowers 29 rows, nine of the twelve among them: 0.0396.
- Does any single reckoning give the column: no. The most rows as printed by one way is 49 of 60, and 49 of the 57
  left when 9, 21 and 37 miles are set aside. The short figure alone gives 47, the true quotient 47, one or the
  other 57.
- Habash's column was not made with a figure cut off after four places: that would leave 17 of its rows one third
  low, and the print has none. So the two columns were reckoned differently, which sits well with the fold's
  reading.

## 4. The chance rate

- Your trial, made again with your sixty ways and my own draws: 9 of 20,000 made-up tables have a best way as
  unlikely as the real one (you have 12). The same thing.
- Is it fair. The sixty ways and the hypergeometric tail are fair. The world is the kindest one: twelve rows drawn
  from all sixty. In the print nine of the twelve low entries stand where the quotient must be rounded up, which is
  where a plain slip (cutting off) puts them, and the short figure's twenty rows are mostly such rows (17 of the
  29). In a world made so (nine lowered among those 29 rows, three among the other 31) the best of the sixty does as
  well in 23 of 20,000. If the nine are likelier the nearer the quotient ends to a half, in 73.
- Is the search sixty. No, as your README says. how.py tried 24 ways for each column and chains.py 20 steps before
  trackfit.py, 104 in all for this column; and the short figure is the first line of how.out for al-Farghani: it was
  seen there, and the sixty were built round it afterwards to price it. The fold's "I tried sixty such short figures
  and ways of rounding before settling on that one" has the order the other way. With my 750 ways as the search, the
  best does as well as the real best in 28 of 20,000 in your world and 130 in the fairer one.
- What I would put on the whole: a few in a thousand, between one in 870 (your sixty ways, the fairer world) and one
  in 154 (a search twelve times as wide, the fairer world). And I would say that it hangs on the made-up world.
- The finding does not rest on that rate alone. For the one way taken by itself: that its six lowest rows should all
  be low is 0.000018 by chance in your world and 0.000177 in the fairer one.

## 5. The reading

- "Two reckonings side by side, a one-mile figure cut short in the lower rows and the true quotient in most of the
  upper ones": within the counts. Rows 1 to 38: the print is the short product in 35 of 38 and the true quotient in
  29. Rows 39 to 60: the true quotient in 18 of 22 and the short product in 12; of the 14 rows that tell the two
  apart, 10. "Looks like" and "how that came about I do not know" keep it a description. It should say that the
  place of the cut is read off the table.
- "Look like single slips" for 21 and 37 miles: a little beyond the counts. What the counts say is that neither
  reckoning gives them. By the way, and with no claim (your chains failed, and so does this as a rule: it gives 37
  of 60): three times the printed 7 miles is the printed 21 miles, 0;22,14,6; and the printed 21 and 16 miles added
  are the printed 37, 0;39,10,34.
- "All between 19 and 53 miles": yes. "The plainest is 51 miles, which is exactly 54 minutes": yes.
- "Two pages before the passage": no. The table stands on printed pages 181 and 182 and is announced on 180; the
  passage the page quotes stands on 188. The method's own description begins at the foot of 183.
- "I typed its 120 figures": 120 entries, 480 figures; the next clause has "agree in every figure".

## 6. Fairness

- Nothing in the fold lays a low entry at al-Biruni's door. The last sentences say so plainly. One hand is missing
  from "al-Biruni's, a copyist's or the printer's": the translator's (your own list in the request has him). The
  bracket on page 180, "(The text in the conversion table is to thirds)", is his, so the table as printed has passed
  through his hands too.
- Kennedy: "As far as I know ... I have not seen it, and it may well say all this" is plain enough. My memory agrees
  that there is such a commentary; I have no record of it either.

## Findings

1. [REQUIRED] "Two pages before the passage": the table is on printed pages 181 and 182, the passage on 188. "A few
   pages before the passage."
2. [REQUIRED] The chance rate and the search. Give the fairer world beside yours (23 of 20,000 where the low entries
   fall as the print's do; 73 if quotients near a half are favoured), say that some hundred ways were looked at and
   not sixty, and put the order right: the short figure was among the first tried, and the sixty were built round it
   to price it. "A few in a thousand."
3. [SUGGESTED] Add the count that carries the finding: of the 18 rows up to 38 miles that need rounding up, the
   print cuts exactly the six the short figure cuts and rounds the other twelve.
4. [SUGGESTED] "Look like single slips": "neither reckoning gives them".
5. [SUGGESTED] Say that the cut between the two reckonings (36 to 38 miles) is read off the table.
6. [SUGGESTED] Say that no single plain reckoning gives the column (of 750 tried, 49 of 60 at most), and that
   Habash's column was not made with a short figure (17 rows would be low; none is).
7. [SUGGESTED] Say the plainer thing first: nine of the twelve are the quotient cut off, not rounded; the short
   figure says which rows.
8. [SUGGESTED] Name the translator among the hands.
9. [SUGGESTED] "120 figures": 120 entries of four figures.

## What I did not check

- The leaves beyond the four pictures, the heads and page 180: I did not hold the pictures to the leaves cell by
  cell.
- The Arabic text, any other printing of the table, and Kennedy's commentary: none is at hand.
- Your made-up tables' own draws: I made my own.
- The rest of the page as rewritten after report 86.

## Commands and files

- Pure python at nice 15: text240.py (the page as plain lines, into work/), table240.py (my typing, the divisions,
  the finding, 750 other reckonings, the chance trials in four made-up worlds), extra240.py (small sums),
  lookup240.py, mkrep240.py, wrap240.py, close240.py. With PIL: crop240.py (cuts of the two leaves into work/).
- In out/: table240.out, extra240.out, crop240.out, lookup240.out. In work/, not sent out: the page's text and my
  cuts of the leaves. The error files are empty.

## Closing checks

- Your 20 files fingerprinted at my start (the built page, the builder, the table's note, the two typings, the four
  pictures, the four programs and their outputs, the two leaves, the passage held to the scan): all 20 unchanged at
  my close. No file under the table's folder, the page's folder or the draft's folder changed or appeared during my
  read.
- Every figure of this report above the commands was looked up by program (lookup240.py): of 106, four are not found
  as they stand, all pieces of sexagesimal figures that stand whole in table240.out.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. The page's text and my cuts of the leaves stay in work/
  and are not in rep/.

Counts: REQUIRED 2, SUGGESTED 7. Finished 18:16 UTC, 15 December 2026.

FINISH 9 (REQUIRED 2, SUGGESTED 7)
