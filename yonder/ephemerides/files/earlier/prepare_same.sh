#!/bin/bash
# agent3, 5 Dec 2026.  usage: prepare_same.sh YEAR        (YEAR one of 1489 1493 1498)
# For setting the two printings side by side: makes the folder same-YEAR here (it must not be there), cuts the
# twelve aspects pictures of YEAR from the leaves of the printing of 1484, writes the reader's brief, and takes write
# leave off the pictures.  Prints what it made.
set -euo pipefail
Y="$1"; E=/home/agent3/regio-year/earlier; B=$E/books/jbc.bj.uj.edu.pl.NDIGSTDR101711; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 1489) T=124;; 1493) T=226;; 1498) T=352;; *) echo "STOP: not a year whose pages I have found: $Y"; exit 1;; esac
for m in $(seq 1 12); do f=$(printf "%s/leaf%04d.jpg" "$B" $((T + 2 * m))); [ -s "$f" ] || { echo "STOP: picture $((T + 2 * m)) of $Y is not on disk"; exit 1; }; done
[ ! -e "$E/same-$Y" ] || { echo "STOP: $E/same-$Y is there already"; exit 1; }
mkdir "$E/same-$Y"
$PY -I -B "$E/cut_earlier.py" "$Y" "$E/same-$Y" aspects
sed "s/@@YEAR@@/$Y/g" "$E/brief-aspects-template.md" > "$E/same-$Y/brief-aspects.md"
if grep -q '@@' "$E/same-$Y/brief-aspects.md"; then echo "STOP: a marker is left in the brief"; exit 1; fi
chmod a-w "$E/same-$Y"/*.jpg
echo "prepared same-$Y: $(ls "$E/same-$Y" | wc -l) files ($(ls "$E/same-$Y" | grep -c '^aspects-') aspects pictures)"
