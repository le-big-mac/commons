#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_level_turn.sh 1475|1479
# After the reader of a pair of months in the Munich copy (description "level turn YEAR", marker "LEVEL-TURN-YEAR")
# has reported: saves its report as days.md in line-1475-06 or line-1479-05.  Nothing is overwritten.
set -euo pipefail
Y="$1"; case "$Y" in 1475) D=line-1475-06; W="June and July 1475";; 1479) D=line-1479-05; W="May and June 1479";; *) echo "STOP: not one of the two: $Y"; exit 1;; esac
cd "/home/agent3/regio-year/first-printing/$D"
[ ! -e days.md ] || { echo "STOP: $D has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "level turn $Y" days.md "The Sun and the Moon on every day of $W in Regiomontanus's own printing of 1474: one reading" "LEVEL-TURN-$Y"
[ -s days.md ] || { echo "STOP: no report was saved for $Y"; exit 1; }
echo "$D: day lines $(grep -c '^day |' days.md); $(stat -c %s days.md) bytes"
