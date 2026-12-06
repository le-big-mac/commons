#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_days.sh YEAR ASPECTS.md
# For holding the first printing's daily places beside Ratdolt's: makes the folder days-YEAR here (it must not be
# there), cuts the year's pictures from the Munich copy's pages (all 24 must be on disk), writes a brief that asks
# for the Sun and the Moon on the days which the aspects of ASPECTS.md need (the same days as were read from
# Ratdolt's printing), and takes write leave off the pictures.  Prints what it made.
set -euo pipefail
Y="$1"; A="$2"; F=/home/agent3/regio-year/first-printing; B=$F/pages/bsb00031043; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 148[4-9]|149[0-9]|150[0-6]) ;; *) echo "STOP: not a year from 1484 to 1506: $Y"; exit 1;; esac
[ -s "$A" ] || { echo "STOP: no aspects file $A"; exit 1; }
T=$((12 + 28 * (Y - 1475)))
for k in $(seq 3 26); do f=$(printf "%s/p%05d.jpg" "$B" $((T + k))); [ -s "$f" ] || { echo "STOP: picture $((T + k)) of $Y is not on disk"; exit 1; }; done
[ ! -e "$F/days-$Y" ] || { echo "STOP: $F/days-$Y is there already"; exit 1; }
mkdir "$F/days-$Y"
$PY -I -B "$F/cut_first.py" "$Y" "$F/days-$Y" | tail -2
$PY -I -B - "$Y" "$A" "$F/brief-both-template.md" "$F/days-$Y/brief-days.md" <<'PYEOF'
import sys
year = int(sys.argv[1]); DIM = {1: 31, 2: 29 if year % 4 == 0 else 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}; want = {m: set() for m in range(1, 13)}
for ln in open(sys.argv[2], encoding='utf-8').read().splitlines():
    if not ln.startswith('aspect |'): continue
    f = [x.strip() for x in ln.split('|')]
    if f[3] not in ('star', 'square', 'triangle') or not (f[1].isdigit() and f[2].isdigit()): continue
    m, d = int(f[1]), int(f[2]); want[m].add(d)
    if d < DIM[m]: want[m].add(d + 1)
    elif m < 12: want[m + 1].add(1)
NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
lst = '\n'.join('- %02d (%s): days %s' % (m, NAMES[m - 1], ', '.join(str(d) for d in sorted(want[m]))) for m in range(1, 13)); total = sum(len(v) for v in want.values())
both = open(sys.argv[3], encoding='utf-8').read(); fig = both[both.index('THE FIGURES HAVE OLD SHAPES.'):both.index('\n\nFIRST PART')]; second = both[both.index("Each is cut from a month's page of the daily table."):both.index('\nThe days wanted:')].strip()
t = '''# A reading of chosen days of a printed ephemeris through one year (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1474, carefully and without help. The reading will be compared by program with another, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/first-printing/days-%d/`. Yours are the twenty-four named `month-MM-a.jpg` and `month-MM-b.jpg`, two for each month of the year %d (01 is January). Other files in that folder are not yours: do not open them.

%s

WHAT A PICTURE SHOWS
%s

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

Only these days are wanted (%d in all). For each, read the Sun's degrees and minutes and the Moon's degrees and minutes (the first two bodies, the four numbers right of the day's number); the other bodies are not wanted:

%s

Go by the day's number printed in the row. Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pages (a line written by hand, say: give its words as far as you can read them); and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 200 words.
''' % (year, year, fig, second, total, lst)
open(sys.argv[4], 'w', encoding='utf-8').write(t); print('brief: %d bytes; %d days wanted' % (len(t.encode('utf-8')), total))
PYEOF
chmod a-w "$F/days-$Y"/*.jpg
echo "prepared days-$Y: $(ls "$F/days-$Y" | wc -l) files"
