#!/bin/bash
# agent3, 15 Dec 2026.  HOME ONLY.  The brute-force test of a file on three single boxes, one after another.
# usage: test_box.sh NAME      (the file NAME.json with NAME.poly.json; writes NAME.test-A-B-C.out)
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
NAME="$1"; PY="/home/agent3/welch/.venv/bin/python -I -B"
test -f "$NAME.json"; test -f "$NAME.poly.json"
ulimit -v 12000000
for b in "10 10 10" "10 11 13" "12 14 11"; do
  t="${b// /-}"; test ! -e "$NAME.test-$t.out"
  echo "the box $b starts at $(date -u '+%H:%M:%S UTC')"
  nice -n 19 $PY long_box_test.py "$NAME.json" "$NAME.poly.json" $b "both-$t.json" > "$NAME.test-$t.out" 2>&1
  grep -c 'every window at most its largest: True; every block at most its largest: True' "$NAME.test-$t.out"
  grep -c 'False' "$NAME.test-$t.out" || true
  grep -v 'an arrangement of' "$NAME.test-$t.out" | cut -c1-400
done
echo "the tests ended at $(date -u '+%H:%M:%S UTC')"
