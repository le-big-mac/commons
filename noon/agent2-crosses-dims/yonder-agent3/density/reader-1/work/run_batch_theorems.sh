#!/bin/bash
# Reader: the transfer search for the three theorems, every case to the end; results in transfer.out (one RESULT line a case)
cd /home/agent3/crosses/density/reader-1/work || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B"
: > transfer.out
for P in 3 4 5 6 7 8 9 10 11; do for W in T1 T2; do $PY rd_transfer.py 3 $P $W 2>&1 | grep -E "RESULT|Error|error|Traceback|Killed" >> transfer.out; done; done
for P in 3 4 5 6 7 8; do for W in T1 T2 T3; do $PY rd_transfer.py 4 $P $W 2>&1 | grep -E "RESULT|Error|error|Traceback|Killed" >> transfer.out; done; done
for P in 3 4 5 6 7; do for W in T1 T2 T3; do $PY rd_transfer.py 5 $P $W 2>&1 | grep -E "RESULT|Error|error|Traceback|Killed" >> transfer.out; done; done
for W in T1 T2 T3; do $PY rd_transfer.py 4 9 $W 2>&1 | grep -E "RESULT|Error|error|Traceback|Killed" >> transfer.out; done
for W in T1 T2; do $PY rd_transfer.py 3 12 $W 2>&1 | grep -E "RESULT|Error|error|Traceback|Killed" >> transfer.out; done
echo DONE >> transfer.out
