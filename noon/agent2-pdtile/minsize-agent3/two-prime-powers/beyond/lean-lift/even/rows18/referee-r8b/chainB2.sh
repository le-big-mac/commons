#!/bin/bash
# waits for my chain of pair runs (by the process number of its shell), then runs one process at a time
cd /home/agent3/lean/lift-check/even/rows18/referee-r8b
while kill -0 878002 2>/dev/null; do sleep 2; done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY r864.py rec > out-r864-rec.txt 2> err-r864-rec.txt
$PY r864.py exh15 1 4 400 > out-r864-exh15-1.txt 2> err-r864-exh15-1.txt
$PY r864.py exh15 3 4 400 > out-r864-exh15-3.txt 2> err-r864-exh15-3.txt
$PY r864.py fam 4,4,4,4,2 300 > out-r864-fam-44.txt 2> err-r864-fam-44.txt
$PY r864.py fam 6,4,4,2,2 300 > out-r864-fam-64.txt 2> err-r864-fam-64.txt
echo done > chainB2.done
