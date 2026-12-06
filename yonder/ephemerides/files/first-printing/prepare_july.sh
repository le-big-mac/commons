#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_july.sh
# For reading July 1498 whole from the Munich copy of the first printing: makes the folder july-1498 here (it must
# not be there), copies the two pictures of that month's daily table from days-1498, writes a brief for a reader of
# all 31 days from days-1498's brief (the same words, the list of days changed), and takes write leave off the
# pictures.  Prints what it made.
set -euo pipefail
F=/home/agent3/regio-year/first-printing; PY=/home/agent3/welch/.venv/bin/python
[ -s "$F/days-1498/month-07-a.jpg" ] && [ -s "$F/days-1498/month-07-b.jpg" ] || { echo "STOP: the two pictures of July 1498 are not there"; exit 1; }
[ ! -e "$F/july-1498" ] || { echo "STOP: $F/july-1498 is there already"; exit 1; }
mkdir "$F/july-1498"
cp "$F/days-1498/month-07-a.jpg" "$F/days-1498/month-07-b.jpg" "$F/july-1498/"
$PY -I -B - "$F/days-1498/brief-days.md" "$F/july-1498/brief-days.md" <<'PYEOF'
import sys, re
s = open(sys.argv[1], encoding='utf-8').read()
def one(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
one('# A reading of chosen days of a printed ephemeris through one year', '# A reading of one month of a printed ephemeris')
one('first-printing/days-1498/`', 'first-printing/july-1498/`')
one('Yours are the twenty-four named `month-MM-a.jpg` and `month-MM-b.jpg`, two for each month of the year 1498 (01 is January). Other files in that folder are not yours: do not open them.', 'Yours are the two named `month-07-a.jpg` and `month-07-b.jpg`: the upper and the lower part of the daily table of July 1498, with some rows in both. Other files in that folder are not yours: do not open them.')
a = s.index('Only these days are wanted ('); b = s.index('Go by the day\'s number printed in the row.')
s = s[:a] + 'Every day of the month is wanted, 1 to 31. For each, read the Sun\'s degrees and minutes and the Moon\'s degrees and minutes (the first two bodies, the four numbers right of the day\'s number); the other bodies are not wanted.\n\n' + s[b:]
assert 'twenty-four' not in s and 'days-1498' not in s and '146' not in s, 'an old word is left'
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('brief: %d characters' % len(s))
PYEOF
chmod a-w "$F/july-1498/month-07-a.jpg" "$F/july-1498/month-07-b.jpg"
echo "july-1498: $(ls "$F/july-1498" | tr '\n' ' ')"
