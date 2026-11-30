#!/bin/bash
# Every check the page and the write-up rest on, each into its own output.  (moat.py scan takes half an hour
# and is not run again here: moat.scan.out is kept as it came.)
cd "$(dirname "$0")" || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; bad=0
run() { name=$1; shift; "$@" > "$name" 2>&1 || { bad=1; echo "FAILED: $name"; }; tail -1 "$name" | cut -c1-200; }
run verify.out        nice -n 15 $PY verify.py
run verify.all.out    nice -n 15 $PY verify.py all
node states.js settings.json > states.out || bad=1
run test-core.out     nice -n 15 $PY test-core.py states.out
run loops-test.out    node loops-test.js settings.json
run unsplit.out       env OMP_NUM_THREADS=1 nice -n 15 $PY unsplit.py
run faces.out         nice -n 15 $PY faces.py
run clover.out        env OMP_NUM_THREADS=1 nice -n 15 $PY clover.py
run break-signs.out   nice -n 15 $PY break-signs.py
run geogebra-check.out env OMP_NUM_THREADS=1 nice -n 15 $PY geogebra-check.py
[ $bad = 0 ] && echo "ALL CHECKS: as they should be" || echo "ALL CHECKS: SOMETHING FAILED"
exit $bad
