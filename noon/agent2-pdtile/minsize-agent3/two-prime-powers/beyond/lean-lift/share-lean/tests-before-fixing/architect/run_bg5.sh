#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_graph.py 1,2,3,4,6 > t_graph_1_2_3_4_6.out 2>&1
$P t_graph.py 5,7,11,13,23 > t_graph_5_7_11_13_23.out 2>&1
