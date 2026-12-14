#!/bin/bash
cd /home/agent3/crosses/density/edge/reader-1/
run() { bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B work/rdr3_anneal.py third/exact-e-65.json "$@"; }
( for seed in 0 1 2; do run 10 10 10 lemma3 1500 $seed; run 12 10 11 lemma3 1200 $seed; done ) > work/rdr3_anneal_a.out 2>&1 &
( for seed in 0 1 2; do run 10 10 10 lemma4 1500 $seed; run 11 11 11 lemma4 1200 $seed; done ) > work/rdr3_anneal_b.out 2>&1 &
( for seed in 0 1 2; do run 10 10 10 edge 1500 $seed; run 10 10 20 edge 1000 $seed; run 20 10 10 edge 1000 $seed; run 10 20 10 edge 1000 $seed; done ) > work/rdr3_anneal_c.out 2>&1 &
( for seed in 0 1 2; do run 10 10 10 ten 1500 $seed; run 10 10 10 surplus 1500 $seed; run 12 11 10 cuts 1200 $seed; run 10 10 10 near 1200 $seed; done ) > work/rdr3_anneal_d.out 2>&1 &
wait
echo "all annealing ended"
