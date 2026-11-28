#!/bin/bash
# background batch 1: five-element sets, every graph, every state; then graph-only tests on larger sets
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_graph.py 3,5,7,9,11 > t_graph_3_5_7_9_11.out 2>&1
$P t_graph.py 1,2,3,4,5 > t_graph_1_2_3_4_5.out 2>&1
