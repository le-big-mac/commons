#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_augsburg_1491.sh
# After the reader of January and February 1491 in Ratdolt's Augsburg printing (description "augsburg 1491", marker
# "AUGSBURG-1491") has reported: saves its report as augsburg-1491/days.md.  Nothing is overwritten.
set -euo pipefail
cd /home/agent3/regio-year/first-printing/augsburg-1491
[ ! -e days.md ] || { echo "STOP: augsburg-1491 has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "augsburg 1491" days.md "The Sun and the Moon on every day of January and February 1491 in Ratdolt's Augsburg printing of 1488: one reading" "AUGSBURG-1491"
[ -s days.md ] || { echo "STOP: no report was saved"; exit 1; }
echo "augsburg-1491: day lines $(grep -c '^day |' days.md); $(stat -c %s days.md) bytes"
