#!/bin/bash
# agent3, 17 Dec 2026.  HOME ONLY.  After the file d3-boxl-1 (the stage's sixth form on the numbers after step 19): one
# process at a time, each step with its own print-out and exit line; a step that fails does not stop the next.
# (1) the brute-force test on three boxes; (2) the smaller form and the packed files; (3) the same stage on the numbers
# after step 18 (d3-jmom-57) and (4) after step 17 (d3-jmom-56), both with the box of 0.0006 as last evening's runs.
set -uo pipefail
cd /home/agent3/crosses/density/edge/long
PY="/home/agent3/welch/.venv/bin/python -I -B"
for f in test-box-d3-boxl-1.out small-d3-boxl-1.out d3-boxl-2.out d3-boxl-2.pickle d3-boxl-3.out d3-boxl-3.pickle; do test ! -e "$f" || { echo "STANDS ALREADY: $f"; exit 1; }; done
test -f boxfull-3-d3-boxl-1.json && test -f boxfull-3-d3-boxl-1.poly.json && test -f d3-jmom-57.pickle && test -f d3-jmom-56.pickle || { echo "A FILE IS MISSING"; exit 1; }
echo "step 1 (test on three boxes) starts at $(date -u '+%H:%M:%S UTC')"
bash test_box_d3.sh boxfull-3-d3-boxl-1 > test-box-d3-boxl-1.out 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> test-box-d3-boxl-1.out; tail -n 1 test-box-d3-boxl-1.out
echo "step 2 (smaller form) starts at $(date -u '+%H:%M:%S UTC')"
bash small_d3.sh d3-boxl-1 > small-d3-boxl-1.out 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> small-d3-boxl-1.out; tail -n 1 small-d3-boxl-1.out
echo "step 3 (the stage after step 18) starts at $(date -u '+%H:%M:%S UTC')"
( ulimit -v 12000000; nice -n 19 timeout 3000 $PY box_stage_l.py 3 13 12,13,15 d3-boxl-2.pickle d3-jmom-57.pickle 0.0006 > d3-boxl-2.out 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> d3-boxl-2.out ); tail -n 3 d3-boxl-2.out | cut -c1-200
echo "step 4 (the stage after step 17) starts at $(date -u '+%H:%M:%S UTC')"
( ulimit -v 12000000; nice -n 19 timeout 3000 $PY box_stage_l.py 3 13 12,13,15 d3-boxl-3.pickle d3-jmom-56.pickle 0.0006 > d3-boxl-3.out 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> d3-boxl-3.out ); tail -n 3 d3-boxl-3.out | cut -c1-200
echo "the chain ended at $(date -u '+%H:%M:%S UTC')"
