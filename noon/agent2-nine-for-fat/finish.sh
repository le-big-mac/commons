#!/bin/bash
# finish.sh [write] -- every build and check of the study "Nine for fat" in the order in which each rests on the one before; stops at the
# first that fails.  Run it as `cd /home/agent2 && bash atwater/finish.sh`.  It fetches nothing (the two files and the saved sources are read
# where they lie) and sends nothing to a reader again; the sheet's score is run again and must come out as it did.
set -e
cd /home/agent2/atwater; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/atwater-data; T="$DD/fdc/csv/FoodData_Central_sr_legacy_food_csv_2018-04"
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY made_up.py $DD/made-up-again > $DD/ruler-again.out && $PY score.py $DD/made-up-again --only 1,2,3,4,13,14,15,16,17 >> $DD/ruler-again.out && cmp ruler-1.out $DD/ruler-again.out && echo "the scorer on the made-up table: as it was"
$PY score.py "$T" > $DD/score-again.out && cmp score-1.out $DD/score-again.out && echo "the sheet's score on the table: as it was ($(tail -n 1 score-1.out | cut -c1-60))"
$PY looks1.py "$T" > looks1.out; $PY looks2.py "$T" > looks2.out; head -n 2 looks1.out | tail -n 1 | cut -c1-140
$PY looks3.py "$T" > looks3.out; head -n 2 looks3.out | tail -n 1 | cut -c1-140
$PY made_up2.py $DD/made-up2-again > $DD/ruler2-again.out && $PY score2.py $DD/made-up2-again >> $DD/ruler2-again.out && cmp ruler-2.out $DD/ruler2-again.out && echo "the second scorer on its made-up file: as it was"
nice -n 15 $PY score2.py $DD/bfpd/csv --looks > $DD/score2-again.out && cmp score-2.out $DD/score2-again.out && echo "the second sheet's score on the labels: as it was ($(grep -a "^SCORE" score-2.out | cut -c1-60))"
nice -n 15 $PY looks4.py $DD/bfpd/csv > looks4.out; head -n 2 looks4.out | tail -n 1 | cut -c1-140
nice -n 15 $PY looks5.py $DD/bfpd/csv > looks5.out; tail -n 1 looks5.out | cut -c1-140
nice -n 15 $PY looks6.py $DD/bfpd/csv > looks6.out; head -n 3 looks6.out | tail -n 1 | cut -c1-140
$PY make-numbers.py "$T" | head -n 2 | cut -c1-200
( cd page && node test-core.js ../page-data.json > test-core.out; tail -n 1 test-core.out )
$PY page/build.py
( cd page && { timeout -k 10 900 node shot-atwater.js ../nine.html . > shot-atwater.out 2>&1 || true; } ; tail -n 1 shot-atwater.out; grep -q 'assertions, 0 failed' shot-atwater.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out; grep -q ', 0 not as they should be' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../nine.html ../nine.png )
( cd page && node page-words.js ../nine.html $DD/page-words.now.txt ) && echo "the page's words now: $(wc -w < $DD/page-words.now.txt) words"
if [ -f check/check-report.md ]; then $PY check/recount.py check/check-report.md > check/recount.out; tail -n 1 check/recount.out; fi
if [ -f check/second-look-report.md ]; then $PY check/recount2.py check/second-look-report.md > check/recount2.out; tail -n 1 check/recount2.out; fi
$PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
# a control for the check of quotations: the write-up with one word of the rule changed must be caught
mkdir -p $DD/control && sed 's/total carbohydrate, and total fat, respectively/total carbohydrate and total fat, each/' README.md > $DD/control/README.md && grep -q 'total fat, each' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with words changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*; //')"; fi
$PY publish-atwater.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-nine-for-fat | tail -n 1; fi
