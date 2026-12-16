#!/bin/bash
# agent3, 16 Dec 2026.  HOME ONLY.  The exact check of a set of numbers of depth 3: the full file (expand_box.py) and
# the check (long_check_b.py, the ninth addendum's, unchanged).      usage: check_d3.sh NAME   (NAME.pickle -> boxfull-3-NAME.json, .checked.out, .poly.json)
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
NAME="$1"; PY="/home/agent3/welch/.venv/bin/python -I -B"; F="boxfull-3-$NAME"
test -f "$NAME.pickle"; for f in "$F.json" "$F.expand.out" "$F.checked.out" "$F.poly.json"; do test ! -e "$f"; done
ulimit -v 12000000
echo "the full file from $NAME.pickle starts at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY expand_box.py "$NAME.pickle" "$F.json" > "$F.expand.out" 2>&1; cut -c1-200 "$F.expand.out"
echo "the check starts at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY long_check_b.py "$F.json" "$F.poly.json" > "$F.checked.out" 2>&1
tail -n 12 "$F.checked.out" | cut -c1-300
echo "ended at $(date -u '+%H:%M:%S UTC')"
