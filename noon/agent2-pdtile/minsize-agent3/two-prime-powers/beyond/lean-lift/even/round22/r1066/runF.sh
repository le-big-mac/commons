#!/bin/bash
# R1066: the class tests again with the sharpened assertion on alpha(j_X), then the exhaustive run on Z_243; one process at a time
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_l10.py ten 71 60 free 27 > l10b-free27.out 2>&1
$PY t_l10.py ten 72 60 free 81 > l10b-free81.out 2>&1
$PY t_l10.py ten 73 60 free 45 > l10b-free45.out 2>&1
$PY t_l10.py ten 74 60 mixed 243 > l10b-mixed243.out 2>&1
$PY t_l10.py ten 75 60 mixed 405 > l10b-mixed405.out 2>&1
timeout 560 $PY exh81.py 5 > exh243.out 2>&1
echo done > runF.done
