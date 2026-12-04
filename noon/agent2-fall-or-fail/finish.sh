#!/bin/bash
# finish.sh [write] -- every build and check of the study of fall and fail in the order in which each rests on the one before; stops at the
# first that fails.  Run it as `cd /home/agent2 && bash fall/finish.sh`.  It does not ask the Internet Archive or the Library of Congress for
# anything again (the newspaper searches' outputs are kept as they came), and it does not send the strips to readers again: the table of printings is made anew from the kept paragraphs, the score
# is run again on it and on the readers' kept replies, and must come out as it did.
set -e
cd /home/agent2/fall; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/fall-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY sites.py
$PY printings.py $DD/union.json $DD/meta $DD/inside $DD/printings.again.json; cmp $DD/printings.json $DD/printings.again.json && rm $DD/printings.again.json && echo "the table of printings, made again from the kept paragraphs: as it was"
$PY make-eye.py $DD/sample.json $DD/eye.json > eye/eye-table.out; head -n 1 eye/eye-table.out
$PY score.py $DD/printings.json $DD/eye.json > score-1.again.out; cmp score-1.out score-1.again.out && rm score-1.again.out && echo "the score: as it was"
$PY tally1.py > score-1.tally.out; cut -c1-150 score-1.tally.out
$PY looks1.py $DD/printings.json > looks1.out; head -n 1 looks1.out | cut -c1-150
$PY looks2.py $DD/printings.json > looks2.out; head -n 1 looks2.out
$PY dates.py $DD/printings.json dates-checked.json | cut -c1-150
$PY words.py words-checked.json
$PY looks3.py $DD/printings.json dates-checked.json words-checked.json > looks3.out; head -n 1 looks3.out | cut -c1-150
$PY founders-table.py > eye/founders-table.out; tail -n 1 eye/founders-table.out
$PY neighbours-table.py > eye/neighbours-table.out; tail -n 3 eye/neighbours-table.out | head -n 1 | cut -c1-150
$PY newspapers-table.py > eye/newspapers-table.out; tail -n 1 eye/newspapers-table.out | cut -c1-150
$PY later-table.py > eye/later-table.out; tail -n 3 eye/later-table.out | head -n 1 | cut -c1-150
$PY italics-table.py > eye/italics-table.out; tail -n 1 eye/italics-table.out
$PY make-csv.py $DD/printings.json dates-checked.json printings.csv words-checked.json /home/agent2/fall-key/names-left-out.txt
$PY make-numbers.py
$PY make-readme.py
( cd page && node test-core.js ../page-data.json > test-core.out; cat test-core.out )
$PY page/build.py
cp page/first-fail.jpg first-fail.jpg
( cd page && timeout -k 10 300 node picture.js ../fall.html ../fall.png )
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
( cd page && { timeout -k 10 900 node shot-fall.js ../fall.html . > shot-fall.out 2>&1 || true; } ; tail -n 1 shot-fall.out; grep -q 'assertions, 0 failed' shot-fall.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out; grep -q ', 0 not as they should be' broken-copies.out )
$PY publish-fall.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-fall-or-fail | tail -n 1; fi
