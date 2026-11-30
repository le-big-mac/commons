#!/bin/bash
# three streams, each sequential: at most three processes at a time
cd /home/agent3/pq2/rule-drafts/round-sec33/reader-n
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P kinds17.py A 0 119 > out-kinds-A.txt 2>&1 ; $P kinds17.py direct 0 40 > out-direct-0.txt 2>&1 ) &
( $P kinds17.py B alpha 0 32 > out-kinds-B-alpha.txt 2>&1 ; $P kinds17.py B beta 0 119 > out-kinds-B-beta.txt 2>&1 ; $P kinds17.py direct 40 80 > out-direct-40.txt 2>&1 ) &
( $P kinds17.py B gamma 0 581 > out-kinds-B-gamma.txt 2>&1 ; $P kinds17.py direct 80 119 > out-direct-80.txt 2>&1 ) &
wait
echo done > batch_kinds.done
