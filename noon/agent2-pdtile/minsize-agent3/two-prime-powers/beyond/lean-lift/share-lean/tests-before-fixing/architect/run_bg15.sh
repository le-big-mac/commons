#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_est.py addr 3,5,7,9,11,13,15 random 150 32 > t_est_addr_7_random.out 2>&1
$P t_est.py addr 3,5,7,11,13,17,19,23 random 80 33 > t_est_addr_8_random.out 2>&1
