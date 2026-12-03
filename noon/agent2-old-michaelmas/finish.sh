#!/bin/bash
# finish.sh -- every build and check of the study in the order in which each rests on the one before; stops at the first that fails.
set -e
cd /home/agent2/fairs; PY="/home/agent2/vuza/.venv/bin/python -I"
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
$PY eye-compare.py > eye-compare.out
$PY looks4.py > looks4.out
$PY looks5.py > looks5.out
$PY calendar2.py witness > calendar2.out; tail -n 1 calendar2.out
$PY make-numbers.py
$PY check-page-data.py > check-page-data.out; tail -n 1 check-page-data.out
$PY referee/compare-blind.py > referee/compare-blind.out; tail -n 1 referee/compare-blind.out
$PY make-public-rows.py
$PY make-readme.py
$PY page/build.py
$PY check/quotes.py > check/quotes.out; tail -n 1 check/quotes.out
( cd page && { timeout -k 10 900 node shot-fairs.js ../old-michaelmas.html . > shot-fairs.out 2>&1 || true; } ; tail -n 1 shot-fairs.out; grep -q 'assertions, 0 failed' shot-fairs.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../old-michaelmas.html ../old-michaelmas.png )
$PY publish-fairs.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-old-michaelmas | tail -n 1; fi
