#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_read.sh one|two
# After the twelve readers of a round are back: saves each reader's last message as read/report-MM-r1.md (round
# "one") or read/report-MM-r2.md (round "two") by ../sun-early/save_fast.sh, and counts its day lines.
set -uo pipefail
R="${1:?usage: finish_read.sh one|two}"; case "$R" in one) k=1;; two) k=2;; *) echo "STOP: one or two"; exit 1;; esac
S=/home/agent3/regio-year/calendar-sun; O="$S/read"; bad=0
for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
  ( cd "$O" && ADDRESSEE="the reader" bash /home/agent3/regio-year/sun-early/save_fast.sh "calendar $m reader $R" "report-$m-r$k.md" "The Sun's column of month $m in Regiomontanus's Calendar of 1474: one reading (reader $R)" "Your whole task is written in one file" > "save-$m-r$k.out" 2>&1 ) || { echo "STOP: the report of month $m could not be saved: $(tail -2 "$O/save-$m-r$k.out")"; bad=1; continue; }
  n=$(grep -c '^`*day | [0-9][0-9] | [0-9]* | ' "$O/report-$m-r$k.md"); echo "month $m reader $R: $n lines"
done
[ "$bad" -eq 0 ] && echo "SAVED round $R" || { echo "NOT ALL SAVED"; exit 1; }
