#!/bin/bash
# after the referees' reports: one process at a time, each run short; outputs beside the programs
cd /home/agent3/lean/lift-check/even/round24e/r10104/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY t_after10.py big > after10-big.out 2> after10-big.err
$PY t_r10.py top 16 80 > tp-topR-16.out 2> tp-topR-16.err
$PY t_r10.py topp 16 90 > tp-toppR-16.out 2> tp-toppR-16.err
$PY t_r10.py forced5 16 70 > tp-forced5R-16.out 2> tp-forced5R-16.err
$PY t_r10.py tree35 16 45 > tp-tree35R-16.out 2> tp-tree35R-16.err
$PY t_r10.py forced 16 40 > tp-forcedR-16.out 2> tp-forcedR-16.err
$PY t_r10.py forced7 16 30 > tp-forced7R-16.out 2> tp-forced7R-16.err
$PY t_r10.py small 16 25 > tp-smallR-16.out 2> tp-smallR-16.err
$PY t_w14.py > w14.out 2> w14.err
$PY t_after24.py > after24.out 2> after24.err
date > chain5.done
