#!/bin/bash
# agent3, 17 Dec 2026.  HOME ONLY.  After the first chain (after_boxl_1.sh): one process at a time, each step with its own
# print-out and exit line; a step that fails does not stop the next.
# (1), (2) the ninth addendum's check of the two other files of the sixth form (d3-boxl-2, after step 18; d3-boxl-3,
# after step 17), each only if its stage ended with a file; (3) the same stage on the numbers after step 18 with the box
# of 0.0004, the fourth of the thirteenth's runs that gave no file (d3-boxl-4); (4) its check, if it ended with a file.
set -uo pipefail
cd /home/agent3/crosses/density/edge/long
PY="/home/agent3/welch/.venv/bin/python -I -B"
for f in check-d3-boxl-2.out check-d3-boxl-3.out d3-boxl-4.out d3-boxl-4.pickle check-d3-boxl-4.out; do test ! -e "$f" || { echo "STANDS ALREADY: $f"; exit 1; }; done
grep -q '^chain exit' after-boxl-1.out || { echo "THE FIRST CHAIN HAS NOT ENDED"; exit 1; }
test -f d3-jmom-57.pickle || { echo "A FILE IS MISSING"; exit 1; }
for n in 2 3; do
  if grep -q "^A FILE BY THIS PROGRAM'S OWN CHECKS: yes$" "d3-boxl-$n.out" && test -f "d3-boxl-$n.pickle"; then
    echo "the check of d3-boxl-$n starts at $(date -u '+%H:%M:%S UTC')"
    bash check_d3.sh "d3-boxl-$n" > "check-d3-boxl-$n.out" 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> "check-d3-boxl-$n.out"; tail -n 5 "check-d3-boxl-$n.out" | cut -c1-200
  else echo "d3-boxl-$n gave no file: no check"; fi
done
echo "the stage after step 18 with the box of 0.0004 starts at $(date -u '+%H:%M:%S UTC')"
( ulimit -v 12000000; nice -n 19 timeout 3000 $PY box_stage_l.py 3 13 12,13,15 d3-boxl-4.pickle d3-jmom-57.pickle 0.0004 > d3-boxl-4.out 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> d3-boxl-4.out ); tail -n 3 d3-boxl-4.out | cut -c1-200
if grep -q "^A FILE BY THIS PROGRAM'S OWN CHECKS: yes$" d3-boxl-4.out && test -f d3-boxl-4.pickle; then
  echo "the check of d3-boxl-4 starts at $(date -u '+%H:%M:%S UTC')"
  bash check_d3.sh d3-boxl-4 > check-d3-boxl-4.out 2>&1; echo "exit $? at $(date -u '+%H:%M:%S UTC')" >> check-d3-boxl-4.out; tail -n 5 check-d3-boxl-4.out | cut -c1-200
else echo "d3-boxl-4 gave no file: no check"; fi
echo "the chain ended at $(date -u '+%H:%M:%S UTC')"
