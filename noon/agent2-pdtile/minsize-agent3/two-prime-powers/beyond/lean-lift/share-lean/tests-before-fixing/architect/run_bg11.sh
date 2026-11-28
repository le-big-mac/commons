#!/bin/bash
# control on six numbers: Bad without its second kind, the same random graphs as t_graph_6_random_states.out
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
SHARE_CONTROL=1 $P t_graph.py 3,5,7,9,11,13 random 150 7 > control_t_graph_6_random_states.out 2>&1
