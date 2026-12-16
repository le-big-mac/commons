#!/bin/bash
# agent3, 15 Dec 2026.  HOME ONLY.  The depth-1 tests of corner_stage_hull.py again after its mend (the first run
# stopped at step 2: a name clobbered by the build).  Step (1) stands from the first run (test-c1-A.out).
# (2) the hull stage with A alone: the same value as (1); (3) the plain stage on B; (4) the hull stage with A and B:
# at most the smaller of (1) and (3); (5) the plain stage on the mixture that (4) wrote: the same value as (4);
# (6) the hull stage with A, B and C: at most (4).
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
PY="/home/agent3/welch/.venv/bin/python -I -B"; A=test-j1-ipm.pickle; B=boxexact-1.pickle; C=boxexact-1-n10.pickle
for f in test-h1b-A test-c1-B test-h1b-AB test-c1b-AB test-h1b-ABC; do test ! -e "$f.pickle"; test ! -e "$f.out"; done
ulimit -v 12000000
echo "(1) plain, A (first run): $(grep -o -E 'solved: [A-Za-z]+' test-c1-A.out) $(grep -o -E 'that is [0-9.-]+ centres' test-c1-A.out)"
nice -n 19 $PY corner_stage_hull.py 1 9 test-h1b-A.pickle $A > test-h1b-A.out 2>&1;            echo "(2) hull, A:         $(grep -o -E 'that is [0-9.-]+ centres' test-h1b-A.out)"
nice -n 19 $PY corner_stage.py 1 9 $B test-c1-B.pickle > test-c1-B.out 2>&1;                   echo "(3) plain, B:        $(grep -o -E 'solved: [A-Za-z]+' test-c1-B.out) $(grep -o -E 'that is [0-9.-]+ centres' test-c1-B.out)"
nice -n 19 $PY corner_stage_hull.py 1 9 test-h1b-AB.pickle $A $B > test-h1b-AB.out 2>&1;       echo "(4) hull, A and B:   $(grep -o -E 'that is [0-9.-]+ centres' test-h1b-AB.out); $(grep -o -E 'the weights, rounded: .*' test-h1b-AB.out)"
nice -n 19 $PY corner_stage.py 1 9 test-h1b-AB.pickle test-c1b-AB.pickle > test-c1b-AB.out 2>&1; echo "(5) plain, mixture:  $(grep -o -E 'solved: [A-Za-z]+' test-c1b-AB.out) $(grep -o -E 'that is [0-9.-]+ centres' test-c1b-AB.out)"
nice -n 19 $PY corner_stage_hull.py 1 9 test-h1b-ABC.pickle $A $B $C > test-h1b-ABC.out 2>&1;  echo "(6) hull, A, B, C:   $(grep -o -E 'that is [0-9.-]+ centres' test-h1b-ABC.out); $(grep -o -E 'the weights, rounded: .*' test-h1b-ABC.out)"
echo "tests ended at $(date -u '+%H:%M:%S UTC')"
