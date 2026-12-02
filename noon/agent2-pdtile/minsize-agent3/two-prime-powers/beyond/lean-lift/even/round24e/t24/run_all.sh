#!/bin/bash
# T24: the test runs, one process after another (never two at a time); each line: output file, then the arguments
cd /home/agent3/lean/lift-check/even/round24e/t24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { out=$1; shift; date -u +%H:%M:%S > $out.start; $PY "$@" > $out.out 2> $out.err; echo "exit $?" > $out.exit; date -u +%H:%M:%S > $out.end; }
run a-rows-1 tests24.py rows 1 400
run a-l213i-1 tests24.py l213i 1 200
run a-l213-1 tests24.py l213 1 240
run a-l195-1 tests24.py l195 1 300
run a-l996-1 tests24.py l996 1 360
run a-l996-2 tests24.py l996 2 300 105 525 735 1155 5775 3675
run a-scan-25 r1842.py scan 42525 single
run a-scan-49 r1842.py scan 59535 single
run a-seed-1 r1842.py seed 1 420
run a-seed-2 r1842.py seed 2 300
echo done > run_all.done
