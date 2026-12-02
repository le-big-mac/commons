#!/bin/bash
# one process at a time, each run short; outputs beside the programs
cd /home/agent3/lean/lift-check/even/round24e/r10104/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY a1010p.py > caselist-plus.out 2> caselist-plus.err
$PY t_top10.py 13 110 > tp-topplus-13.out 2> tp-topplus-13.err
$PY t_plus10.py forced5 14 100 > tp-forced5plus-14.out 2> tp-forced5plus-14.err
$PY t_plus10.py forced 14 60 > tp-forcedplus-14.out 2> tp-forcedplus-14.err
$PY nbhd24.py > nbhd24.out 2> nbhd24.err
for kind in first 25spread 49flat 2549spread; do
  $PY single24b.py $kind 41 75 > sgb-$kind-41.out 2> sgb-$kind-41.err
done
$PY single24b.py first 42 120 > sgb-first-42.out 2> sgb-first-42.err
$PY t_row24.py lift35 23 80 > tr-lift35-23.out 2> tr-lift35-23.err
$PY t_row24.py lift7 23 60 > tr-lift7-23.out 2> tr-lift7-23.err
date > chain3.done
