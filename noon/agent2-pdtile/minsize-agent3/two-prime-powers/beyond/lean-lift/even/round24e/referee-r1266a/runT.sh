#!/bin/bash
# chain of single runs, one process at a time
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
W="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$W chk_l12b.py 1215 3000 22 > l12b-1215.out 2> l12b-1215.err
$W chk_l12b.py 2835 2000 23 > l12b-2835.out 2> l12b-2835.err
$W ev_iii.py 8 > ev_iii-8.out 2> ev_iii-8.err
$W ev_iii.py 6 > ev_iii-6.out 2> ev_iii-6.err
$W ev_iii.py 5 > ev_iii-5.out 2> ev_iii-5.err
run() { name=$1; shift; $W tt.py "$@" > tt-$name.out 2> tt-$name.err; }
run aimc243 aimc 243 5700 31
run aima243 aima 243 5700 32
run aimc729 aimc 729 3800 33
run aimn1215 aimn 1215 5700 34
run aimc1215 aimc 1215 3800 35
run aimc2835 aimc 2835 1900 36
run aima2835 aima 2835 1900 37
run free243 free 243 4000 38
run free405 free 405 3000 39
run free945 free 945 2000 40
date +%H:%M > runT.done
