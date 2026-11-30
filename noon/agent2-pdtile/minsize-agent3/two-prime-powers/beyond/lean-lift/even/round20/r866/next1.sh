#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r866/
if pgrep -u agent3 -f "prof.py 21|test_s866.py 12" > /dev/null; then echo STILL RUNNING; exit 0; fi
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P edit5.py; $P edit6.py; $P caseiv.py > caseiv.out 2>&1; tail -1 caseiv.out
$P pieces.py 15 6,6,12,12,3,3,9,9,10,10,10,10,10,10,5,5,5,5,5,5 > built12.out 2>&1; cat built12.out | cut -c1-300
bash run_test.sh t-x14-31 test_x14.py 31 150; bash run_test.sh t-row-41 test_row.py 41 240; date
