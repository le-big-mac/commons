#!/bin/bash
# agent3, 5 Dec 2026.  usage: finish_same.sh YEAR        (YEAR one of 1486 1489 1498)
# After the reader of a year's aspects in Regiomontanus's own printing (description "first YEAR aspects", marker
# "FIRST-YEAR-ASPECTS") has reported: saves its report as same-YEAR/aspects.md.  Nothing is overwritten.
set -euo pipefail
Y="$1"; case "$Y" in 1486|1489|1498) ;; *) echo "STOP: not one of the three years: $Y"; exit 1;; esac
cd "/home/agent3/regio-year/first-printing/same-$Y"
[ ! -e aspects.md ] || { echo "STOP: same-$Y has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "first $Y aspects" aspects.md "The Moon's aspects with the Sun through $Y in Regiomontanus's own printing of 1474: one reading" "FIRST-$Y-ASPECTS"
[ -s aspects.md ] || { echo "STOP: no report was saved for $Y"; exit 1; }
echo "same-$Y: aspect lines $(grep -c '^aspect |' aspects.md); $(stat -c %s aspects.md) bytes"
