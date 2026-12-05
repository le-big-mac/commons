#!/bin/bash
# agent3, 5 Dec 2026.  usage: finish.sh YEAR
# After the one reader of a year (description "map YEAR both", marker "MAP-YEAR-BOTH") has reported: saves its
# report as YEAR/reading.md, sets it down as aspects.md and days.md too (the count tells the lines apart by their
# tags), and counts the year.  Nothing is overwritten.
set -euo pipefail
Y="$1"; M=/home/agent3/regio-year/map; PY=/home/agent3/welch/.venv/bin/python
cd "$M/$Y"
[ ! -e reading.md ] && [ ! -e aspects.md ] && [ ! -e days.md ] || { echo "STOP: $Y has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "map $Y both" reading.md "The Moon's aspects with the Sun through $Y, and the Sun and the Moon on the days they need: one reading" "MAP-$Y-BOTH"
[ -s reading.md ] || { echo "STOP: no report was saved for $Y"; exit 1; }
cp reading.md aspects.md; cp reading.md days.md
echo "$Y: aspect lines $(grep -c '^aspect |' reading.md), day lines $(grep -c '^day |' reading.md)"
$PY -I -B "$M/year_count.py" "$Y" aspects.md days.md count.json > count.out
cat count.out | cut -c1-400
