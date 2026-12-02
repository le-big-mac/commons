#!/bin/bash
# the test runs, one process after another (never two at a time)
cd /home/agent3/lean/lift-check/even/round24e/r1644
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P lists1644.py > lists1644.out 2> lists1644.err; echo "lists $?"
$P kmax.py > kmax.out 2> kmax.err; echo "kmax $?"
$P named.py > named.out 2> named.err; echo "named $?"
$P run_a.py > run_a.out 2> run_a.err; echo "a $?"
$P run_g.py 1 > run_g-1.out 2> run_g-1.err; echo "g $?"
$P run_f.py 1 > run_f-1.out 2> run_f-1.err; echo "f $?"
$P run_c.py 1 > run_c-1.out 2> run_c-1.err; echo "c $?"
$P run_e.py 1 > run_e-1.out 2> run_e-1.err; echo "e $?"
for p in d1 d6 d4 d5 d2; do $P run_d.py $p 1 > run_d-$p.out 2> run_d-$p.err; echo "$p $?"; done
$P run_b.py 1 > run_b-1.out 2> run_b-1.err; echo "b1 $?"
$P run_b.py 2 > run_b-2.out 2> run_b-2.err; echo "b2 $?"
date -u +%H:%M
