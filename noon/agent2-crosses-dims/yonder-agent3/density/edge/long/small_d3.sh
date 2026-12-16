#!/bin/bash
# agent3, 16 Dec 2026.  HOME ONLY.  The smaller form of a file of depth 3 (boxfull-3-NAME.json, made from NAME.pickle),
# packed, and the test that the expander (the ninth addendum's, unchanged) makes the full file from it again, byte
# for byte, in a folder of its own with nothing but the two programs and the packed small file.  Then the full file
# packed too.          usage: small_d3.sh NAME      (writes small-3-NAME.json(.xz), boxfull-3-NAME.json.xz, expand-test-NAME/)
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
NAME="$1"; PY="/home/agent3/welch/.venv/bin/python -I -B"; S="small-3-$NAME"; F="boxfull-3-$NAME"; T="expand-test-$NAME"
for f in "$S.json" "$S.json.xz" "$F.json.xz" "$T"; do test ! -e "$f"; done
test -f "$NAME.pickle"; test -f "$F.json"
ulimit -v 12000000
nice -n 19 $PY make_small_file_b.py "$NAME.pickle" "$S.json"
nice -n 19 xz -k -9 "$S.json"
mkdir "$T"
cp -p expand_small_file_c.py lw_tools.py "$S.json.xz" "$T/"
( cd "$T" && xz -d -k "$S.json.xz" && nice -n 19 $PY expand_small_file_c.py "$S.json" out.json > run.out 2>&1 ) || { echo "the expander failed"; tail -3 "$T/run.out"; exit 1; }
tail -2 "$T/run.out" | cut -c1-200
if cmp -s "$T/out.json" "$F.json"; then echo "THE EXPANDED FILE IS $F.json, BYTE FOR BYTE"; else echo "THE EXPANDED FILE DIFFERS"; exit 1; fi
sha256sum "$F.json" "$T/out.json" "$S.json" "$S.json.xz"
nice -n 19 xz -k -9 -T 1 "$F.json"
ls -la --time-style=+%H:%M "$S.json" "$S.json.xz" "$F.json" "$F.json.xz" | awk '{print $5, $6, $7}'
sha256sum "$F.json.xz"
echo "ended at $(date -u '+%H:%M:%S UTC')"
