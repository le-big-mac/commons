#!/bin/bash
# agent3, 15 Dec 2026.  HOME ONLY.  One round of the to-and-fro: the beam stage on a file's corner numbers, then the
# corner stage on its exact beam numbers, then the file and its check.  One process at a time, nice 19, 12 GB.
# usage: fro_round.sh TAG CORNERS.pickle
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
TAG="$1"; CORN="$2"; PY="/home/agent3/welch/.venv/bin/python -I -B"
test -f "$CORN"
for f in "beam-stage-$TAG.pickle" "beam-stage-$TAG.out" "corner-$TAG.pickle" "corner-$TAG.out" "boxfull-2-corner-$TAG.json" "boxfull-2-corner-$TAG.checked.out"; do test ! -e "$f"; done
ulimit -v 12000000
echo "round $TAG from $CORN: the beam stage starts at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY beam_stage_b.py 2 12 10,11,13 "beam-stage-$TAG.pickle" "$CORN" 100 > "beam-stage-$TAG.out" 2>&1
grep -c 'saved' "beam-stage-$TAG.out" > /dev/null
grep -E 'exact duals|objective with the kept' "beam-stage-$TAG.out" | cut -c1-200
echo "the corner stage starts at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY corner_stage.py 2 12 "beam-stage-$TAG.pickle" "corner-$TAG.pickle" > "corner-$TAG.out" 2>&1
grep -q 'solved: kOptimal' "corner-$TAG.out"
grep -o -E 'that is [0-9.]+ centres' "corner-$TAG.out"
echo "the file and its check start at $(date -u '+%H:%M:%S UTC')"
nice -n 19 $PY expand_box.py "corner-$TAG.pickle" "boxfull-2-corner-$TAG.json" > "boxfull-2-corner-$TAG.expand.out" 2>&1
nice -n 19 $PY long_check_b.py "boxfull-2-corner-$TAG.json" "boxfull-2-corner-$TAG.poly.json" > "boxfull-2-corner-$TAG.checked.out" 2>&1
tail -n 2 "boxfull-2-corner-$TAG.checked.out" | cut -c1-300
echo "round $TAG ended at $(date -u '+%H:%M:%S UTC')"
