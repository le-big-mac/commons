# the last runs, one after the other (one process at a time)
cd /home/agent3/lean/lift-check/even/round24e/referee-p24b/ || exit 1
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P edit5.py > edit5.out 2> edit5.err
$P compare_ref.py > compare.out 2> compare.err
$P sums_ref.py 6 80 > sums.out 2> sums.err
$P climb_ref.py kany:4-4-2 21 45 4,5 > climb-k442.out 2> climb-k442.err
$P climb_ref.py kany:4-3-3 22 40 4,5 > climb-k433.out 2> climb-k433.err
$P climb_ref.py kany:7-3 23 40 4,5 > climb-k73.out 2> climb-k73.err
$P climb_ref.py kany:8-2 24 30 4,5 > climb-k82.out 2> climb-k82.err
$P climb_ref.py kany:5-5 25 30 4,5 > climb-k55.out 2> climb-k55.err
date > after.done
