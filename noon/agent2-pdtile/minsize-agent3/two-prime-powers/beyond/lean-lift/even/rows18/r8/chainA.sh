#!/bin/bash
cd /home/agent3/lean/lift-check/even/rows18/r8/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P after864.py test exh15 3 420 > a-exh15.out 2> a-exh15.err
$P after864.py test exh105 3 170 > a-exh105.out 2> a-exh105.err
$P after864.py test tree 3 230 > a-tree.out 2> a-tree.err
for k in h1 h2 h3 h4 h5 h6; do $P after864.py hand $k 3 40 > a-$k.out 2> a-$k.err; done
date -u +"%H:%M:%S UTC" > chainA.done
