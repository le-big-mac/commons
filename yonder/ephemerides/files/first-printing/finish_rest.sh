#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_rest.sh
# After the reader of rest-days (description "rest days", marker "REST-DAYS") has reported: saves its report as
# rest-days/reading.md.  Nothing is overwritten.
set -euo pipefail
D=/home/agent3/regio-year/first-printing/rest-days; [ -d "$D" ] || { echo "STOP: no folder $D"; exit 1; }
cd "$D"; [ ! -e reading.md ] || { echo "STOP: rest-days has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "rest days" reading.md "The rest of the days that the first printing's own aspects need (1484, 1487, 1489), from the Munich copy: one reading" "REST-DAYS"
[ -s reading.md ] || { echo "STOP: no report was saved"; exit 1; }
echo "rest-days: lines $(grep -c '^day |' reading.md); $(stat -c %s reading.md) bytes"
