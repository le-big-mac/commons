#!/bin/bash
# one process at a time, each run short; outputs beside the programs
cd /home/agent3/lean/lift-check/even/round24e/r10104/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY t_built10.py 1 150 > built10-walk-1.out 2> built10-walk-1.err
for fam in forced5 tree5 forced7 tree35 forced tree tree7 small; do
  $PY t_pairs10.py $fam 11 85 > tp-$fam-11.out 2> tp-$fam-11.err
done
for fam in lift5 five fiveseven lift35 single25 lift7 liftsmall; do
  $PY t_row24.py $fam 21 105 > tr-$fam-21.out 2> tr-$fam-21.err
done
date > chain1.done
