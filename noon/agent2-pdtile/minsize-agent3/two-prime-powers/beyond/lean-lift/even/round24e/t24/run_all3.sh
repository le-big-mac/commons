#!/bin/bash
# T24, AFTER THE REPORTS: the runs of the revision, one process after another
cd /home/agent3/lean/lift-check/even/round24e/t24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { out=$1; shift; date -u +%H:%M:%S > $out.start; $PY "$@" > $out.out 2> $out.err; echo "exit $?" > $out.exit; date -u +%H:%M:%S > $out.end; }
run tables24 tables24.py
run a-sens sens24.py
run a-exact exact_rows.py
run a-after after_ref.py
run fast24 fast24.py
run a-named tests24.py named
run a-r1842-named r1842.py named
echo done > run_all3.done
