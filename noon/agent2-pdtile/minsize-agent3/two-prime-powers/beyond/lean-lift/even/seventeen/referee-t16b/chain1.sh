#!/bin/bash
# one process at a time: the family tests in a row
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16b
for spec in "q7 11 200" "aim35 12 150" "q11 13 100" "q13 14 100" "q77 15 100" "deep5 16 150"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fam.py $1 $2 $3 > fam-$1-$2.out 2> fam-$1-$2.err
done
