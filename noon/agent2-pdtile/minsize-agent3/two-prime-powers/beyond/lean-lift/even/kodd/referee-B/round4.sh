#!/bin/bash
# fourth round, one process at a time: structured decorations by shape, Proposition B's numbers, the owner's kone.py on six decorations, totals
cd /home/agent3/lean/lift-check/even/kodd/referee-B
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
$PY products.py > products.out 2>&1
$PY below2.py > below2.out 2>&1
$PY /home/agent3/pq2/ksearch/kone.py 15 1,2,4,8,5,10 45 1,4,7,18 45 1,19,3,42 45 1,2,19,38,15,30 315 35,35,35,45,63,70,90,126,135,180,189,225,252,270 105 35,70,21,42,63,84,15,30,45,60,75,90 > kone-cross.out 2>&1
$PY kval.py > kval-selfcheck.out 2>&1
$PY sqfree.py > sqfree.out 2>&1
$PY summarize.py exh-A.out exh-B.out exh2.out > totals.out 2>&1
