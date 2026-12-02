#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1086b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P verify7.py 3645 0,0,1,81,81,162,162,245,245,730,730,730,736,738,738,1460,1460,1465,2191,2675,2675,2920,2934,2934 45 > verify-60576.out 2> verify-60576.err
$P once86.py 420 2 > once86.out 2> once86.err
date -u +%H:%M:%S > chainE.done
