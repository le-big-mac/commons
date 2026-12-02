#!/bin/bash
# one process at a time: the kinds of p5plus.py one after the other
cd /home/agent3/lean/lift-check/even/round24b/referee-z20b/counts2
for spec in "a 30 11" "b 40 12" "c 40 13" "d 50 14" "e 50 15" "f 50 16" "g 40 17"; do
  set -- $spec
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p5plus.py $1 $2 $3 > p5plus-$1-$3.out 2> p5plus-$1-$3.err
done
echo done > chain5.done
