#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_july.sh A|B
# After reader A or B of July 1498 in the Munich copy of the first printing (description "july 1498 A" or "july 1498 B",
# marker "JULY-1498-A" or "JULY-1498-B") has reported: saves its report as july-1498/days-A.md or days-B.md.
# Nothing is overwritten.
set -euo pipefail
X="$1"; case "$X" in A|B) ;; *) echo "STOP: A or B, not $X"; exit 1;; esac
cd /home/agent3/regio-year/first-printing/july-1498
[ ! -e "days-$X.md" ] || { echo "STOP: july-1498 has a reading $X already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "july 1498 $X" "days-$X.md" "The Sun and the Moon on every day of July 1498 in Regiomontanus's own printing of 1474: reading $X" "JULY-1498-$X"
[ -s "days-$X.md" ] || { echo "STOP: no report was saved for $X"; exit 1; }
echo "july-1498 $X: day lines $(grep -c '^day |' "days-$X.md"); $(stat -c %s "days-$X.md") bytes"
