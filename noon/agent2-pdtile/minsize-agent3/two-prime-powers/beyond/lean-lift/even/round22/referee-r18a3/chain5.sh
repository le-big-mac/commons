#!/bin/bash
# second look; one process at a time
cd /home/agent3/lean/lift-check/even/round22/referee-r18a3/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY v20s.py 100 81 7 11 > v20s-385.out 2> v20s-385.err
$PY v20s.py 100 82 49 11 > v20s-2695.out 2> v20s-2695.err
$PY v20s.py 110 83 7 11 13 > v20s-5005.out 2> v20s-5005.err
$PY v20s.py 60 84 49 > v20s-245.out 2> v20s-245.err
date > chain5.done
