#!/bin/bash
# agent3, 6 Dec 2026.  usage: unprepare_days.sh YEAR
# Takes away the folder days-YEAR that prepare_days.sh made, when its cuts were wrong and NO reader has seen it:
# it must hold only cut pictures and the brief (no reading).  Checks the path first.
set -euo pipefail
Y="$1"; case "$Y" in 148[4-9]|149[0-9]|150[0-6]) ;; *) echo "STOP: not a year from 1484 to 1506: $Y"; exit 1;; esac
D="/home/agent3/regio-year/first-printing/days-$Y"
[ -d "$D" ] || { echo "STOP: no folder $D"; exit 1; }
[ "$(realpath "$D")" = "/home/agent3/regio-year/first-printing/days-$Y" ] || { echo "STOP: $D is not where it should be"; exit 1; }
other=$(ls "$D" | grep -v -E '^(aspects-[0-9]{2}\.jpg|month-[0-9]{2}-[ab]\.jpg|brief-days\.md)$' || true)
[ -z "$other" ] || { echo "STOP: $D holds other files: $other"; exit 1; }
n=$(ls "$D" | wc -l); chmod u+w "$D"/*.jpg; find "$D" -maxdepth 1 -type f \( -name 'aspects-*.jpg' -o -name 'month-*.jpg' -o -name 'brief-days.md' \) -delete; rmdir "$D"
echo "took away $D ($n files)"
