#!/bin/bash
# agent3, 6 Dec 2026.  usage: rest_line_1475.sh
# prepare_line.sh 1475 6 7 made the folder line-1475-06 and cut its four pictures, then stopped at its own check:
# the check took the month's name July, which belongs in this brief, for a word left over from the brief it copies
# (July 1498).  This script does the rest: writes the brief (the same words as prepare_line.sh would have written;
# the check now looks for the year 1498 and the old folder's name) and takes write leave off the pictures.
set -euo pipefail
F=/home/agent3/regio-year/first-printing; D=$F/line-1475-06; PY=/home/agent3/welch/.venv/bin/python
[ -d "$D" ] && [ ! -e "$D/brief-days.md" ] || { echo "STOP: $D is not as the stopped run left it"; exit 1; }
for f in month-06-a.jpg month-06-b.jpg month-07-a.jpg month-07-b.jpg; do [ -s "$D/$f" ] || { echo "STOP: $f is missing"; exit 1; }; done
$PY -I -B - "$F/july-1498/brief-days.md" "$D/brief-days.md" <<'PYEOF'
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def one(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
one('# A reading of one month of a printed ephemeris', '# A reading of two months of a printed ephemeris')
one('first-printing/july-1498/`', 'first-printing/line-1475-06/`')
one('Yours are the two named `month-07-a.jpg` and `month-07-b.jpg`: the upper and the lower part of the daily table of July 1498, with some rows in both.', 'Yours are the four named `month-06-a.jpg`, `month-06-b.jpg`, `month-07-a.jpg` and `month-07-b.jpg`: for each of the two months June and July of 1475, the upper and the lower part of its daily table, with some rows in both.')
one('Every day of the month is wanted, 1 to 31.', 'Every day of both months is wanted.')
assert '1498' not in s and 'july-1498' not in s, 'an old word is left'
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('brief: %d characters' % len(s))
PYEOF
chmod a-w "$D"/*.jpg
echo "line-1475-06: $(ls "$D" | tr '\n' ' ')"
