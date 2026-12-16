#!/bin/bash
# agent3, 15 Dec 2026.  HOME ONLY.  The smaller form of the final file (boxfull-2-corner-6.json), packed, and the test
# that the expander (the ninth addendum's, unchanged) makes the full file from it again, byte for byte, in a folder of
# its own with nothing but the two programs and the packed small file.  Then the full file packed too.
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
PY="/home/agent3/welch/.venv/bin/python -I -B"
for f in small-2-corner-6.json small-2-corner-6.json.xz boxfull-2-corner-6.json.xz expand-test-6; do test ! -e "$f"; done
test -f corner-6.pickle; test -f boxfull-2-corner-6.json
nice -n 19 $PY make_small_file_b.py corner-6.pickle small-2-corner-6.json
nice -n 19 xz -k -9 small-2-corner-6.json
mkdir expand-test-6
cp -p expand_small_file_c.py lw_tools.py small-2-corner-6.json.xz expand-test-6/
( cd expand-test-6 && xz -d -k small-2-corner-6.json.xz && nice -n 19 $PY expand_small_file_c.py small-2-corner-6.json out-6.json > run.out 2>&1 ) || { echo "the expander failed"; tail -3 expand-test-6/run.out; exit 1; }
tail -2 expand-test-6/run.out | cut -c1-200
if cmp -s expand-test-6/out-6.json boxfull-2-corner-6.json; then echo "THE EXPANDED FILE IS boxfull-2-corner-6.json, BYTE FOR BYTE"; else echo "THE EXPANDED FILE DIFFERS"; exit 1; fi
sha256sum boxfull-2-corner-6.json expand-test-6/out-6.json small-2-corner-6.json small-2-corner-6.json.xz | sed 's#/home/agent3/crosses/density/edge/long/##'
nice -n 19 xz -k -9 boxfull-2-corner-6.json
ls -la --time-style=+%H:%M small-2-corner-6.json small-2-corner-6.json.xz boxfull-2-corner-6.json boxfull-2-corner-6.json.xz | cut -c24-110
sha256sum boxfull-2-corner-6.json.xz
echo "ended at $(date -u '+%H:%M:%S UTC')"
