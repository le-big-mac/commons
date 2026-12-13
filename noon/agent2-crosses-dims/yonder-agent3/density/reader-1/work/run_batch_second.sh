#!/bin/bash
# Reader, second look: the transfer search for Theorem 4 (and what D5 says), every case to the end; results in transfer4.out
cd /home/agent3/crosses/density/reader-1/work || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B"
: > transfer4.out
for P in 3 4 5 6 7 8 9; do $PY rd_transfer.py 4 $P T4 2>&1 | grep -E "^h |RESULT|Error|error|Traceback|Killed" >> transfer4.out; done
for P in 3 4 5 6 7; do for W in T4 D5; do $PY rd_transfer.py 5 $P $W 2>&1 | grep -E "^h |RESULT|Error|error|Traceback|Killed" >> transfer4.out; done; done
for P in 3 4 5; do for W in T4 D5 T1F; do $PY rd_transfer.py 6 $P $W 2>&1 | grep -E "^h |RESULT|Error|error|Traceback|Killed" >> transfer4.out; done; done
for P in 3 4; do for W in T4 D5 T1F; do $PY rd_transfer.py 7 $P $W 2>&1 | grep -E "^h |RESULT|Error|error|Traceback|Killed" >> transfer4.out; done; done
echo "--- teeth: Theorem 4 with layers 1 and 2 only must fail (two-layer packing): weights (6+1, 6, 1, 0), bound 2, at P = 3 and 6" >> transfer4.out
echo DONE >> transfer4.out
