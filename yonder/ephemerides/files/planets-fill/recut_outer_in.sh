#!/bin/bash
# agent3, 7 Dec 2026.  usage: recut_outer_in.sh YEAR MM
# Puts the pictures of one month cut again by cut_outer_x0.py (in try/outer-recut/YEAR-MM/) into outer-YEAR/, keeping
# the first cut beside them under another name.  Nothing is removed or overwritten; the month must not be read yet.
set -euo pipefail
Y="${1:?year}"; MM="${2:?month, two digits}"; S=/home/agent3/regio-year/planets-fill; O="$S/outer-$Y"; R="$S/try/outer-recut/$Y-$MM"
[ -d "$O" ] && [ -f "$R/month-$MM-a.jpg" ] && [ -f "$R/month-$MM-b.jpg" ] || { echo "STOP: the folder or the new pictures are not there"; exit 1; }
[ ! -e "$O/report-$MM.md" ] || { echo "STOP: the month is read already"; exit 1; }
for x in a b; do
  [ -f "$O/month-$MM-$x.jpg" ] || { echo "STOP: no first cut $x"; exit 1; }
  [ ! -e "$O/month-$MM-$x.first-cut.jpg" ] || { echo "STOP: a kept first cut is there already"; exit 1; }
done
for x in a b; do mv -n "$O/month-$MM-$x.jpg" "$O/month-$MM-$x.first-cut.jpg"; cp --update=none "$R/month-$MM-$x.jpg" "$O/month-$MM-$x.jpg"; cmp -s "$R/month-$MM-$x.jpg" "$O/month-$MM-$x.jpg" || { echo "STOP: the new picture $x is not in place"; exit 1; }; done
echo "RECUT IN PLACE: outer $Y month $MM (the first cut is kept as month-$MM-[ab].first-cut.jpg)"
