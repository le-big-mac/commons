#!/bin/bash
# the last runs, one process after another
cd /home/agent3/lean/lift-check/even/round24e/r1644
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P edit_l2.py; echo "edit_l2 $?"
$P lists1644.py > lists1644.out 2> lists1644.err; echo "lists $?"
$P run_g2.py 1 > run_g2-1.out 2> run_g2-1.err; echo "g2 $?"
$P chk_float.py > chk_float.out 2> chk_float.err; echo "float $?"
$P edit_src.py; echo "edit_src $?"
$P edit_src2.py; echo "edit_src2 $?"
$P edit_src3.py; echo "edit_src3 $?"
$P edit_src4.py; echo "edit_src4 $?"
date -u +%H:%M
