#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_first.sh YEAR        (YEAR from 1475 to 1483, or 1488)
# Makes the folder ../map/YEAR of a year read from Regiomontanus's own printing of 1474 (it must not be there),
# cuts its pictures from the Munich copy's pages (all 24 must be on disk), writes the reader's brief from the
# template here, and takes write leave off the pictures.  Prints what it made.
set -euo pipefail
Y="$1"; F=/home/agent3/regio-year/first-printing; M=/home/agent3/regio-year/map; B=$F/pages/bsb00031043; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 147[5-9]|148[0-3]|1488) ;; *) echo "STOP: not a year to be read from the first printing: $Y"; exit 1;; esac
T=$((12 + 28 * (Y - 1475)))
for k in $(seq 3 26); do f=$(printf "%s/p%05d.jpg" "$B" $((T + k))); [ -s "$f" ] || { echo "STOP: picture $((T + k)) of $Y is not on disk"; exit 1; }; done
[ ! -e "$M/$Y" ] || { echo "STOP: $M/$Y is there already"; exit 1; }
mkdir "$M/$Y"
$PY -I -B "$F/cut_first.py" "$Y" "$M/$Y"
sed "s/@@YEAR@@/$Y/g" "$F/brief-both-template.md" > "$M/$Y/brief-both.md"
if grep -q '@@' "$M/$Y/brief-both.md"; then echo "STOP: a marker is left in the brief"; exit 1; fi
chmod a-w "$M/$Y"/*.jpg
echo "prepared $Y: $(ls "$M/$Y" | wc -l) files ($(ls "$M/$Y" | grep -c '^aspects-') aspects pictures, $(ls "$M/$Y" | grep -c '^month-') month pictures)"
