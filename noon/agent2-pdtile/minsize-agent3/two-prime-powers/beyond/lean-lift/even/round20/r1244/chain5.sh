#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r1244/
W="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$W c10.py > c10.out 2> c10.err
$W t_884b.py 7 270 all > t_884b-all-7.out 2> t_884b-all-7.err
echo chain5 done $(date) > chain5.done
