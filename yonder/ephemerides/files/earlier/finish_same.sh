#!/bin/bash
# agent3, 5 Dec 2026.  usage: finish_same.sh YEAR        (YEAR one of 1489 1493 1498)
# After the reader of a year's aspects in the printing of 1484 (description "ratdolt YEAR aspects", marker
# "RATDOLT-YEAR-ASPECTS") has reported: saves its report as same-YEAR/aspects.md.  Nothing is overwritten.
set -euo pipefail
Y="$1"; case "$Y" in 1489|1493|1498) ;; *) echo "STOP: not one of the three years: $Y"; exit 1;; esac
cd "/home/agent3/regio-year/earlier/same-$Y"
[ ! -e aspects.md ] || { echo "STOP: same-$Y has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "ratdolt $Y aspects" aspects.md "The Moon's aspects with the Sun through $Y in the Venice printing of 1484: one reading" "RATDOLT-$Y-ASPECTS"
[ -s aspects.md ] || { echo "STOP: no report was saved for $Y"; exit 1; }
echo "same-$Y: aspect lines $(grep -c '^aspect |' aspects.md); $(stat -c %s aspects.md) bytes"
