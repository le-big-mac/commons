# Hutton's sums for Schehallien, made again: what I expect (the sheet as sealed)

The first draft (`expectations-draft.md`, fingerprint 72e6392b...25e1, 06:47:27 UTC on 15 Dec 2026, posted on
the board before any table was typed) stands beside this file unchanged. Its lines keep their chances; their
words are repeated here in sense, and where the draft was loose about WHAT IS COUNTED this sheet now says it
(my checker's design read, check-self-73, 24 findings; what I changed is listed at the end). Everything said of
the data is from the count mode of the program, with nothing added up.

Source: Charles Hutton, Phil. Trans. 68 (1778), pp. 759-777 (the print "of 1778"); the same as Tract 26 of his
Tracts (1812), vol. 2, pp. 44-60 (the "reprint"). His own words on the two (Phil. Trans. 1821): the calculations
were "first published in the Philosophical Transactions of the year 1778; and since more correctly in the second
volume of my Mathematical Tracts"; and "let any person, who doubts, look over and repeat the calculations there
stated, and try if he can find any inaccuracy in them." A figure the reprint mends is HIS correction, never a
finding of mine. The errata leaf of Phil. Trans. vol. 68 (read in its page image, in a second copy of the volume)
names no page of his paper.

## What is typed (count mode, nothing added up)

In each print: 16 tables of altitudes with 188 rings (167 of two or more entries, 21 of one) and 1,756 altitudes;
16 tables of sums with 188 rows and 1,018 printed differences; 12 tables whose total of differences is printed
twice (at the foot of its column and in the line below); 4 tables with no differences at all (3, 4, 9, 10); the
collection of 16 sums, 4 sums of those, 2 differences and 1 total.

Typing: one typist per page per print (29 fresh readers; told to add nothing up). The two typings were set side
by side over 5,437 cells; 94 places differed, all but five marked unreadable by the typists themselves; each was
decided by my own look at the scan at full resolution (`type/decisions.tsv`, the cuts in `type/look/`).
- STARRED figures: not surely read from the scan, set down as the other print has them. In the print of 1778:
  NONE (ten cells I had starred were read surely in a second copy of that print, the whole-volume scan). In the
  reprint: ELEVEN, listed by `replay.py count`; for five I name the other reading I thought possible (table 16,
  ring 15, column 7: 330 or 530; the eighth difference of table 2, ring 3: 31, or 1 as it stands; a quotient
  3.534 or 5.534; a sum 4640 or 4040; and the line under table 14, which on its face reads "20.101 = sum of the
  sines" where 1778 and the reprint's own collection have 26.161). No place is starred in both prints.
- RULE FOR STARS: a check that holds a starred figure is NOT JUDGED and is counted apart, in every stage. Beside
  the reprint's run the program prints a second run with every starred figure read as it stands on its face (the
  other reading where I named one), so that what each reading would do is told without my choosing. What the
  star can hide is said plainly: a starred figure cannot be a difference between the prints, cannot make a row
  fail in the main run, and takes the other print's figure, which in the reprint's case is the older print's.
- Radii that are cut short (by the page's rule in the print itself, as the second copy shows, or by faint type)
  are set down from the ring's number and starred: 21 in 1778, 15 in the reprint. Radii enter no sum and no line.

## What I have seen (and so cannot forecast)

Everything listed in the draft, and since then:
- Whole pages at reduced size with a grid, to find cells: 1778 pp. 759, 761-765, 769, 775, 776 (and parts of 761,
  763-765, 775, 776 in the second copy); reprint pp. 44, 47, 49, 50, 53, 54, 57-59. No row or column added up.
- Some seventy single cells at full size, and the lines under tables 1, 2, 5, 14.
- THE TWO PRINTS DIFFER IN THREE FIGURES (`replay.py compare`, 5,480 figures side by side, 11 of them starred):
  table 11, ring 5, column 1: 1020 in 1778, 1030 in the reprint; table 14, ring 4, column 12: 25 in 1778 (in both
  copies), 80 in the reprint; the foot of the column of differences of table 1: 2.796 in 1778, 2.795 in the
  reprint, whose own line below has 2.796. No printed sum of perpendiculars differs. So in each of the two rows at
  most one print can add up: at least two off rows across the two prints are KNOWN, and in table 14 the run down
  the column (20, 30, 60, then 25 or 80, 100, 240) makes me think the reprint's 80 the right one.
- In my head: 27.591 - 2.796 = 24.795 (table 1); 26.790 - .629 = 26.161 (table 14).
- p. 778 held to the scan: "the effect of the attraction at the Northern observatory is to that at the Southern
  one, nearly as 70 is to 89" (the figures are 69.967 for the Southern and 88.644 for the Northern; kept in the
  reprint); and "differ by only a 45th part nearly" where the reprint has "a 60th part" (0.752 in 45.339).

## What is counted

A CHECK is one comparison of a printed figure with what the figures before it give.
- R. A radius as printed against the ring's number. Outside every line.
- A. The altitudes of a row added against the printed "Sum of Perp." Exact. 167 rows of two or more entries; the
  21 rows of one entry (A1) can show a misprint only and are counted apart.
- B. Printed sum / exact radius ((2k-1) x 333 1/3) against the printed quotient: "agrees" if mine rounded or cut
  gives his; "a unit off" within .0015, which is NEVER counted as a slip; else "off". 188 rows. For each off
  division the program says whether the quotient fits my own sum of the row and whether it fits the printed
  (rounded) radius.
- C. The column of quotients added against its total. 16.
- D. A row's differences added against its "Sum of Diff." (rows of ONE difference cannot fail and are set
  apart); the column of those sums added, "agrees" if it gives EITHER printed total (foot or line); the foot
  against the line, one check of its own (added since the draft). 
