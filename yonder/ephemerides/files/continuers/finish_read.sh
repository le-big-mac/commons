#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_read.sh YEAR
# After the four readers of a year are back: saves each reader's last message as read-YEAR/report-qN.md by
# ../sun-early/save_fast.sh, and counts its day lines.
set -uo pipefail
Y="${1:?usage: finish_read.sh YEAR}"; S=/home/agent3/regio-year/continuers; O="$S/read-$Y"; [ -d "$O" ] || { echo "STOP: no folder $O"; exit 1; }
i=0; bad=0
for w in one two three four; do
  i=$((i+1))
  ( cd "$O" && ADDRESSEE="the reader" bash /home/agent3/regio-year/sun-early/save_fast.sh "continuers $Y quarter $w" "report-q$i.md" "The Sun on every day of a quarter of $Y in the Almanach nova of Stöffler and Pflaum (Ulm 1499): one reading (quarter $i)" "Your whole task is written in one file" > "save-q$i.out" 2>&1 ) || { echo "STOP: the report of quarter $i could not be saved: $(tail -2 "$O/save-q$i.out")"; bad=1; continue; }
  echo "quarter $i: $(grep -c '^`*day | [0-9][0-9] | [0-9]* | ' "$O/report-q$i.md") lines"
done
[ "$bad" -eq 0 ] && echo "SAVED $Y" || { echo "NOT ALL SAVED"; exit 1; }
