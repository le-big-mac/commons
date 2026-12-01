#!/bin/bash
# R1066: Remark F' (the last term of T_C counted once): the evaluation, the built triples, the frame tests in that form; one process at a time
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY patch_sharp.py > patch_sharp.out 2>&1 || exit 1
$PY iiibound.py > iiibound-again.out 2>&1
$PY iiibound.py sharp > iiibound-sharp.out 2>&1
$PY ff66.py > ff66.out 2>&1
timeout 200 $PY ext66b.py 4 0 > ext66b-40.out 2>&1
timeout 200 $PY ext66b.py 1 0 > ext66b-10.out 2>&1
export R1066_SHARP=1
$PY t_frame5.py 81 110 pairs 405 > frame5s-pairs405.out 2>&1
$PY t_frame5.py 82 110 mixed 2835 > frame5s-mixed2835.out 2>&1
$PY t_frame5.py 83 110 pairs 2835 > frame5s-pairs2835.out 2>&1
$PY t_frame.py 84 60 pairs 81 > frames-pairs81.out 2>&1
$PY t_frame.py 85 60 mixed 315 > frames-mixed315.out 2>&1
unset R1066_SHARP
$PY t_s.py one 91 150 945 > ts-one945.out 2>&1
echo done > runG.done
