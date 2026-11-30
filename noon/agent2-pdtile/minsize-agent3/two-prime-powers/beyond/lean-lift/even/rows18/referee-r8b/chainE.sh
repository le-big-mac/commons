#!/bin/bash
# waits for my chain with the climb of seed 2 (by its process number), then runs one process at a time
cd /home/agent3/lean/lift-check/even/rows18/referee-r8b
while kill -0 890880 2>/dev/null; do sleep 2; done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY r864.py fam 10,2,2,2,2 200 > out-r864-fam-10.txt 2> err-r864-fam-10.txt
$PY r864.py fam 6,6,2,2,2 200 > out-r864-fam-66.txt 2> err-r864-fam-66.txt
$PY r864.py fam 8,4,2,2,2 200 > out-r864-fam-84.txt 2> err-r864-fam-84.txt
PLANT=1 $PY r864.py named > out-planted-r864.txt 2> err-planted-r864.txt
PLANT=1 $PY pairs8x6.py tree 3 > out-planted-pairs.txt 2> err-planted-pairs.txt
echo done > chainE.done
