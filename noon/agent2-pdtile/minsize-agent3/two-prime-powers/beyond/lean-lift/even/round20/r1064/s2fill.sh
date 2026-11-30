#!/bin/bash
# s2fill.sh: the sentence on the run s2 for part 3, made from its output
cd /home/agent3/lean/lift-check/even/round20/r1064/
header=$(grep '^K 10 pairs' s2-level1.out | sed 's/; best per modulus://')
per=$(grep '^   Z_' s2-level1.out | sed -E 's/^   (Z_[0-9]+): ([0-9]+) \(exact recount ([0-9]+) ([A-Z]+)\).*classes mod 3 (\(.*\))$/\1: \2 (exact recount \3 \4, classes modulo 3 \5)/' | paste -sd';' | sed 's/;/; /g')
rec=$(grep '^RECORD' s2-level1.out)
grep -v '^S2LINE=' fill.txt > fill.tmp; mv fill.tmp fill.txt
echo "S2LINE=its last lines: \"$header\"; best per modulus: $per; \"$rec\". $1" >> fill.txt
grep '^S2LINE=' fill.txt
