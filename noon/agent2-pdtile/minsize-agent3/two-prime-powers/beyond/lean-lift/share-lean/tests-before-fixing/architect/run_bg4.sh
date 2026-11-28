#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
for v in 3,5,7,9 3,5,11,13 5,7,11,23 3,5,7,9,11 3,5,7,11,13; do $P t_est.py xb $v > t_est_xb_${v//,/_}.out 2>&1; done
$P t_est.py xb 3,5,7,9,11,13 random 400 11 > t_est_xb_6_random.out 2>&1
$P t_est.py xb 3,5,7,9,11,13,15 random 250 12 > t_est_xb_7_random.out 2>&1
$P t_est.py xb 3,5,7,9,11,13,15,17 random 120 13 > t_est_xb_8_random.out 2>&1
$P t_est.py xb 3,5,7,11,13,17,19,23 random 120 14 > t_est_xb_8b_random.out 2>&1
