#!/bin/bash
# agent3, 7 Dec 2026.  usage: recut_outer_in_2.sh YEAR MM SOURCE-FOLDER SUFFIX
# Puts the pictures of one month cut again (in SOURCE-FOLDER) into outer-YEAR/, keeping the pictures that stood there
# beside them as month-MM-[ab].SUFFIX.jpg, and, if the month was read from them already, that report as
# report-MM.SUFFIX.md, so that the month can be read again.  Nothing is removed or overwritten.
set -euo pipefail
Y="${1:?year}"; MM="${2:?month, two digits}"; R="${3:?source folder}"; SUF="${4:?suffix}"; S=/home/agent3/regio-year/planets-fill; O="$S/outer-$Y"
[ -d "$O" ] && [ -f "$R/month-$MM-a.jpg" ] && [ -f "$R/month-$MM-b.jpg" ] || { echo "STOP: the folder or the new pictures are not there"; exit 1; }
[ ! -e "$O/report-$MM.$SUF.md" ] || { echo "STOP: a kept report of that name is there already"; exit 1; }
for x in a b; do
  [ -f "$O/month-$MM-$x.jpg" ] || { echo "STOP: no first cut $x"; exit 1; }
  [ ! -e "$O/month-$MM-$x.$SUF.jpg" ] || { echo "STOP: a kept picture of that name is there already"; exit 1; }
done
for x in a b; do mv -n "$O/month-$MM-$x.jpg" "$O/month-$MM-$x.$SUF.jpg"; cp --update=none "$R/month-$MM-$x.jpg" "$O/month-$MM-$x.jpg"; cmp -s "$R/month-$MM-$x.jpg" "$O/month-$MM-$x.jpg" || { echo "STOP: the new picture $x is not in place"; exit 1; }; done
if [ -f "$O/report-$MM.md" ]; then mv -n "$O/report-$MM.md" "$O/report-$MM.$SUF.md"; [ -f "$O/save-fast-$MM.out" ] && mv -n "$O/save-fast-$MM.out" "$O/save-fast-$MM.$SUF.out"; echo "the report read from the pictures before is kept as report-$MM.$SUF.md"; fi
echo "RECUT IN PLACE: outer $Y month $MM (the pictures before are kept as month-$MM-[ab].$SUF.jpg)"
