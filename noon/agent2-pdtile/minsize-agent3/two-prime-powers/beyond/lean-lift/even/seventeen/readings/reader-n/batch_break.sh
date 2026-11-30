#!/bin/bash
# starts each job only when fewer than three of my processes are running
cd /home/agent3/pq2/rule-drafts/round-sec33/reader-n
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
waitslot() { while [ $(pgrep -u agent3 -f 'python -B (kinds17|gramcount|checks4|breakit)' | wc -l) -ge 3 ]; do sleep 2; done; }
waitslot; $P breakit.py 1 101 24 > out-break-1-101.txt 2>&1 &
sleep 3
waitslot; $P breakit.py 1 202 24 > out-break-1-202.txt 2>&1 &
sleep 3
waitslot; $P breakit.py 2 303 300 > out-break-2-303.txt 2>&1 &
sleep 3
waitslot; $P gramcount.py E22-2835-as-the-picture-row 2835 0,0,0,0,11,11,87,87,342,342,873,873,1584,1584,1591,1591,2178,2178,2817,2817,2829,2829 detail > out-E22-row.txt 2>&1 &
wait
echo done > batch_break.done
