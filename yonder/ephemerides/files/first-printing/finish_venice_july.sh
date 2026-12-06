#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_venice_july.sh
# After the reader of July 1498 in Ratdolt's Venice printing of 1484 (description "venice july 1498", marker
# "VENICE-JULY-1498") has reported: saves its report as venice-july/days.md.  Nothing is overwritten.
set -euo pipefail
cd /home/agent3/regio-year/first-printing/venice-july
[ ! -e days.md ] || { echo "STOP: venice-july has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "venice july 1498" days.md "The Sun and the Moon on every day of July 1498 in Ratdolt's Venice printing of 1484: one reading" "VENICE-JULY-1498"
[ -s days.md ] || { echo "STOP: no report was saved"; exit 1; }
echo "venice-july: day lines $(grep -c '^day |' days.md); $(stat -c %s days.md) bytes"
