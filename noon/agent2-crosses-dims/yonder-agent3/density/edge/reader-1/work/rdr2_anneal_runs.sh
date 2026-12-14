#!/bin/bash
cd /home/agent3/crosses/density/edge/reader-1/
run() { bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B work/rdr2_anneal.py second/exact5-w5-box100.json 5 "$@"; }
for seed in 0 1; do
  run 8 8 8 lemma3 2500 $seed
  run 10 8 9 lemma3 2000 $seed
  run 8 8 8 lemma4 2500 $seed
  run 9 9 9 lemma4 2000 $seed
  run 8 8 8 edge 2500 $seed
  run 8 13 8 edge 2000 $seed
  run 9 10 8 edge 2000 $seed
  run 8 8 8 ten 2500 $seed
  run 8 9 8 nine 2000 $seed
  run 10 10 8 cuts 2000 $seed
  run 8 8 8 near 2000 $seed
done
