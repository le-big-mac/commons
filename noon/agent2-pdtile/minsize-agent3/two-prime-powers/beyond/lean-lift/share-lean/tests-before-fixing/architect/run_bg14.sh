#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_est.py addr 3,5,11,13 > t_est_addr_3_5_11_13.out 2>&1
$P t_est.py addr 3,5,7,11,13 > t_est_addr_3_5_7_11_13.out 2>&1
$P t_est.py addr 3,5,7,9,11,13 random 300 31 > t_est_addr_6_random.out 2>&1
