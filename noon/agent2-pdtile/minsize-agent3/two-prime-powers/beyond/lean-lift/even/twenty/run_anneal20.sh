#!/bin/bash
# agent3, 30 November 2026.  One round of the pairs search for twenty elements: six processes, one thread each, low priority.
# usage: run_anneal20.sh   (from the folder twenty/; writes a20-*.out)
cd /home/agent3/lean/lift-check/even/twenty || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B annealpairs.py"
$PY 10 21 3300 30000 219190 free 2835  > a20-free-2835.out  2> a20-free-2835.err &
$PY 10 22 3300 30000 219190 free 8505  > a20-free-8505.out  2> a20-free-8505.err &
$PY 10 23 3300 30000 219190 free 14175 > a20-free-14175.out 2> a20-free-14175.err &
chain() { k=0; for s in "$@"; do k=$((k+1)); $PY 10 $((100 + $(echo $s | tr -d ,))) 660 20000 219000 $s 2835 > a20-split-$(echo $s | tr , -).out 2> a20-split-$(echo $s | tr , -).err; done; }
chain 8,1,1 6,2,2 5,5,0 7,3,0 10,0,0 &
chain 4,3,3 6,3,1 5,4,1 8,2,0 9,1,0 &
chain 4,4,2 5,3,2 7,2,1 6,4,0 &
wait
echo "round done: $(ls a20-*.out | wc -l) output files"
