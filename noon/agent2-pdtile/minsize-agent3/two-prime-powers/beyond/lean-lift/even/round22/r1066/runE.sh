#!/bin/bash
# R1066: arithmetic, the built extreme with N'(X) not empty, the frame on families with N'(X) not empty; one process at a time
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY chk66.py > chk66.out 2>&1
timeout 120 $PY ext66.py 1 1 > ext66-11.out 2>&1
timeout 300 $PY ext66.py 4 4 > ext66-44.out 2>&1
$PY t_frame5.py 61 120 pairs 405 > frame5-pairs405.out 2>&1
$PY t_frame5.py 62 120 mixed 2835 > frame5-mixed2835.out 2>&1
$PY t_frame5.py 63 100 pairs 2835 > frame5-pairs2835.out 2>&1
echo done > runE.done
