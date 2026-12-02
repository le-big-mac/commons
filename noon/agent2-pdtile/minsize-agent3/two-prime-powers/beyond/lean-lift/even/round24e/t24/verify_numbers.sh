#!/bin/bash
# T24: every number of four or more digits in the hand-written parts is looked up in the outputs of the programs;
# prints the numbers that stand in NO output (to be looked at one by one: they must be numbers quoted from a text)
cd /home/agent3/lean/lift-check/even/round24e/t24/
cat tables24.out a-*.out fast24.out > /dev/null 2>&1
for f in part0.md part1a.md part1b.md part2.md part3_tail.md part4.md part5.md part6.md part7.md part8.md; do
  [ -f $f ] || continue
  for x in $(grep -o '[0-9]\{4,\}' $f | sort -u); do
    if ! cat tables24.out a-*.out fast24.out | grep -q "\b$x\b"; then echo "$f: $x"; fi
  done
done
