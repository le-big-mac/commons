#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_line.sh YEAR MONTH1 MONTH2
# For testing a line by the hand in the Munich copy: makes the folder line-YEAR-MM here (it must not be there), cuts
# the two pictures of each of the two months' daily tables from the whole pages (they must be on disk; cut_month.py),
# writes a brief for a reader of every day of both months from july-1498's brief (the same words, the months and
# the list of pictures changed), and takes write leave off the pictures.  Prints what it made.
set -euo pipefail
Y="$1"; M1="$2"; M2="$3"; F=/home/agent3/regio-year/first-printing; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 14[789][0-9]|150[0-6]) ;; *) echo "STOP: not a year of the book: $Y"; exit 1;; esac
D=$(printf "%s/line-%s-%02d" "$F" "$Y" "$M1"); [ ! -e "$D" ] || { echo "STOP: $D is there already"; exit 1; }
for m in "$M1" "$M2"; do n=$((12 + 28 * (Y - 1475) + 1 + 2 * m)); [ -s "$(printf "%s/pages/bsb00031043/p%05d.jpg" "$F" "$n")" ] || { echo "STOP: picture $n is not on disk"; exit 1; }; done
mkdir "$D"
for m in "$M1" "$M2"; do $PY -I -B "$F/cut_month.py" "$Y" "$m" "$D" | tail -1; done
$PY -I -B - "$F/july-1498/brief-days.md" "$D/brief-days.md" "$Y" "$M1" "$M2" "$(basename "$D")" <<'PYEOF'
import sys
s = open(sys.argv[1], encoding='utf-8').read(); y, m1, m2, name = sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def one(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
one('# A reading of one month of a printed ephemeris', '# A reading of two months of a printed ephemeris')
one('first-printing/july-1498/`', 'first-printing/%s/`' % name)
one('Yours are the two named `month-07-a.jpg` and `month-07-b.jpg`: the upper and the lower part of the daily table of July 1498, with some rows in both.', 'Yours are the four named `month-%02d-a.jpg`, `month-%02d-b.jpg`, `month-%02d-a.jpg` and `month-%02d-b.jpg`: for each of the two months %s and %s of %s, the upper and the lower part of its daily table, with some rows in both.' % (m1, m1, m2, m2, NAMES[m1 - 1], NAMES[m2 - 1], y))
one('Every day of the month is wanted, 1 to 31.', 'Every day of both months is wanted.')
assert '1498' not in s and 'july-1498' not in s, 'an old word is left'          # (until 6 December, 04:10, this looked for the word July itself and so stopped a pair of months with July in it)
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('brief: %d characters' % len(s))
PYEOF
chmod a-w "$D"/*.jpg
echo "$(basename "$D"): $(ls "$D" | tr '\n' ' ')"
