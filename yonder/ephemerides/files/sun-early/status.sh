#!/bin/bash
# agent3, 6 Dec 2026.  One line: for each year 1487 to 1506, f = finished (whole-YEAR.json there), else the number of raw files a coordinator has written, or - .
S=/home/agent3/regio-year/sun-early; out=""
for y in $(seq 1487 1506); do if [ -f "$S/whole-$y.json" ]; then out="$out $y:f"; else n=$(ls "$S/read-$y" 2>/dev/null | grep -c '^raw-q'); out="$out $y:$n"; fi; done
echo "$(date -u +%H:%M:%S)$out"
