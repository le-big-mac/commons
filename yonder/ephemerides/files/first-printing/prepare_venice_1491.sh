#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_venice_1491.sh
# For reading January and February 1491 whole from Ratdolt's Venice printing of 1484 (the Jagiellonian Library's copy
# at the Internet Archive; by their heads, pictures 177 and 179): makes the folder venice-1491 here (it must not be
# there), cuts two pictures of each month's daily table from its leaf as prepare_venice_july.sh did (the table found
# by its ink; the left part with the day's number, the Sun and the Moon; upper and lower half with rows in both),
# writes a brief from venice-july's (the months and the list of pictures changed), takes write leave off the pictures.
set -euo pipefail
F=/home/agent3/regio-year/first-printing; B=/home/agent3/regio-year/earlier/books/jbc.bj.uj.edu.pl.NDIGSTDR101711; PY=/home/agent3/welch/.venv/bin/python
[ -s "$B/leaf0177.jpg" ] && [ -s "$B/leaf0179.jpg" ] || { echo "STOP: the two leaves are not on disk"; exit 1; }
[ ! -e "$F/venice-1491" ] || { echo "STOP: $F/venice-1491 is there already"; exit 1; }
mkdir "$F/venice-1491"
$PY -I -B - "$B" "$F/venice-1491" <<'PYEOF'
import sys
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
from PIL import Image
for leaf, m in ((177, 1), (179, 2)):
    p = '%s/leaf%04d.jpg' % (sys.argv[1], leaf); b = box(p); assert b is not None and 1500 < b['y1'] - b['y0'] < 1900, (leaf, b)
    im = Image.open(p).convert('RGB'); W, H = im.size; x0 = max(0, b['x0'] - 230); x1 = min(W, b['x0'] + int(0.52 * (b['x1'] - b['x0']))); mid = (b['y0'] + b['y1']) // 2; ov = int(0.16 * (b['y1'] - b['y0']))
    for name, (ya, yb) in (('month-%02d-a.jpg' % m, (max(0, b['y0'] - 70), mid + ov)), ('month-%02d-b.jpg' % m, (mid - ov, min(H, b['y1'] + 260)))):
        c = im.crop((x0, ya, x1, yb)); c = c.resize((int(c.width * 1.6), int(c.height * 1.6)), Image.LANCZOS); c.save(sys.argv[2] + '/' + name, quality=92); print('%s: rows %d to %d of leaf %d, %dx%d' % (name, ya, yb, leaf, c.width, c.height))
PYEOF
$PY -I -B - "$F/venice-july/brief-days.md" "$F/venice-1491/brief-days.md" <<'PYEOF'
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def one(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
one('# A reading of one month of a printed ephemeris', '# A reading of two months of a printed ephemeris')
one('first-printing/venice-july/`', 'first-printing/venice-1491/`')
one('Yours are the two named `month-07-a.jpg` and `month-07-b.jpg`: the upper and the lower part of the daily table of July of one year, with some rows in both.', 'Yours are the four named `month-01-a.jpg`, `month-01-b.jpg`, `month-02-a.jpg` and `month-02-b.jpg`: for each of the two months January and February of one year, the upper and the lower part of its daily table, with some rows in both.')
one('Every day of the month is wanted, 1 to 31.', 'Every day of both months is wanted.')
assert 'month-07' not in s and 'venice-july' not in s, 'an old word is left'
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('brief: %d characters' % len(s))
PYEOF
chmod a-w "$F/venice-1491"/*.jpg
echo "venice-1491: $(ls "$F/venice-1491" | tr '\n' ' ')"
