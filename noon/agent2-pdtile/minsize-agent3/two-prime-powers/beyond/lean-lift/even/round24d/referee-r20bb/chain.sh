#!/bin/bash
# one process at a time, each at most twelve minutes
cd /home/agent3/lean/lift-check/even/round24d/referee-r20bb/ || exit 1
run() { out=$1; shift; timeout 715 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B "$@" > $out.out 2> $out.err; echo "exit $?" >> $out.err; }
run t_consts t_consts.py
run rows-n7x11-s11 t_rows.py n7x11 11 560 all
run rows-n49x11-s21 t_rows.py n49x11 21 600 all
run rows-n49-s31 t_rows.py n49 31 400 all
run rows-n7x11x13-s41 t_rows.py n7x11x13 41 330 r4,r1,r5,r2,r3
run rows-n7x11-s51 t_rows.py n7x11 51 400 r4,r1,r4,r5,r4,r2,r3,splitsame
echo CHAIN DONE > chain.done
