#!/bin/bash
# starts when chain B has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17a/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
while kill -0 563018 2>/dev/null; do sleep 3; done
$PY rtest.py sq 13 150 > run-sq-13.out 2> run-sq-13.err
