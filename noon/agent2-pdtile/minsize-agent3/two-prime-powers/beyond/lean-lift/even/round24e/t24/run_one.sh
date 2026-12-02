#!/bin/bash
# T24: one run with the wrapper and the same bookkeeping as the chains: run_one.sh TAG PROGRAM [ARGS]
cd /home/agent3/lean/lift-check/even/round24e/t24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
out=$1; shift; date -u +%H:%M:%S > $out.start; $PY "$@" > $out.out 2> $out.err; echo "exit $?" > $out.exit; date -u +%H:%M:%S > $out.end; cat $out.exit; tail -4 $out.err
