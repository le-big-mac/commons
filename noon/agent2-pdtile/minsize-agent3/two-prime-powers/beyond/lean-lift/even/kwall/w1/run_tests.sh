#!/bin/bash
# three queues, one process each (one thread each: the wrapper sets it); outputs test-q1.out, test-q2.out, test-q3.out
cd /home/agent3/lean/lift-check/even/kwall/w1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python"
( for m in ex6-9 ex6-15 ex6-27 ex8-9 ex8-15 ex10-9 ex6-45; do $PY test_w1.py $m 1; done > test-q1.out 2>&1 ) &
( for M in 45 135 105 315 225 75; do for n in 6 8 10; do $PY test_w1.py rnd-$M-$n 11 20000; done; done
  for M in 45 135 315 225; do $PY test_w1.py rnd-$M-12 12 4000; done
  for M in 45 225 315; do $PY test_w1.py rnd-$M-14 14 600; done ) > test-q2.out 2>&1 &
( for t in 9-6-6 27-6-6 45-6-6 135-6-6 315-6-6 45-6-8 135-8-8 45-6-10 135-6-10 45-10-10 315-10-10 225-10-12 45-12-12 45-4-6 45-2-10; do $PY test_w1.py pairs-$t 21 20000; done ) > test-q3.out 2>&1 &
wait
date > test-done.txt
