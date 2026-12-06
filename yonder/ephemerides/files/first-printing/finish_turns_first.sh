#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_turns_first.sh 1485|1493|1491
# After the reader of a pair of months in the Munich copy (description "turns first YEAR", marker
# "TURNS-FIRST-YEAR") has reported: saves its report as days.md in line-1485-10, line-1493-01 or line-1491-04.
set -euo pipefail
Y="$1"; case "$Y" in 1485) D=line-1485-10; W="October and November 1485";; 1493) D=line-1493-01; W="January and February 1493";; 1491) D=line-1491-04; W="April and May 1491";; *) echo "STOP: not one of the three: $Y"; exit 1;; esac
cd "/home/agent3/regio-year/first-printing/$D"
[ ! -e days.md ] || { echo "STOP: $D has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "turns first $Y" days.md "The Sun and the Moon on every day of $W in Regiomontanus's own printing of 1474: one reading" "TURNS-FIRST-$Y"
[ -s days.md ] || { echo "STOP: no report was saved for $Y"; exit 1; }
echo "$D: day lines $(grep -c '^day |' days.md); $(stat -c %s days.md) bytes"
