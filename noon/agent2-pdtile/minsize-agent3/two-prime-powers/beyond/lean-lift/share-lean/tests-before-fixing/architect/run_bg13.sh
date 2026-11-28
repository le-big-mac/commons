#!/bin/bash
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
$P t_graph.py 3,5,7,9,11,13 random 300 22 > t_graph_6c_random_states.out 2>&1
