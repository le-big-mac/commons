#!/bin/bash
# Reader: the annealing runs, one after another (one process at a time).
cd /home/agent3/crosses/density/edge/reader-1/
run() { bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B work/rdr_anneal.py edge-exact-scale2.json "$@"; }
for seed in 0 1; do
  run 6 6 6 lemma3 6000 $seed
  run 7 8 6 lemma3 5000 $seed
  run 6 6 6 lemma4 6000 $seed
  run 7 7 7 lemma4 5000 $seed
  run 6 6 6 edge 6000 $seed
  run 6 10 6 edge 5000 $seed
  run 7 9 8 edge 4000 $seed
  run 6 6 6 thm6 6000 $seed
  run 6 7 8 nine 3000 $seed
done
