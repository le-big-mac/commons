#!/bin/bash
# one process at a time, each run short; outputs beside the programs
cd /home/agent3/lean/lift-check/even/round24e/r10104/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY t_built10.py 2 120 > built10.out 2> built10.err
$PY t_built24.py > built24.out 2> built24.err
for kind in first 25spread 25flat 49flat 2549flat; do
  $PY single24.py $kind 31 100 > sg-$kind-31.out 2> sg-$kind-31.err
done
$PY single24.py first 32 100 > sg-first-32.out 2> sg-first-32.err
for fam in lift5 five fiveseven single25; do
  $PY t_row24.py $fam 22 80 > tr-$fam-22.out 2> tr-$fam-22.err
done
for fam in forced5 forced; do
  $PY t_pairs10.py $fam 12 80 > tp-$fam-12.out 2> tp-$fam-12.err
done
date > chain2.done
