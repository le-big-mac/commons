#!/bin/bash
# R886: puts the parts together into result.md (no computing); the two times are read by command
cd /home/agent3/lean/lift-check/even/round22/r886/ || exit 1
cat part3-a.md part3-b.md part3-c.md part3-d-head.md part3-d-table.md part3-e.md part3-f.md part3-g.md part3-h.md > part3.md
START=$(cut -c12-16 start-time.txt); NOW=$(date -u +"%H:%M")
{ cat part0.md; echo; echo "The text was read, counted, proved and tested between $START UTC on 1 December 2026 (the time written by my first command into \`start-time.txt\`) and $NOW UTC (by command, when it was put together)."; echo; cat part1.md; echo; cat part2.md; echo; cat part3.md; echo; cat part4.md; echo; cat part5.md; echo; cat part6.md; echo; cat part7.md; } > result.md
wc -w result.md
