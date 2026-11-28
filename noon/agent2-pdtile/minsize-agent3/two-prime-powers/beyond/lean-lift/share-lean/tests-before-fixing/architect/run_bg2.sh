#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_graph.py 3,5,7,9,11,13 nostates random 1500 1 > t_graph_6_random_nostates.out 2>&1
$P t_graph.py 3,5,7,9,11,13,15 nostates random 300 2 > t_graph_7_random_nostates.out 2>&1
$P t_graph.py 3,5,7,9 loops > t_graph_3_5_7_9_loops.out 2>&1
$P t_graph.py 3,5,11,13,15 > t_graph_3_5_11_13_15.out 2>&1
