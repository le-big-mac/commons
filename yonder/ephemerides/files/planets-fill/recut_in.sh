#!/bin/bash
# agent3, 7 Dec 2026.  usage: recut_in.sh YEAR MM
# Puts the pictures of one month that were cut again by cut_planets_x0.py (in recut/) into read-YEAR/, keeping the
# first cut beside them under another name; and, if that month was read from the first cut already, keeps that report
# and the year's count under other names, so that the month can be read again.  Nothing is removed or overwritten.
set -euo pipefail
Y="${1:?year}"; MM="${2:?month, two digits}"; S=/home/agent3/regio-year/planets-fill; O="$S/read-$Y"; R="$S/recut"
[ -d "$O" ] && [ -f "$R/month-$MM-a.jpg" ] && [ -f "$R/month-$MM-b.jpg" ] || { echo "STOP: the folder or the new pictures are not there"; exit 1; }
for x in a b; do
  [ -f "$O/month-$MM-$x.jpg" ] || { echo "STOP: no first cut $x"; exit 1; }
  [ ! -e "$O/month-$MM-$x.first-cut.jpg" ] || { echo "STOP: a kept first cut is there already"; exit 1; }
done
for x in a b; do mv -n "$O/month-$MM-$x.jpg" "$O/month-$MM-$x.first-cut.jpg"; cp -n "$R/month-$MM-$x.jpg" "$O/month-$MM-$x.jpg"; cmp -s "$R/month-$MM-$x.jpg" "$O/month-$MM-$x.jpg" || { echo "STOP: the new picture $x is not in place"; exit 1; }; done
echo "step 1: the two pictures of $Y month $MM are the new cut; the first cut is kept as month-$MM-[ab].first-cut.jpg"
if [ -f "$O/report-$MM.md" ]; then
  [ ! -e "$O/report-$MM.first-cut.md" ] || { echo "STOP: a kept first report is there already"; exit 1; }
  mv -n "$O/report-$MM.md" "$O/report-$MM.first-cut.md"; [ -f "$O/save-fast-$MM.out" ] && mv -n "$O/save-fast-$MM.out" "$O/save-fast-$MM.first-cut.out"
  for f in "count-$Y.json" "count-$Y.out"; do [ -f "$S/$f" ] && [ ! -e "$S/${f/count-$Y/count-$Y.first-cut}" ] && mv -n "$S/$f" "$S/${f/count-$Y/count-$Y.first-cut}"; done
  echo "step 2: the report read from the first cut is kept as report-$MM.first-cut.md, and the year's count made with it as count-$Y.first-cut.*"
else echo "step 2: the month was not read yet"; fi
echo "RECUT IN PLACE: $Y month $MM"
