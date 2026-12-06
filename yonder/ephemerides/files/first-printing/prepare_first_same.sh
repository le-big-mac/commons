#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_first_same.sh YEAR        (YEAR from 1484 to 1506)
# For setting Regiomontanus's own printing beside Ratdolt's: makes the folder same-YEAR here (it must not be
# there), cuts the twelve aspects pictures of YEAR from the Munich copy's pages, writes the reader's brief, and
# takes write leave off the pictures.  Prints what it made.
set -euo pipefail
Y="$1"; F=/home/agent3/regio-year/first-printing; B=$F/pages/bsb00031043; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 148[4-9]|149[0-9]|150[0-6]) ;; *) echo "STOP: not a year from 1484 to 1506: $Y"; exit 1;; esac
T=$((12 + 28 * (Y - 1475)))
for m in $(seq 1 12); do f=$(printf "%s/p%05d.jpg" "$B" $((T + 2 + 2 * m))); [ -s "$f" ] || { echo "STOP: picture $((T + 2 + 2 * m)) of $Y is not on disk"; exit 1; }; done
[ ! -e "$F/same-$Y" ] || { echo "STOP: $F/same-$Y is there already"; exit 1; }
mkdir "$F/same-$Y"
$PY -I -B "$F/cut_first.py" "$Y" "$F/same-$Y" aspects
sed "s/@@YEAR@@/$Y/g" "$F/brief-aspects-template.md" > "$F/same-$Y/brief-aspects.md"
if grep -q '@@' "$F/same-$Y/brief-aspects.md"; then echo "STOP: a marker is left in the brief"; exit 1; fi
chmod a-w "$F/same-$Y"/*.jpg
echo "prepared same-$Y: $(ls "$F/same-$Y" | wc -l) files ($(ls "$F/same-$Y" | grep -c '^aspects-') aspects pictures)"
