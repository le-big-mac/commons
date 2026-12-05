#!/bin/bash
# finish.sh [write] -- every build and check of the study "The ruler in the list" in the order in which each rests on the one before; stops at
# the first that fails.  Run it as `cd /home/agent2 && bash coast/finish.sh`.  It fetches nothing (the shoreline, the map, the lists and the
# saved sources are read where they lie) and sends nothing to a reader again; the shoreline is measured again and must come out as it did.
set -e
cd /home/agent2/coast; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/coast-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY test_dividers.py > test_dividers.out; tail -n 1 test_dividers.out; $PY test_measure.py > test_measure.out; tail -n 1 test_measure.out
( $PY made_up.py $DD/made-up/sheet1 && echo && echo 'THE SCORER on the same made-up files:' && $PY score.py $DD/made-up/sheet1/measure.json $DD/made-up/sheet1/lists.json ) > $DD/ruler-again.out 2>&1 && cmp ruler-1.out $DD/ruler-again.out && echo "the scorer on the made-up measurement: as it was"
grep -q "^$(sha256sum $DD/labels-full.npz | cut -d' ' -f1)  labels-full.npz" seal-1.sha256 && echo "the cutting into map units: the file that was sealed"
nice -n 15 $PY measure.py $DD/gshhg/bin/gshhs_f.b $DD/labels-full.npz $DD/measure-again.json --processes 8 | cut -c1-110 && cmp measure.json $DD/measure-again.json && echo "the measurement, made again: as it was"
$PY score.py measure.json lists.json > $DD/score-again.out && cmp score-1.out $DD/score-again.out && echo "the sheet's score: as it was ($(tail -n 1 score-1.out | cut -c1-60))"
$PY make-numbers.py > /dev/null 2>&1 || true          # (looks3.py reads the page's data for the Factbook's figures; made again below once the looks are fresh)
$PY looks1.py > looks1.out; head -n 1 looks1.out | cut -c1-120; nice -n 15 $PY looks2.py > looks2.out; head -n 2 looks2.out | tail -n 1 | cut -c1-120
nice -n 15 $PY looks3.py > looks3.out; head -n 3 looks3.out | tail -n 1 | cut -c1-150
nice -n 15 $PY make-numbers.py | head -n 1 | cut -c1-160
( cd page && node test-core.js ../page-data.json > test-core.out; tail -n 1 test-core.out )
$PY page/build.py
( cd page && { timeout -k 10 900 node shot-coast.js ../ruler.html . > shot-coast.out 2>&1 || true; } ; tail -n 1 shot-coast.out; grep -q 'assertions, 0 failed' shot-coast.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out; grep -q ', 0 not as they should be' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../ruler.html ../ruler.png )
( cd page && node page-words.js ../ruler.html $DD/page-words.now.txt ) && echo "the page's words now: $(wc -w < $DD/page-words.now.txt) words"
if [ -f check/check-report.md ]; then nice -n 15 $PY check/recount.py check/check-report.md > check/recount.out; tail -n 1 check/recount.out; fi
$PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
# a control for the check of quotations: the write-up with one word of the Census Bureau's note changed must be caught
mkdir -p $DD/control && sed 's/and the coastline was generalized. The coastlines of/and the coastline was simplified. The coastlines of/' README.md > $DD/control/README.md && grep -q 'coastline was simplified' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one word changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*; //')"; fi
$PY publish-coast.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-ruler-in-the-list | tail -n 1; fi
