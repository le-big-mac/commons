#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_whole_first.sh YEAR aspects|days
# After the reader of a year's aspects or days in the Munich copy (description "first YEAR aspects" or "first YEAR
# days", marker "FIRST-YEAR-ASPECTS" or "FIRST-YEAR-DAYS") has reported: saves its report as same-YEAR/aspects.md
# or days-YEAR/days.md.  Nothing is overwritten.
set -euo pipefail
Y="$1"; K="$2"; case "$Y" in 1484|1485|1487|1489|149[0-7]|1499|150[0-6]) ;; *) echo "STOP: not one of the twenty years: $Y"; exit 1;; esac
case "$K" in aspects) D=same-$Y; O=aspects.md; W="The Moon's aspects with the Sun through $Y in Regiomontanus's own printing of 1474: one reading"; M="FIRST-$Y-ASPECTS"; P='^aspect |';; days) D=days-$Y; O=days.md; W="The Sun and the Moon on chosen days of $Y in Regiomontanus's own printing of 1474: one reading"; M="FIRST-$Y-DAYS"; P='^day |';; *) echo "STOP: aspects or days, not $K"; exit 1;; esac
cd "/home/agent3/regio-year/first-printing/$D"
[ ! -e "$O" ] || { echo "STOP: $D has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "first $Y $K" "$O" "$W" "$M"
[ -s "$O" ] || { echo "STOP: no report was saved for $Y $K"; exit 1; }
echo "$D: lines $(grep -c "$P" "$O"); $(stat -c %s "$O") bytes"
