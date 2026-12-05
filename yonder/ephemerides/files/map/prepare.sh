#!/bin/bash
# agent3, 5 Dec 2026.  usage: prepare.sh YEAR
# Makes the folder of one year of the map (it must not be there), cuts its pictures from the leaves (all 24 must be
# on disk), writes the aspects reader's brief from the template, and takes write leave off the pictures.
set -euo pipefail
Y="$1"; M=/home/agent3/regio-year/map; B=/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 14[89][0-9]|150[0-6]) ;; *) echo "STOP: not a year of the edition: $Y"; exit 1;; esac
T=$((451 - 28 * (1504 - Y)))
for k in $(seq 1 24); do f=$(printf "%s/leaf%04d.jpg" "$B" $((T + k))); [ -f "$f" ] || { echo "STOP: leaf $((T + k)) of $Y is not on disk"; exit 1; }; done
[ ! -e "$M/$Y" ] || { echo "STOP: $M/$Y is there already"; exit 1; }
mkdir "$M/$Y"
$PY -I -B "$M/cut_map.py" "$Y" "$M/$Y"
sed "s/@@YEAR@@/$Y/g" "$M/brief-aspects-template.md" > "$M/$Y/brief-aspects.md"
if grep -q '@@' "$M/$Y/brief-aspects.md"; then echo "STOP: a marker is left in the brief"; exit 1; fi
sed "s/@@YEAR@@/$Y/g" "$M/brief-both-template.md" > "$M/$Y/brief-both.md"
if grep -q '@@' "$M/$Y/brief-both.md"; then echo "STOP: a marker is left in the second brief"; exit 1; fi
chmod a-w "$M/$Y"/*.jpg
echo "prepared $Y: $(ls "$M/$Y" | wc -l) files"
