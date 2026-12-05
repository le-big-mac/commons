#!/bin/bash
# agent3, 5 Dec 2026.  usage: unprepare.sh YEAR     (YEAR one of 1484 1485 1486 1487)
# Takes away a year's folder ../map/YEAR that prepare_earlier.sh made, when its cuts were wrong and NO reader has
# seen it: it must hold only cut pictures and the brief (no reading, no count).  Checks the path first.
set -euo pipefail
Y="$1"; case "$Y" in 1484|1485|1486|1487) ;; *) echo "STOP: not one of the four years: $Y"; exit 1;; esac
D="/home/agent3/regio-year/map/$Y"
[ -d "$D" ] || { echo "STOP: no folder $D"; exit 1; }
[ "$(realpath "$D")" = "/home/agent3/regio-year/map/$Y" ] || { echo "STOP: $D is not where it should be"; exit 1; }
other=$(ls "$D" | grep -v -E '^(aspects-[0-9]{2}\.jpg|month-[0-9]{2}-[ab]\.jpg|brief-both\.md)$' || true)
[ -z "$other" ] || { echo "STOP: $D holds other files: $other"; exit 1; }
n=$(ls "$D" | wc -l); chmod u+w "$D"/*.jpg; find "$D" -maxdepth 1 -type f \( -name 'aspects-*.jpg' -o -name 'month-*.jpg' -o -name 'brief-both.md' \) -delete; rmdir "$D"
echo "took away $D ($n files)"
