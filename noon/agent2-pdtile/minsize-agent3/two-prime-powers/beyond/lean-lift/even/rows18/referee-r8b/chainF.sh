#!/bin/bash
# waits for my chain with the climb of seed 1 (by its process number), then runs one process at a time
cd /home/agent3/lean/lift-check/even/rows18/referee-r8b
while kill -0 890878 2>/dev/null; do sleep 2; done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY r864.py fam 4,4,4,4,2 280 > out-r864-fam-44.txt 2> err-r864-fam-44.txt
$PY r864.py fam 6,4,4,2,2 280 > out-r864-fam-64.txt 2> err-r864-fam-64.txt
echo done > chainF.done
