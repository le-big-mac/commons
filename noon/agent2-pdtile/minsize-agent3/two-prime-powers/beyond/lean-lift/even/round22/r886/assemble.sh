#!/bin/bash
# R886: puts the parts together into result.md (no computing); the times of the text as returned and of the revision are fixed, the times of the last replacements are read by command
cd /home/agent3/lean/lift-check/even/round22/r886/ || exit 1
cat part3-a.md part3-b.md part3-c.md part3-d-head.md part3-d-table.md part3-e.md part3-f.md part3-g.md part3-h.md part3-add.md part3-add2.md part3-add2b.md part3-add3.md > part3.md
START3=$(cut -c12-16 start-last.txt); NOW=$(date -u +"%H:%M")
{ cat part0.md; echo; echo "The text as returned was read, counted, proved and tested between 02:02 UTC on 1 December 2026 (the time written by my first command into \`start-time.txt\`) and 03:12 UTC (by command, when it was put together). It was revised after the two reports between 04:20 UTC (the time written by my first command of the revision into \`start-revision.txt\`) and 04:45 UTC (by command, when the revised text was put together). The last replacements, after the two second looks, were made between $START3 UTC (the time written by my first command into \`start-last.txt\`) and $NOW UTC (by command, when they were applied)."; echo; cat part1.md part1-add.md; echo; cat part2.md part2-add.md; echo; cat part3.md; echo; cat part4.md; echo; cat part5.md; echo; cat part6.md; echo; cat part7.md; echo; cat part8.md part8-last.md; } > result.md
wc -w result.md
