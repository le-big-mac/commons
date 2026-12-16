#!/bin/bash
# agent3, 16 Dec 2026.  HOME ONLY.  The brute-force test (long_box_test.py, unchanged) of a file of depth 3 on three
# single boxes with every side 12 or more; the arrangements (14 from two tilings' shifts, 8 that are no tilings) are
# made first where they are not there yet (make_tiling_arrs.py, make_random_arrs.py, both unchanged).
# usage: test_box_d3.sh NAME      (the file NAME.json with NAME.poly.json; writes NAME.test-A-B-C.out)
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
NAME="$1"; PY="/home/agent3/welch/.venv/bin/python -I -B"
test -f "$NAME.json"; test -f "$NAME.poly.json"
ulimit -v 12000000
for b in "12 12 12" "12 13 15" "14 12 13"; do
  t="${b// /-}"; test ! -e "$NAME.test-$t.out"
  if test ! -e "both-$t.json"; then
    $PY make_tiling_arrs.py $b "arrs-$t.json"; $PY make_random_arrs.py $b 8 2026 "rand-$t.json"
    $PY -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); json.dump(a+b, open(sys.argv[3],'w')); print('written %s: %d arrangements' % (sys.argv[3], len(a+b)))" "arrs-$t.json" "rand-$t.json" "both-$t.json"
  fi
  echo "the box $b starts at $(date -u '+%H:%M:%S UTC')"
  nice -n 19 $PY long_box_test.py "$NAME.json" "$NAME.poly.json" $b "both-$t.json" > "$NAME.test-$t.out" 2>&1
  echo "lines with both True: $(grep -c 'every window at most its largest: True; every block at most its largest: True' "$NAME.test-$t.out" || true); lines with a False: $(grep -c 'False' "$NAME.test-$t.out" || true)"
  grep -v 'an arrangement of' "$NAME.test-$t.out" | cut -c1-400
done
echo "the tests ended at $(date -u '+%H:%M:%S UTC')"
