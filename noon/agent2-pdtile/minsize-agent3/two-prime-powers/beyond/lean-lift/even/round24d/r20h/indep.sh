#!/bin/bash
# R20h: a second count of the lines of the run files, by grep: family, multisets, heavy, and the four placements
cd /home/agent3/lean/lift-check/even/round24d/r20h/ || exit 1
for f in in noncong same ten eleven nine level2 notheavy seventeen mixed cross ref ten17 same25; do
  [ -f run-$f.out ] || continue
  echo "$f $(grep -c ': listB ' run-$f.out) heavy:$(grep -c ': listB (' run-$f.out) pi1:$(grep -c 'placement PuP' run-$f.out) pi2:$(grep -c 'placement bothpairsinside' run-$f.out) pi3:$(grep -c 'placement notcongruent' run-$f.out) pi4:$(grep -c 'placement bothpairssplit' run-$f.out)"
done > indep-counts.txt
cat indep-counts.txt
