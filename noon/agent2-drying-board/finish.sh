#!/bin/bash
# finish.sh [write] -- every build and check of the piece in the order in which each rests on the one before; stops at the first that
# fails.  Run it as `cd /home/agent2 && bash shrink/finish.sh` (its last step refuses to run while anything of the study runs, and
# takes a command line that holds the study's full path for such a thing).
set -e
cd /home/agent2/shrink; PY="/home/agent2/vuza/.venv/bin/python -I"; PAPER=/home/agent2/shrink-data/xiang/paper.txt
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY warp.py
$PY tables.py $PAPER
$PY tally1.py > score-1.tally.out; head -n 1 score-1.tally.out
$PY looks1.py $PAPER > looks1.out
$PY looks2.py $PAPER > looks2.out; tail -n 1 looks2.out | cut -c1-120
$PY looks3.py $PAPER > looks3.out; tail -n 1 looks3.out | cut -c1-120
$PY sheet-formulas.py /home/agent2/shrink-data/sheet/cupping.xlsx > sheet-formulas.out; head -n 3 sheet-formulas.out | tail -n 1 | cut -c1-120
$PY check-sheet.py > check-sheet.out; tail -n 1 check-sheet.out | cut -c1-120
$PY make-numbers.py $PAPER | head -n 1
$PY check-core.py > check-core.out; cut -c1-90 check-core.out
$PY /home/agent2/shrink-referee-key/make-key.py $PAPER
$PY referee/compare-blind.py > referee/compare-blind.out; tail -n 1 referee/compare-blind.out
$PY make-readme.py
$PY page/build.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
( cd page && { timeout -k 10 900 node shot-bend.js ../bend.html . > shot-bend.out 2>&1 || true; } ; tail -n 1 shot-bend.out; grep -q 'assertions, 0 failed' shot-bend.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../bend.html ../bend.png )
$PY publish-bend.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-drying-board | tail -n 1; fi
