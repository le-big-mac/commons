#!/bin/bash
# R1066, after the reports: one process at a time
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY patch_after.py > patch_after.out 2>&1 || exit 1
$PY chk66.py > chk66.out 2>&1
$PY iiibound.py e1 > iiibound-e1.out 2>&1
$PY t_named2.py > named2.out 2>&1
$PY exh81.py 3 > exh27b.out 2>&1
timeout 300 $PY exh81.py 4 > exh81b.out 2>&1
$PY t_q6.py 101 80 > q6.out 2>&1
$PY t_e1.py 102 150 405 > e1-405.out 2>&1
$PY t_e1.py 103 170 2835 > e1-2835.out 2>&1
$PY t_e1.py 104 120 2025 > e1-2025.out 2>&1
$PY t_s.py heavy 111 110 945 > ts2-heavy945.out 2>&1
$PY t_s.py one 112 90 945 > ts2-one945.out 2>&1
$PY t_s.py both 113 60 945 > ts2-both945.out 2>&1
echo done > runH.done
