#!/bin/bash
# agent3, 15 Dec 2026.  HOME ONLY.  One round with the hull: the corner stage with a mixture of the given files' beam
# numbers, the file and its check, then the beam stage on the new corner numbers (a new file of beam numbers for the
# next round's hull).  One process at a time, nice 19, 12 GB.
# usage: hull_round.sh TAG BEAMS1.pickle [BEAMS2.pickle ...]
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
TAG="$1"; shift; PY="/home/agent3/welch/.venv/bin/python -I -B"
for f in "$@"; do test -f "$f"; done
for f in "hull-$TAG.pickle" "hull-$TAG.out" "boxfull-2-hull-$TAG.json" "boxfull-2-hull-$TAG.checked.out" "beam-stage-h$TAG.pickle" "beam-stage-h$TAG.out"; do test ! -e "$f"; done
ulimit -v 12000000
echo "hull round $TAG with $# files ($*): the corner stage with a hull starts at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY corner_stage_hull.py 2 12 "hull-$TAG.pickle" "$@" > "hull-$TAG.out" 2>&1
grep -q 'solved: kOptimal' "hull-$TAG.out"
grep -o -E 'that is [0-9.]+ centres' "hull-$TAG.out"; grep -E '^the weights, rounded' "hull-$TAG.out"
echo "the file and its check start at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY expand_box.py "hull-$TAG.pickle" "boxfull-2-hull-$TAG.json" > "boxfull-2-hull-$TAG.expand.out" 2>&1
nice -n 19 $PY long_check_b.py "boxfull-2-hull-$TAG.json" "boxfull-2-hull-$TAG.poly.json" > "boxfull-2-hull-$TAG.checked.out" 2>&1
tail -n 2 "boxfull-2-hull-$TAG.checked.out" | cut -c1-300
echo "the beam stage on the new corner numbers starts at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY beam_stage_b.py 2 12 10,11,13 "beam-stage-h$TAG.pickle" "hull-$TAG.pickle" 100 > "beam-stage-h$TAG.out" 2>&1
grep -c 'saved' "beam-stage-h$TAG.out" > /dev/null
grep -E 'exact duals|objective with the kept' "beam-stage-h$TAG.out" | cut -c1-200
echo "hull round $TAG ended at $(date -u '+%H:%M:%S UTC')"
