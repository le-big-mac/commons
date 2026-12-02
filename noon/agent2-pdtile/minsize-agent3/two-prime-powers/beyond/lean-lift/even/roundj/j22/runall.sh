#!/bin/bash
# Runs every program of this folder in order, ONE at a time, each through the wrapper; writes the seconds of each to runall.log.
cd /home/agent3/lean/lift-check/even/roundj/j22/ || exit 1
: > runall.log
for p in selftest record recount rules22 quotes words22 sums22 search22 look3; do
  s=$(date +%s.%N)
  bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B $p.py > $p.out 2> $p.err
  rc=$?
  e=$(date +%s.%N)
  printf "%s rc=%s seconds=%.1f errbytes=%s\n" $p $rc $(echo "$e - $s" | bc) $(stat -c %s $p.err) >> runall.log
done
cat runall.log
