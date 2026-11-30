#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r1244/
W="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$W k1113.py > k1113.out 2> k1113.err
$W k5.py > k5.out 2> k5.err
$W p20.py > p20-named.out 2> p20-named.err
$W built146.py 1 60 > built146-1.out 2> built146-1.err
$W t_w16.py 4 240 > t_w16-4.out 2> t_w16-4.err
$W t_884.py 6 420 built > t_884-built-6.out 2> t_884-built-6.err
echo chain3 done $(date) > chain3.done
