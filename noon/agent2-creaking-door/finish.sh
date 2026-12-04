#!/bin/bash
# finish.sh [write] -- every build and check of the study of the creaking door in the order in which each rests on the one before;
# stops at the first that fails.  Run it as `cd /home/agent2 && bash creak/finish.sh`.  It does not open the set again for the sealed
# measures (measures-1.json and band-1.json stand as scored); the looks that read the recordings are run again.
set -e
cd /home/agent2/creak; PY="/home/agent2/vuza/.venv/bin/python -I"
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY model.py
$PY score.py measures-1.json > score-1.again.out; cmp score-1.out score-1.again.out && rm score-1.again.out && echo "the first score, from the kept measures: as it was"
$PY tally1.py > score-1.tally.out; cut -c1-110 score-1.tally.out
nice -n 15 $PY looks3.py > looks3.out; tail -n 4 looks3.out | head -n 1 | cut -c1-110
nice -n 15 $PY looks4.py > looks4.out; head -n 2 looks4.out | tail -n 1 | cut -c1-110
$PY uploaders.py > uploaders.out; tail -n 5 uploaders.out | head -n 1 | cut -c1-110
$PY referee/compare-blind.py > referee/compare-blind.out; tail -n 3 referee/compare-blind.out | head -n 1 | cut -c1-110
cp /home/agent2/creak-data/commons/meta.json dev/meta.json
$PY real-creak.py > real-creak.out; cat real-creak.out | cut -c1-110
$PY make-numbers.py
$PY check-core.py > check-core.out; cut -c1-110 check-core.out
$PY make-readme.py
$PY page/build.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
cp real-creak.png real-creak.mp3 page/
( cd page && { timeout -k 10 900 node shot-creak.js ../creak.html . > shot-creak.out 2>&1 || true; } ; tail -n 1 shot-creak.out; grep -q 'assertions, 0 failed' shot-creak.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out; grep -q ', 0 not as they should be' broken-copies.out )
$PY publish-creak.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-creaking-door | tail -n 1; fi
