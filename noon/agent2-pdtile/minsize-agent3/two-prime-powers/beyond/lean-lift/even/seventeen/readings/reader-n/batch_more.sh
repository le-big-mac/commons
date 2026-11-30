#!/bin/bash
# three streams, each sequential: at most three processes at a time
cd /home/agent3/pq2/rule-drafts/round-sec33/reader-n
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P kinds17.py B gammafull 0 194 > out-kinds-B-gammafull-0.txt 2>&1 ; $P kinds17.py directbeta 0 60 > out-directbeta-0.txt 2>&1 ) &
( $P kinds17.py B gammafull 194 388 > out-kinds-B-gammafull-194.txt 2>&1 ; $P kinds17.py directbeta 60 119 > out-directbeta-60.txt 2>&1 ) &
( $P kinds17.py B gammafull 388 581 > out-kinds-B-gammafull-388.txt 2>&1 ; $P kinds17.py directalpha 0 32 > out-directalpha.txt 2>&1 ) &
wait
echo done > batch_more.done
