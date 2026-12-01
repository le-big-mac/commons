#!/bin/bash
# R1066: the tests of Lemma L10 / L622 and of Fact K's clauses, one after the other (one process at a time)
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t_l10.py ten 11 110 free 27 > l10-free27.out 2>&1
$PY t_l10.py ten 12 110 free 81 > l10-free81.out 2>&1
$PY t_l10.py ten 13 110 free 45 > l10-free45.out 2>&1
$PY t_l10.py ten 14 100 mixed 243 > l10-mixed243.out 2>&1
$PY t_l10.py ten622 15 120 1215 > l10-622-1215.out 2>&1
$PY t_l10.py ten622 16 80 243 > l10-622-243.out 2>&1
$PY t_l10.py six 17 60 mixed 405 > l10-six405.out 2>&1
$PY t_l10.py six 18 60 free 27 > l10-six27.out 2>&1
$PY t_l10.py six 19 60 free 135 > l10-six135.out 2>&1
echo done > runA.done
