#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_est.py relw > t_est_relw.out 2>&1
$P t_est.py core > t_est_core.out 2>&1
