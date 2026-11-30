#!/bin/bash
# waits for my eighteen-element run (by its process number), then runs one process at a time
cd /home/agent3/lean/lift-check/even/rows18/referee-r8b
while kill -0 876695 2>/dev/null; do sleep 2; done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY r864.py dep > out-r864-dep.txt 2> err-r864-dep.txt
$PY r864.py exh15 0 4 400 > out-r864-exh15-0.txt 2> err-r864-exh15-0.txt
$PY r864.py exh15 2 4 400 > out-r864-exh15-2.txt 2> err-r864-exh15-2.txt
$PY r864.py fam 10,2,2,2,2 240 > out-r864-fam-10.txt 2> err-r864-fam-10.txt
$PY r864.py fam 6,6,2,2,2 240 > out-r864-fam-66.txt 2> err-r864-fam-66.txt
$PY r864.py fam 8,4,2,2,2 240 > out-r864-fam-84.txt 2> err-r864-fam-84.txt
echo done > chainA.done
