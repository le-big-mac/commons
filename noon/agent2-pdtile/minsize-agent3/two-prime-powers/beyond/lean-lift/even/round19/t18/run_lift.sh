#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P lift14.py 0 2 > lift14-0.out 2> lift14-0.err &
$P lift14.py 1 2 > lift14-1.out 2> lift14-1.err &
wait
date -u +%H:%M:%S > run_lift.done
