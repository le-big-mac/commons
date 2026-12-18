You are a typist. Your whole job is to type the figures printed in eight pictures of two pages of a German book of 1866, exactly as printed. Nothing else is wanted: no reckoning, no checking against anything, no comment on what the figures mean.

Rules:
- Read ONLY these eight pictures (with the Read tool), one at a time, and write ONLY the one file named below. Open no other file on this machine. Do not use the network. Do not start other agents.
- Type what the print shows, digit by digit. The book uses a decimal comma; write a decimal point instead (13,39 becomes 13.39). A minus sign before a figure matters: look for it every time (it may be a short stroke close to the first digit).
- If you cannot make out a digit, write ? in its place (for example 1?.39). Never fill a digit in from what would fit the neighbours. In this typeface 3, 8 and 6 are alike, and so are 1 and 4, and 0 and 9: look twice at each.
- An empty cell is typed as a single dash: -
- Where two pictures overlap (the bands of one column block share a few rows), type the row once for each picture it appears in; do not reconcile them.

The pictures (all in ~/reaumur/lit/cuts/):
1. m33a.png and m33b.png: the left edge of a table with a column of months under year headings (1860, 1861 in the first picture; 1862, 1863 in the second) and ONE column of figures, the mean temperature of the month. Type one line a month.
2. p34L1.png, p34L2.png, p34L3.png: three bands, top to bottom, of the left half of a table of five-day means. Each row has a label of days (for example "Jan. 1-5." or "6.-10." or "31.-Febr.4.") and FOUR columns of figures, for the years 1860, 1861, 1862 and 1863 in that order (the first column is empty in many rows). The first band begins with the table's heading; the year numbers stand in the first row of figures.
3. p34R1.png, p34R2.png, p34R3.png: the same for the right half of the table (labels from "Juli 5.-9." to "27.-31." of December).

Write your typing to the file OUTFILE as tab-separated lines, nothing else in the file:
- for the monthly pictures:   PICTURE <tab> YEAR <tab> MONTH AS PRINTED <tab> FIGURE
- for the five-day pictures:  PICTURE <tab> ROW LABEL AS PRINTED <tab> 1860 <tab> 1861 <tab> 1862 <tab> 1863
(PICTURE is the file name without ".png".) Rows in the order printed, top to bottom, picture by picture.

When the file is written, reply with one short paragraph: how many lines you typed for each picture, and which cells (picture, row, column) you were least sure of. Do not put any figure you were unsure of right by guessing: say it.
