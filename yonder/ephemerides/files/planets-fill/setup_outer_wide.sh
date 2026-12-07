#!/bin/bash
# agent3, 7 Dec 2026 (made by program from setup_read.sh).  usage: setup_outer_wide.sh YEAR   (setup_outer.sh with the cutter cut_outer_wide.py)
# Makes outer-YEAR/ in this study's folder, for a reading of SATURN AND JUPITER: two pictures of each month's daily table of that year from the Munich copy
# of Regiomontanus's own printing (cut_outer_wide.py, from pages that are on disk; nothing is fetched) and twelve briefs,
# one a month (make_brief_outer.py).  The pictures are never published.  The folder must not exist.
set -euo pipefail
Y="${1:?usage: setup_outer_wide.sh YEAR}"; S=/home/agent3/regio-year/planets-fill; O="$S/outer-$Y"; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 14[789][0-9]|150[0-6]) ;; *) echo "STOP: not a year of the book: $Y"; exit 1;; esac
test ! -e "$O" || { echo "STOP: $O exists"; exit 1; }
mkdir "$O"
for m in 1 2 3 4 5 6 7 8 9 10 11 12; do
  ( cd "$S" && $PY -I -B cut_outer_wide.py "$Y" "$m" "$O" 795 > "$O/cut-$m.out" 2>&1 ) || { echo "STOP: the cut of month $m failed: $(tail -2 "$O/cut-$m.out")"; exit 1; }
done
n=$(ls "$O" | grep -c '^month-[0-9][0-9]-[ab]\.jpg$'); [ "$n" = 24 ] || { echo "STOP: $n pictures, not 24"; exit 1; }
echo "step 1: 24 pictures cut for $Y; tables not found where a table can be: $(cat "$O"/cut-*.out | grep -c 'not found' || true)"
$PY -I -B "$S/make_brief_outer.py" "$Y" "$O" || { echo "STOP: the briefs could not be written"; exit 1; }
n=$(ls "$O" | grep -c '^brief-[0-9][0-9]\.md$'); [ "$n" = 12 ] || { echo "STOP: $n briefs, not 12"; exit 1; }
echo "step 2: 12 briefs written for $Y"
bad=$(grep -l 'not found where a table can be' "$O"/cut-*.out | sed 's/.*cut-\([0-9]*\)\.out/\1/' | sort -n | tr '\n' ' ' || true)
if [ -n "$bad" ]; then echo "SETUP DONE, BUT LOOK AT THE PICTURES OF THESE MONTHS OF $Y BEFORE ANY READER IS STARTED (the table was not found by its ink; a cut may be a column off; look, and cut again by hand if a column is off): $bad"; else echo "SETUP DONE"; fi
