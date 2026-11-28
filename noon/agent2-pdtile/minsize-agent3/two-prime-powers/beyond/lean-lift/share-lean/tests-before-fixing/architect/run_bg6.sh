#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_prob.py fam 3,5,7,9 > t_prob_fam_3_5_7_9.out 2>&1
