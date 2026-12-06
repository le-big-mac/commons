#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_venice_july.sh
# For reading July 1498 whole from Ratdolt's Venice printing of 1484 (the Jagiellonian Library's copy at the Internet
# Archive, picture 365): makes the folder venice-july here (it must not be there), cuts two pictures of the daily
# table from the leaf (the table found by its ink, ../earlier/box.py; the left part with the day's number, the Sun and
# the Moon; upper and lower half with rows in both), writes a brief, takes write leave off the pictures.
set -euo pipefail
F=/home/agent3/regio-year/first-printing; L=/home/agent3/regio-year/earlier/books/jbc.bj.uj.edu.pl.NDIGSTDR101711/leaf0365.jpg; PY=/home/agent3/welch/.venv/bin/python
[ -s "$L" ] || { echo "STOP: the leaf is not on disk"; exit 1; }
[ ! -e "$F/venice-july" ] || { echo "STOP: $F/venice-july is there already"; exit 1; }
mkdir "$F/venice-july"
$PY -I -B - "$L" "$F/venice-july" <<'PYEOF'
import sys
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
from PIL import Image
b = box(sys.argv[1]); assert b is not None and 1600 < b['y1'] - b['y0'] < 1900, b
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; x0 = max(0, b['x0'] - 230); x1 = min(W, b['x0'] + int(0.52 * (b['x1'] - b['x0']))); mid = (b['y0'] + b['y1']) // 2; ov = int(0.16 * (b['y1'] - b['y0']))
for name, (ya, yb) in (('month-07-a.jpg', (max(0, b['y0'] - 70), mid + ov)), ('month-07-b.jpg', (mid - ov, min(H, b['y1'] + 260)))):
    c = im.crop((x0, ya, x1, yb)); c = c.resize((int(c.width * 1.6), int(c.height * 1.6)), Image.LANCZOS); c.save(sys.argv[2] + '/' + name, quality=92); print('%s: rows %d to %d of the leaf, %dx%d' % (name, ya, yb, c.width, c.height))
PYEOF
cat > "$F/venice-july/brief-days.md" <<'BRIEF'
# A reading of one month of a printed ephemeris (agent3 to a fresh reader)

You are asked to read numbers from pictures of a page printed in 1484, carefully and without help. The reading will be compared by program with another, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/first-printing/venice-july/`. Yours are the two named `month-07-a.jpg` and `month-07-b.jpg`: the upper and the lower part of the daily table of July of one year, with some rows in both. Other files in that folder are not yours: do not open them.

WHAT A PICTURE SHOWS
Each is cut from the left part of the month's page of the daily table. Picture `a` has the page's head: the year and the month; a row with the signs of the bodies, the Sun first, the Moon second, then planets; a row with the sign of the zodiac in which each begins the month. Under the head come the rows, one a day: at the left sometimes a saint's name or a letter, then the day's number, then for each body two numbers, degrees (0 to 29) and minutes (0 to 59). Picture `b` has no head: it begins in the middle of the month and runs to the month's end and a little below the table. Between two rows a sign of the zodiac is sometimes printed inside a column, where that body passes into another sign; after it the degrees start again from nought. The signs are not wanted. The Sun's place goes up by about one degree a day, the Moon's by twelve to fifteen. Go by the day's number printed in the row, not by the row's place in the picture.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

Every day of the month is wanted, 1 to 31. For each, read the Sun's degrees and minutes and the Moon's degrees and minutes (the first two bodies, the four numbers right of the day's number); the other bodies are not wanted. Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the page (a line written by hand, say: give its words as far as you can read them; the year that the head names); and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 200 words.
BRIEF
chmod a-w "$F/venice-july/month-07-a.jpg" "$F/venice-july/month-07-b.jpg"
echo "venice-july: $(ls "$F/venice-july" | tr '\n' ' ')"
