#!/bin/bash
# R1066, after the reports: puts result.md together from the parts (p3.md from mkp3b.sh), writes the hash and the difference
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
date -u +"%Y-%m-%d %H:%M:%S UTC" > end-revision.txt
: > result.md
for p in p0 p1 p1b p1c p2 p2b p2c p3 p4 p5 p6 p7 p8; do cat $p.md >> result.md; case $p in p1|p1b|p2|p2b) ;; *) echo >> result.md;; esac; done
sha256sum result.md > result.after-referees.sha256
diff -u result.as-returned.md result.md > result.changes-after-referees.diff
wc -c result.md; wc -l result.changes-after-referees.diff; cat result.after-referees.sha256 | cut -c1-24; grep -c '@@' result.md
