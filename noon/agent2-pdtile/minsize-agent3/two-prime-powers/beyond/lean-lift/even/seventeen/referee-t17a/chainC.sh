#!/bin/bash
# starts when chain A has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17a/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
while kill -0 563016 2>/dev/null; do sleep 3; done
$PY rtest.py a11x 12 150 > run-a11x-12.out 2> run-a11x-12.err
