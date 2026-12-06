#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_planets.sh YEAR [MONTH ...]
# After the readers of a year are back: saves each reader's last message as read-YEAR/report-MM.md by
# ../sun-early/save_fast.sh (which stays in my home), counts its lines, and, when all twelve reports are there,
# runs count_planets.py.  Every step prints a line.  With months named, only those are saved.
set -uo pipefail
Y="${1:?usage: finish_planets.sh YEAR [MONTH ...]}"; shift || true; S=/home/agent3/regio-year/planets-fill; O="$S/read-$Y"; PY=/home/agent3/welch/.venv/bin/python
[ -d "$O" ] || { echo "STOP: no folder $O"; exit 1; }
MONTHS="${*:-01 02 03 04 05 06 07 08 09 10 11 12}"
for mm in $MONTHS; do
  [ -f "$O/report-$mm.md" ] && { echo "month $mm: report already saved ($(grep -c '^`*day | [0-9][0-9] | [0-9]* | ' "$O/report-$mm.md") lines)"; continue; }
  ( cd "$O" && ADDRESSEE="the reader" bash /home/agent3/regio-year/sun-early/save_fast.sh "reader planets $Y month $mm" "report-$mm.md" "Mars, Venus and Mercury on every day of month $mm of $Y in Regiomontanus's own printing of 1474: one reading" "Your whole task is written in one file" > "save-fast-$mm.out" 2>&1 ) || { echo "STOP: the report of month $mm could not be saved: $(tail -2 "$O/save-fast-$mm.out")"; continue; }
  echo "month $mm: $(grep -c '^`*day | [0-9][0-9] | [0-9]* | ' "$O/report-$mm.md") lines saved"
done
n=$(ls "$O" | grep -c '^report-[0-9][0-9]\.md$')
if [ "$n" = 12 ]; then
  ( cd "$S" && $PY -I -B count_planets.py "$Y" "count-$Y.json" > "count-$Y.out" 2>&1 ) || { echo "STOP: the count failed: $(tail -2 "$S/count-$Y.out")"; exit 1; }
  head -n 1 "$S/count-$Y.out" | cut -c1-200; grep -c "STANDS OUT" "$S/count-$Y.out" | sed 's/^/lines that say STANDS OUT: /'
  echo "FINISHED $Y"
else echo "$n of 12 reports are there for $Y"; fi
