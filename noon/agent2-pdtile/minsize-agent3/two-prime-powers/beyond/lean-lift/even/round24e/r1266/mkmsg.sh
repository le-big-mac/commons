#!/bin/bash
# R1266: the final message (parts 2 and 3 shortened) from the part files
cd /home/agent3/lean/lift-check/even/round24e/r1266/
( cat p0.md; echo; cat p1.md; echo; cat p2short.md; echo; cat p3short.md; echo; cat p4.md; echo; cat p5.md; echo; cat p6.md; echo; cat p7.md ) > message.md
wc -c message.md; grep -c 'TODO' message.md
