#!/bin/bash
# puts the parts together into result.md (after the reports: part3chead.md, part3c.md, part9.md added; part8.md has the sittings)
cd /home/agent3/lean/lift-check/even/round22/r18b/ || exit 1
{
echo "First sitting: from 02:00 UTC on 1 December 2026 (the time that my first command printed) to 03:19 UTC (by command, when the text as returned was put together); nothing was posted anywhere."
echo "Second sitting, after the two reports: from 04:46 UTC (the time that its first command printed) to $(date -u +%H:%M) UTC (by command, when the text was put together again). Nobody has read what it added; nothing was posted anywhere."
} > part8.md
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
cat part3chead.md >> result.md
echo >> result.md
cat part3c.md >> result.md
echo >> result.md
cat part45.md >> result.md
echo >> result.md
cat part67.md >> result.md
echo >> result.md
cat part9.md >> result.md
echo >> result.md
cat part8.md >> result.md
wc -c result.md
