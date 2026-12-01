#!/bin/bash
# R1444: second chain, ONE process at a time: the text patches, the two test patches, then two tests.
cd /home/agent3/lean/lift-check/even/round22/r1444 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY fixtext.py > fixtext.out 2>&1
$PY fix4.py > fix4.out 2>&1
$PY fix5.py > fix5.out 2>&1
$PY t_z14b.py 2 150 > t_z14b-2.out 2> t_z14b-2.err; echo "exit $?" >> t_z14b-2.err
$PY t_w18.py 12 420 all > t_w18-12.out 2> t_w18-12.err; echo "exit $?" >> t_w18-12.err
echo done > chainB2.done
