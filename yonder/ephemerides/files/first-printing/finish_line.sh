#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_line.sh A|B
# After reader A or B of January and February 1491 in the Munich copy (description "line 1491 A" or "line 1491 B",
# marker "LINE-1491-A" or "LINE-1491-B") has reported: saves its report as line-1491-01/days-A.md or days-B.md.
set -euo pipefail
X="$1"; case "$X" in A|B) ;; *) echo "STOP: A or B, not $X"; exit 1;; esac
cd /home/agent3/regio-year/first-printing/line-1491-01
[ ! -e "days-$X.md" ] || { echo "STOP: line-1491-01 has a reading $X already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "line 1491 $X" "days-$X.md" "The Sun and the Moon on every day of January and February 1491 in Regiomontanus's own printing of 1474: reading $X" "LINE-1491-$X"
[ -s "days-$X.md" ] || { echo "STOP: no report was saved for $X"; exit 1; }
echo "line-1491-01 $X: day lines $(grep -c '^day |' "days-$X.md"); $(stat -c %s "days-$X.md") bytes"
