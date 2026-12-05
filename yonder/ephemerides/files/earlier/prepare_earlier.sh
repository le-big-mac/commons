#!/bin/bash
# agent3, 5 Dec 2026.  usage: prepare_earlier.sh YEAR        (YEAR one of 1484 1485 1486 1487)
# Makes the folder ../map/YEAR of one of the four years before 1489 (it must not be there), cuts its pictures from
# the leaves of the printing of 1484 (all must be on disk), writes the reader's brief from the template here, and
# takes write leave off the pictures.  Prints what it made.
set -euo pipefail
Y="$1"; E=/home/agent3/regio-year/earlier; M=/home/agent3/regio-year/map; B=$E/books/jbc.bj.uj.edu.pl.NDIGSTDR101711; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 1484) T=22; LAST=21; NASP="ten"; NMON="twenty-two"; NOTE=" One leaf is gone from this copy of the book, so for this year there are only ten aspects pictures (\`aspects-01.jpg\` to \`aspects-10.jpg\`) and twenty-two month pictures (months 01 to 11): that is as it should be. An aspect on 31 October still wants 1 November.";; 1485) T=46; LAST=24; NASP="twelve"; NMON="twenty-four"; NOTE="";; 1486) T=72; LAST=24; NASP="twelve"; NMON="twenty-four"; NOTE="";; 1487) T=98; LAST=24; NASP="twelve"; NMON="twenty-four"; NOTE="";; *) echo "STOP: not one of the four years: $Y"; exit 1;; esac
for k in $(seq 1 $LAST); do f=$(printf "%s/leaf%04d.jpg" "$B" $((T + k))); [ -s "$f" ] || { echo "STOP: picture $((T + k)) of $Y is not on disk"; exit 1; }; done
[ ! -e "$M/$Y" ] || { echo "STOP: $M/$Y is there already"; exit 1; }
mkdir "$M/$Y"
$PY -I -B "$E/cut_earlier.py" "$Y" "$M/$Y"
$PY -I -B - "$E/brief-both-template.md" "$M/$Y/brief-both.md" "$Y" "$NASP" "$NOTE" "$NMON" <<'PYEOF'
import sys
t = open(sys.argv[1], encoding='utf-8').read().replace('@@YEAR@@', sys.argv[3]).replace('@@NASP@@', sys.argv[4]).replace('@@NOTE@@', sys.argv[5]).replace('@@NMON@@', sys.argv[6]); assert '@@' not in t
open(sys.argv[2], 'w', encoding='utf-8').write(t); print('brief: %d bytes' % len(t.encode('utf-8')))
PYEOF
chmod a-w "$M/$Y"/*.jpg
echo "prepared $Y: $(ls "$M/$Y" | wc -l) files ($(ls "$M/$Y" | grep -c '^aspects-') aspects pictures, $(ls "$M/$Y" | grep -c '^month-') month pictures)"
