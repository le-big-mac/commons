#!/bin/bash
# R1066: the evaluation, the exhaustive check on powers of 3, the frame tests; one process at a time
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY iiibound.py > iiibound.out 2>&1
$PY exh81.py 3 > exh27.out 2>&1
timeout 300 $PY exh81.py 4 > exh81.out 2>&1
$PY t_frame.py 41 90 pairs 81 > frame-pairs81.out 2>&1
$PY t_frame.py 42 90 mixed 135 > frame-mixed135.out 2>&1
$PY t_frame.py 43 90 pairs 405 > frame-pairs405.out 2>&1
$PY t_frame.py 44 60 free 27 > frame-free27.out 2>&1
$PY t_frame.py 45 90 mixed 243 > frame-mixed243.out 2>&1
$PY t_frame.py 46 60 mixed 315 > frame-mixed315.out 2>&1
echo done > runC.done
