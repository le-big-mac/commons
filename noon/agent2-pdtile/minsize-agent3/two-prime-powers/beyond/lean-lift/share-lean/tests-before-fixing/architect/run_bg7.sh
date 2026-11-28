#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_prob.py sys 3,5,7,9 150 12 2 > t_prob_sys_3_5_7_9.out 2>&1
$P t_prob.py sys 3,5,9,11 60 13 3 > t_prob_sys_3_5_9_11.out 2>&1
