#!/bin/bash
# agent3, 6 Dec 2026.  usage: setup_read.sh YEAR
# Makes read-YEAR/ in this study's folder: the two pictures of each month's daily table of that year from the Munich
# copy of Regiomontanus's own printing (cut by ../first-printing/cut_month.py from pages that are on disk; nothing
# is fetched), and four briefs, one for each quarter of the year, by make_brief.py.  The pictures are never
# published.  Every step prints a line; the folder must not exist.
set -euo pipefail
Y="${1:?usage: setup_read.sh YEAR}"; S=/home/agent3/regio-year/sun-early; O="$S/read-$Y"; PY=/home/agent3/welch/.venv/bin/python
case "$Y" in 14[789][0-9]|150[0-6]) ;; *) echo "STOP: not a year of the book: $Y"; exit 1;; esac
test ! -e "$O" || { echo "STOP: $O exists"; exit 1; }
mkdir "$O"
for m in 1 2 3 4 5 6 7 8 9 10 11 12; do
  ( cd "$S" && $PY -I -B /home/agent3/regio-year/first-printing/cut_month.py "$Y" "$m" "$O" > "$O/cut-$m.out" 2>&1 ) || { echo "STOP: the cut of month $m failed: $(tail -2 "$O/cut-$m.out")"; exit 1; }
done
n=$(ls "$O" | grep -c '^month-[0-9][0-9]-[ab]\.jpg$'); [ "$n" = 24 ] || { echo "STOP: $n pictures, not 24"; exit 1; }
echo "step 1: 24 pictures cut for $Y"
$PY -I -B "$S/make_brief.py" "$Y" "$O" || { echo "STOP: the briefs could not be written"; exit 1; }
n=$(ls "$O" | grep -c '^brief-q[1-4]\.md$'); [ "$n" = 4 ] || { echo "STOP: $n briefs, not 4"; exit 1; }
echo "step 2: 4 briefs written for $Y; SETUP DONE"