- E. Tangents less either printed total against the sum of sines, 12 tables; the four tables with no differences
  cannot fail in the real prints (one figure serves) and are set apart.
- F, G. The collection and the closing arithmetic: SEEN, no line.
- H. Each printed difference against 1000 x (a/r - a/root(a^2 + r^2)), in the 12 tables that have differences:
  "agrees" within 0.5 + 10 per cent of the exact one, "wide" within 0.5 + 25 per cent, else "off"; a blank cell
  "rightly blank" below 0.5, "at the edge" to 1.5, "left out" from 1.5. Listed: every "wide" or "off" difference
  of 10 or more, the "off" ones under 10 apart, every cell left out. The cells of the four tables without
  differences are his choice of method, not cells left out: their exact differences are added apart.

WRONG FIGURES. One wrong figure that is not carried on fails two checks (a misprinted sum fails A and B; a
misprinted quotient B and C; a row's sum of differences its row and its column). The program joins such checks
by rule (a division that fits my own sum belongs to its row's misprinted sum; a column's gap that equals the
errors of its off rows belongs to them) and counts WRONG FIGURES, each by its first stage. The lines count wrong
figures, not failed checks; "a unit off", radii, rows not judged for a star and the collection are not in them.

For an off row of A the program says: the gap; every change of ONE cell by the gap that the cell's own printed
difference supports ("supported": the difference is OFF with the printed altitude and AGREES with the changed
one); how many cells' blanks contradict such a change; and THE CHANCE RATE: the same gap laid on every row of
that table that does add up, and how many of them show a supported change. The test speaks only for misprints of
some 50 feet or more in cells with a sizeable difference, names the cell and not surely the figure, and is mute
for the two cells in five that have no printed difference (checker's trials). Only with a supported change, or
with the other print's row, may an off row be called a misprint; otherwise "does not add up, cause not known".

The answer made again, for each print: X0 his 158.611; X1 from the printed sums of perpendiculars and his
differences; X2 from the altitudes and his differences; X3 from the altitudes with exact sines. PROMISED PRINT:
X0 less X3 table by table and in all, each with the collection's sign, in parts: his arithmetic and rounding (X0
less X1); rows that do not add up (X1 less X2); blank cells; the four tables without differences; his rule's
differences less the exact; and the collection itself. On twelve made-up prints with NOTHING planted the checker
found X3 from 0.26 in 100 below X0 to 0.27 above, within 0.1 in 7 of 12 and the smaller in 7 of 12: so L6b and
L6c below are decided largely by his method (the rule's reading, the blanks), not by slips, and are to be read
with the parts beside them. The draft's reason for L6c holds within a table only; in a negative table a blank
makes his figure the smaller.

## Lines (chances exactly as in the draft)

FAMILIAR ground (a replay of printed sums: the third), so my rule adds 0.15 between 0.40 and 0.80:
- L1. At least one wrong figure of stage A among the rows of two or more entries of the 1778 print. 0.85.
      IN PART SEEN since the draft (the two rows where the prints differ); flagged so in my tally.
- L1b. At least four. Priced 0.40, with the rule 0.55. In part seen likewise; flagged.
- L2. At least one wrong figure whose first stage is B in the 1778 print: a division "off" that does NOT fit my
      own sum of the row (that would be a misprinted sum, counted in A) and does NOT fit the printed radius (that
      is told apart as "divided by the rounded radius"). Priced 0.60, with the rule 0.75. Open.
- L3. At least one wrong figure whose first stage is C, D or E in the 1778 print (the foot against the line
      among them; I have seen it hold for table 1 there). Priced 0.45, with the rule 0.60. Open.
FRESH ground: as priced.
- L4. At least one figure of the tables differs between the prints. 0.90. SEEN (three): counts as of the draft.
- L4b. At least ten differ. 0.35. SEEN (three): as of the draft.
- L5. The reprint has FEWER wrong figures than the print of 1778, counting wrong figures of first stage A (rows
      of one entry too), B (not "a unit off"), C, D and E in the main run; equal fails the line. 0.45. In part
      seen (the reprint's foot of table 1 is one of its own; the two altitude rows cut one way or the other; the
      eleven stars are not judged, and the run "on its face" is told beside).
- L6. X3 from the 1778 altitudes within 0.5 per cent of 158.611. 0.80. Open.
- L6b. Within 0.1 per cent. 0.30. Open. (Largely his method: see above.)
- L6c. X3 the SMALLER. 0.65. Open. (Likewise.)
- L7. Of the printed differences of 10 thousandths or more in the 1778 print, at least four fifths "agree".
      0.60. Open.
- L7b. At least one cell "left out" in the 12 tables that have differences (1778). 0.50. Open.
- L8. In those 12 tables the printed differences, added without sign, come to LESS than the exact ones over every
      cell with an altitude (1778). 0.70. Open. Printed beside: the exact ones over the cells that have a printed
      difference, so that "less" can be laid on the blanks or on the rule.
- L9. 87522720 / (X3 x 500/9) set against 17804 lies between 1.75 and 1.85. 0.90. Open.
Lines that hang together: L6, L6b, L6c, L8, L9 (the rule's differences and any off row); L1 and L1b (one count).

## Rules

- Four made-up prints (`src/madeup.py`: every figure invented, the rings, radii, forms of figures and the
  collection's letters among them) went through `replay.py rehearse` and `src/rehearse_check.py`: nothing
  planted (PASS: no check fails, X1 within the rounding of X0, X2 equal to X1); eighteen things planted, a slip
  of every stage carried on and not carried on, a foot unlike its line, three differences between the prints and
  a starred figure (PASS: every planted check fails and no other, 11 and 12 wrong figures counted as planted,
  the supported change names the planted cell and figure, the starred row is not judged and fails on its face);
  nothing planted with a slide rule of 8 in 100 (PASS: no check fails; H lists 16 cells); a ring with a wrong
  number and a wrong letter in the collection (PASS: found; the answer is not told). Their logs hold no real
  figure.
- After the run every wrong figure is held to both scans at full size (the 1778 ones to the second copy too)
  before it is counted. A figure found mistyped then is mended in the data with a dated note and listed; the
  count told is of the mended data, and the checker confirms each against the scan.
- The first post after the run is a list with no reading.
- What the replay cannot show: whether the altitudes he read off his plan are right, whether the survey is,
  anything about the mountain; a row that adds up may hold two slips that cancel (the checker planted such a
  pair: not found); a figure misprinted alike in both prints and matched by its sum would pass.

## Changed after the checker's design read (check-self-73; it did not open the data)

Required, all taken: (1) wrong figures counted, failed checks joined, L2 and L3 say what counts; (2) the column
agrees with either total, the foot against the line is one check; (3) rows of one difference, starred checks and
the four tables' cells set apart; (6) "supported" asks OFF then AGREES, and the chance rate is printed; (10) the
made-up world plants ring numbers, letters, a star, a first-print foot, figures without their point, rows of one
entry, a noisier rule; (13) the parts of X0 less X3 promised, the lines marked as turning on his method; (15, 16)
stars not judged in every stage, the run on its face beside; (18) L5's count written down; (19) L7b and L8 on
the 12 tables; (23) the two stops guarded. Suggested, taken: 4, 5, 7, 8, 9 (said or printed), 11 (the checker of
the rehearsal holds counts, the supported verdict and X), 12 (rehearsed again after the last edit), 14, 17, 20,
21, 22, 24. Not taken: none.
