#!/bin/bash
# R1066, after the reports, second chain (one process at a time): the arithmetic again; the evaluation unchanged in its two first modes; Remark E3 with fewer levels
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY chk66.py > chk66.out 2>&1
$PY iiibound.py > iiibound-plain2.out 2>&1
$PY iiibound.py sharp > iiibound-sharp2.out 2>&1
$PY iiibound.py e1 > iiibound-e1.out 2>&1
for L in 2 3 4; do for m in sharp e1; do R1066_L=$L $PY iiibound.py $m 2>&1 | tail -1; done; done > iiibound-levels.out
echo done > runI.done
