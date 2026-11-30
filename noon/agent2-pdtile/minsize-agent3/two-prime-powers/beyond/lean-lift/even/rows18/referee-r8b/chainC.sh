#!/bin/bash
# waits for one of my chains (by its process number, first argument), then one climb
cd /home/agent3/lean/lift-check/even/rows18/referee-r8b
while kill -0 $1 2>/dev/null; do sleep 2; done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY r864.py climb 230 $2 > out-r864-climb-$2.txt 2> err-r864-climb-$2.txt
echo done > chainC-$2.done
