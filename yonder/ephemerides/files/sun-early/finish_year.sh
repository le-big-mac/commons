#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_year.sh YEAR
# After the four readers of a year are back: saves each reader's last message (its notes) as read-YEAR/report-qN.md
# by save_fast.sh; where the reader wrote its lines into read-YEAR/lines-qN.txt (the briefs of make_brief_b.py), the
# lines are set under the saved report, so that year_whole.py reads every year in one way; then the count of
# year_whole.py.  Every step prints a line.
set -uo pipefail
Y="${1:?usage: finish_year.sh YEAR}"; S=/home/agent3/regio-year/sun-early; O="$S/read-$Y"; PY=/home/agent3/welch/.venv/bin/python
[ -d "$O" ] || { echo "STOP: no folder $O"; exit 1; }
i=0
for w in one two three four; do
  i=$((i+1))
  ( cd "$O" && ADDRESSEE="the reader" bash "$S/save_fast.sh" "reader $Y quarter $w" "report-q$i.md" "The Sun on every day of a quarter of $Y in Regiomontanus's own printing of 1474: one reading (quarter $i)" "Your whole task is written in one file" > "save-fast-q$i.out" 2>&1 ) || { echo "STOP: the report of quarter $i could not be saved: $(cat "$O/save-fast-q$i.out")"; exit 1; }
  if [ -f "$O/lines-q$i.txt" ]; then
    grep -q '^## The lines, as the reader wrote them' "$O/report-q$i.md" || { printf '\n## The lines, as the reader wrote them into lines-q%d.txt\n\n' "$i" >> "$O/report-q$i.md"; cat "$O/lines-q$i.txt" >> "$O/report-q$i.md"; }
  fi
  n=$(grep -c '^`*day | [0-9][0-9] | [0-9]* | ' "$O/report-q$i.md")
  echo "quarter $i: $n lines"
done
( cd "$S" && $PY -I -B year_whole.py "$Y" "whole-$Y.json" > "whole-$Y.out" 2>&1 ) || { echo "STOP: the count failed: $(tail -2 "$S/whole-$Y.out")"; exit 1; }
sed -n '2,5p' "$S/whole-$Y.out" | cut -c1-220; grep -E '^    ending 4' "$S/whole-$Y.out" | cut -c1-120
echo "FINISHED $Y"
