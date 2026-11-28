#!/bin/bash
# reruns of t_graph.py after the test of inside_pair_bad was added to it (same .out names as before)
cd /home/agent3/lean/share-briefs/architect-scratch
P="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I"
for v in $1; do $P t_graph.py $v > t_graph_${v//,/_}.out 2>&1; done
