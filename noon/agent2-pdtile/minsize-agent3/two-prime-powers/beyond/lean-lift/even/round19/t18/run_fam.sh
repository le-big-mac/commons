#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P fam1422.py 1 240 target > fam1422-target.out 2> fam1422-target.err &
$P fam1422.py 2 240 free > fam1422-free.out 2> fam1422-free.err &
wait
date -u +%H:%M:%S > run_fam.done
