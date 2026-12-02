#!/bin/bash
# R1266: put the text together (result.md) from its parts; part 3 from the outputs.  After the second looks the time
# goes to end-last.txt (end-time.txt and end-revision.txt are left as they were)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
./mkp3.sh > p3.md
date -u +%H:%M > end-last.txt
( cat p0.md; echo; cat p1.md; echo; cat p2.md; echo; cat p3.md; echo; cat p4.md; echo; cat p5.md; echo; cat p6.md; echo; cat p7.md; echo; cat p8.md ) > result.md
wc -c result.md
