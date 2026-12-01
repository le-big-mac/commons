#!/bin/bash
# puts the parts together into result.md (the parts are written by hand; part3lines.md, part3b.md, part3named.md by mkpart3.py)
cd /home/agent3/lean/lift-check/even/round22/r18b/ || exit 1
echo "Sitting: from 02:00 UTC on 1 December 2026 (the time that my first command printed) to $(date -u +%H:%M) UTC (by command, when this text was put together). One sitting; nobody has read the text; nothing was posted anywhere." > part8.md
cat part0.md > result.md
echo >> result.md
cat part1.md >> result.md
echo >> result.md
cat part2.md >> result.md
echo >> result.md
cat part3head.md >> result.md
echo >> result.md
cat part3named.md >> result.md
cat part3lines.md >> result.md
cat part3z.md >> result.md
cat part3b.md >> result.md
echo >> result.md
cat part45.md >> result.md
echo >> result.md
cat part67.md >> result.md
echo >> result.md
cat part8.md >> result.md
wc -c result.md
