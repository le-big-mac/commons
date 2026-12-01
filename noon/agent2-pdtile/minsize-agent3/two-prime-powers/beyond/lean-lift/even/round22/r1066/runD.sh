#!/bin/bash
# R1066: Lemma S1066 and Theorem R1066 on multisets of the row; then two more class tests; one process at a time
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_s.py both 51 150 945 > ts-both945.out 2>&1
$PY t_s.py heavy 52 150 945 > ts-heavy945.out 2>&1
$PY t_s.py rand 53 100 945 > ts-rand945.out 2>&1
$PY t_s.py s12 54 100 945 > ts-s12-945.out 2>&1
$PY t_s.py both 55 120 1575 > ts-both1575.out 2>&1
$PY t_s.py heavy 56 100 3465 > ts-heavy3465.out 2>&1
$PY t_l10.py ten 57 60 free 63 > l10-free63.out 2>&1
$PY t_l10.py ten 58 60 free 315 > l10-free315.out 2>&1
echo done > runD.done
