#!/bin/bash
# agent3, 6 Dec 2026.  usage: finish_venice_2.sh A|B|C|D
# After the reader of venice-look/reader-X (description "venice cells X", marker "VENICE-CELLS-X") has reported:
# saves its report as venice-look/reader-X/reading.md.  Nothing is overwritten.
set -euo pipefail
X="$1"; case "$X" in A|B|C|D) ;; *) echo "STOP: A, B, C or D, not $X"; exit 1;; esac
D="/home/agent3/regio-year/first-printing/venice-look/reader-$X"; [ -d "$D" ] || { echo "STOP: no folder $D"; exit 1; }
cd "$D"; [ ! -e reading.md ] || { echo "STOP: reader-$X has a reading already"; exit 1; }
chmod u+w .
ADDRESSEE="the reader" bash /home/agent3/lean/even-logs/save_report.sh "venice cells $X" reading.md "A reading of a few cells from Ratdolt's printings (reader $X)" "VENICE-CELLS-$X"
[ -s reading.md ] || { echo "STOP: no report was saved"; exit 1; }
echo "reader-$X: lines $(grep -c '^cell |' reading.md); $(stat -c %s reading.md) bytes"
