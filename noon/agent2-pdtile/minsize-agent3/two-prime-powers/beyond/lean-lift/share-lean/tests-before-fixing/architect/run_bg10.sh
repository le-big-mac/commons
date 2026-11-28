#!/bin/bash
# control: Bad without its second kind; the inequality of file G (and inside_pair_bad) must fail somewhere
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
SHARE_CONTROL=1 $P t_graph.py 3,5,7,9,11 > control_t_graph_3_5_7_9_11.out 2>&1
