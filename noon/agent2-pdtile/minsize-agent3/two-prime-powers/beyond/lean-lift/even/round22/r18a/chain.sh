#!/bin/bash
# usage: chain.sh NAME 'args of run 1' 'args of run 2' ...   (runs fam22.py one after the other; one process at a time)
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
name=$1; shift
k=0
for a in "$@"; do
  k=$((k+1))
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fam22.py $a > fam-$name-$k.out 2> fam-$name-$k.err
  echo "args: $a" >> fam-$name-$k.out
done
