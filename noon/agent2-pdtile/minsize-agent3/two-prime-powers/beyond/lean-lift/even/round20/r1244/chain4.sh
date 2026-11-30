#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r1244/
W="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$W k5.py > k5.out 2> k5.err
$W t_884.py 5 540 all > t_884-all-5.out 2> t_884-all-5.err
echo chain4 done $(date) > chain4.done
