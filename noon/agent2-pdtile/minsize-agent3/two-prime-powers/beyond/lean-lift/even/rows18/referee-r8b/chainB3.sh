#!/bin/bash
# waits for my run of part 1 of the Z_15 enumeration (by its process number), then runs one process at a time
cd /home/agent3/lean/lift-check/even/rows18/referee-r8b
while kill -0 882903 2>/dev/null; do sleep 2; done
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY recount.py named-mine.txt > out-recount.txt 2> err-recount.txt
$PY r864.py exh15 3 4 400 > out-r864-exh15-3.txt 2> err-r864-exh15-3.txt
$PY r864.py fam 4,4,4,4,2 300 > out-r864-fam-44.txt 2> err-r864-fam-44.txt
$PY r864.py fam 6,4,4,2,2 300 > out-r864-fam-64.txt 2> err-r864-fam-64.txt
echo done > chainB3.done
