#!/bin/bash
# starts when the run h7 has ended; one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t17a/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
while kill -0 561797 2>/dev/null; do sleep 3; done
$PY rtest.py h5h7 9 400 > run-h5h7-9.out 2> run-h5h7-9.err
$PY rtest.py search-N7 10 200 > run-search-N7-10.out 2> run-search-N7-10.err
$PY rtest.py search-N7h5 11 170 > run-search-N7h5-11.out 2> run-search-N7h5-11.err
