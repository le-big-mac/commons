#!/bin/bash
# T24: the second chain of runs, one process after another; started only after run_all.sh has ended
# (sens24.py and exact_rows.py were run before it, alone, with the same wrapper: a-sens.*, a-exact.*)
cd /home/agent3/lean/lift-check/even/round24e/t24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { out=$1; shift; date -u +%H:%M:%S > $out.start; $PY "$@" > $out.out 2> $out.err; echo "exit $?" > $out.exit; date -u +%H:%M:%S > $out.end; }
run a-fam-1 tests24b.py 1 240
run a-pscan-25 scanpair.py 42525 new
run a-pscan-49 scanpair.py 59535 new
run a-seed-1 r1842.py seed 1 420
run a-seed-2 r1842.py seed 2 300
run a-tables tables24.py
echo done > run_all2.done
