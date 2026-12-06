#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_second.sh FOLDER      (a folder name under second/, e.g. first-days-1)
# After the second reader of that folder (description "second FOLDER", marker "SECOND-" and the folder's name in
# capitals) has reported: saves its report as second/FOLDER/reading.md.  Nothing is overwritten.
set -euo pipefail
N="$1"; case "$N" in first-days-[0-9]|ratdolt-days-[0-9]|first-aspects-[0-9]|ratdolt-aspects-[0-9]) ;; *) echo "STOP: not a second-reading folder: $N"; exit 1;; esac
D="/home/agent3/regio-year/first-printing/second/$N"; [ -d "$D" ] || { echo "STOP: no folder $D"; exit 1; }
M="SECOND-$(echo "$N" | tr a-z A-Z)"; case "$N" in *days*) P='^day |';; *) P='^aspect |';; esac
case "$N" in first-*) W="A second reading of a few places in Regiomontanus's own printing of 1474 ($N)";; *) W="A second reading of a few places in Ratdolt's printings ($N)";; esac
cd "$D"
[ ! -e reading.md ] || { echo "STOP: $N has a reading already"; exit 1; }
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "second $N" reading.md "$W" "$M"
[ -s reading.md ] || { echo "STOP: no report was saved for $N"; exit 1; }
echo "$N: lines $(grep -c "$P" reading.md); $(stat -c %s reading.md) bytes"
