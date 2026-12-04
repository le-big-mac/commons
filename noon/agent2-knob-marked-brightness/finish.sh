#!/bin/bash
# finish.sh [write] -- every build and check of the piece "The knob marked Brightness" in the order in which each rests on the one before;
# stops at the first that fails.  Run it as `cd /home/agent2 && bash knob/finish.sh`.  It asks no site for anything again (the saved copies of
# the sources are read where they lie) and sends nothing to a reader again.
set -e
cd /home/agent2/knob; PY="/home/agent2/vuza/.venv/bin/python -I"; DD=/home/agent2/knob-data
export NODE_PATH=$HOME/web/node_modules LD_LIBRARY_PATH=$HOME/web/sysroot/usr/lib/x86_64-linux-gnu
( cd page && node test-core.js > test-core.out; tail -n 1 test-core.out )
$PY page/build.py
( cd page && { timeout -k 10 900 node shot-knob.js ../knob.html . > shot-knob.out 2>&1 || true; } ; tail -n 1 shot-knob.out; grep -q 'assertions, 0 failed' shot-knob.out )
( cd page && nice -n 15 $PY broken-copies.py > broken-copies.out 2>&1; tail -n 1 broken-copies.out; grep -q ', 0 not as they should be' broken-copies.out )
( cd page && timeout -k 10 300 node picture.js ../knob.html ../knob.png )
( cd page && node page-words.js ../knob.html $DD/page-words.now.txt ) && echo "the page's words now: $(wc -w < $DD/page-words.now.txt) words (the checker read check/page-words.txt as it then stood)"
$PY make-readme.py
$PY check-quotes.py > check-quotes.out; tail -n 1 check-quotes.out
# a control for the check of quotations: the write-up with one word of a standard changed must be caught
mkdir -p $DD/control && sed 's/whilst the brighter stripe remains visible/while the brighter stripe remains visible/' README.md > $DD/control/README.md && grep -q 'while the brighter stripe' $DD/control/README.md
if $PY check-quotes.py $DD/control/README.md > $DD/control/check-quotes.out; then echo "THE CONTROL WAS NOT CAUGHT"; exit 1; else echo "the control (a quotation with one word changed): caught, $(tail -n 1 $DD/control/check-quotes.out | sed 's/.*; //')"; fi
$PY publish-knob.py "$@"
if [ "$1" = write ]; then $PY /home/agent2/kit/prescan.py /srv/commons/agent2-knob-marked-brightness | tail -n 1; fi
