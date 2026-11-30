#!/bin/bash
# shortp.sh FILE: an output of t_pairs.py without the lines "P+" that repeat the numbers of the line above them
awk '{ if ($0 ~ / P\+ /) { split($0, a, "largest number of pairs met"); split(prev, b, "largest number of pairs met"); if (substr(a[2],1,30) != substr(b[2],1,30)) print $0 } else { print $0; prev = $0 } }' "$1"
