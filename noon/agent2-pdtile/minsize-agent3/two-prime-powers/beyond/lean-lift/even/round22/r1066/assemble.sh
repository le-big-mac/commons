#!/bin/bash
# R1066: puts result.md together from the parts (p3.md is made by mkp3.sh from the outputs)
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
date -u +"%Y-%m-%d %H:%M:%S UTC" > end-time.txt
: > result.md
for p in p0 p1 p1b p2 p2b p3 p4 p5 p6 p7; do cat $p.md >> result.md; case $p in p1|p2) ;; *) echo >> result.md;; esac; done
wc -c result.md; wc -w result.md
