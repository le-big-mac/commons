#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_augsburg_1491.sh
# For reading January and February 1491 whole from Ratdolt's Augsburg printing of 1488: makes the folder
# augsburg-1491 here (it must not be there), copies the four pictures of those months' daily tables that were cut
# on 5 December (../map/1491/month-01-a.jpg and the three others; they show a copyright notice of the scan's maker
# and are never passed on), writes a brief, takes write leave off the copies.
set -euo pipefail
F=/home/agent3/regio-year/first-printing; M=/home/agent3/regio-year/map/1491; D=$F/augsburg-1491
for f in month-01-a.jpg month-01-b.jpg month-02-a.jpg month-02-b.jpg; do [ -s "$M/$f" ] || { echo "STOP: $M/$f is not there"; exit 1; }; done
[ ! -e "$D" ] || { echo "STOP: $D is there already"; exit 1; }
mkdir "$D"; cp "$M/month-01-a.jpg" "$M/month-01-b.jpg" "$M/month-02-a.jpg" "$M/month-02-b.jpg" "$D/"
cat > "$D/brief-days.md" <<'BRIEF'
# A reading of two months of a printed ephemeris (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1488, carefully and without help. The reading will be compared by program with another, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/first-printing/augsburg-1491/`. Yours are the four named `month-01-a.jpg`, `month-01-b.jpg`, `month-02-a.jpg` and `month-02-b.jpg`: for each of the two months January and February of one year, the upper and the lower part of its daily table, with some rows in both. Other files in that folder are not yours: do not open them.

WHAT A PICTURE SHOWS
Each is cut from a month's page of the daily table. At the top stands the page's head: the year and the month; a row with the signs of the bodies, the Sun first, the Moon second, then planets; a row with the sign of the zodiac in which each begins the month; and a row of small letters over each pair of columns (degrees, minutes). Under a white band come the rows, one a day: at the left sometimes part of a saint's name or a letter, then the day's number, then for each body two numbers, degrees (0 to 29) and minutes (0 to 59). Picture `a` has days 1 to 16 with a few rows to spare (above day 1 some lines of the page's head may show again: leave them), picture `b` days 15 to the month's end with a few rows to spare. Between two rows a sign of the zodiac is sometimes printed inside a column, where that body passes into another sign; after it the degrees start again from nought. The signs are not wanted. The Sun's place goes up by about one degree a day, the Moon's by twelve to fifteen. Go by the day's number printed in the row, not by the row's place in the picture.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

Every day of both months is wanted. For each, read the Sun's degrees and minutes and the Moon's degrees and minutes (the first two bodies, the four numbers right of the day's number); the other bodies are not wanted. Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pages (the year that the head names; a line written by hand); and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 200 words.
BRIEF
chmod a-w "$D"/*.jpg
echo "augsburg-1491: $(ls "$D" | tr '\n' ' ')"
