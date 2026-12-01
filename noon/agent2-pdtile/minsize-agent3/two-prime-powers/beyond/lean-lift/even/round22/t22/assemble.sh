#!/bin/bash
# T22: puts result.md together from the parts; the table of Theorem A22 is taken from tables22.out (the lines that begin with '|').
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
grep '^|' tables22.out > table.md
n=$(grep -c '^| (' table.md); test "$n" = "52" || { echo "table has $n rows"; exit 1; }
{
  sed "s/REVISED-END/$(date -u +%H:%M)/" part0.md; echo
  awk -v f=table.md '{ if ($0 == "TABLE") { while ((getline line < f) > 0) print line } else print }' part1.md; echo
  cat part2.md; echo
  cat part3.md; echo
  cat part4.md; echo
  cat part5.md; echo
  cat part6.md; echo
  cat part7.md; echo
  cat part8.md
} > result.md
grep -c 'TABLE' result.md; wc -c result.md
