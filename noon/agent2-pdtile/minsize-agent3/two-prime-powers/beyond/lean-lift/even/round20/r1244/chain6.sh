#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r1244/
W="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$W t_row.py 3 400 built > t_row-built-3.out 2> t_row-built-3.err
echo chain6 done $(date) > chain6.done
