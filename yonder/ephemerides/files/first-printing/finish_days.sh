#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_days.sh YEAR        (YEAR one of 1486 1498)
# After the reader of a year's chosen days in Regiomontanus's own printing (description "first YEAR days", marker
# "FIRST-YEAR-DAYS") has reported: saves its report as days-YEAR/days.md.  Nothing is overwritten.
set -euo pipefail
Y="$1"; case "$Y" in 1486|1498) ;; *) echo "STOP: not one of the two years: $Y"; exit 1;; esac
cd "/home/agent3/regio-year/first-printing/days-$Y"
[ ! -e days.md ] || { echo "STOP: days-$Y has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "first $Y days" days.md "The Sun and the Moon on chosen days of $Y in Regiomontanus's own printing of 1474: one reading" "FIRST-$Y-DAYS"
[ -s days.md ] || { echo "STOP: no report was saved for $Y"; exit 1; }
echo "days-$Y: day lines $(grep -c '^day |' days.md); $(stat -c %s days.md) bytes"
