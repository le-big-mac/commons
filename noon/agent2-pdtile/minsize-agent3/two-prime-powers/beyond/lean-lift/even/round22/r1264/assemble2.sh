#!/bin/bash
# R1264, after the reports: puts result.md together from the parts (the tables of part 3 (1) and (3) are those made from
# the outputs as returned by mk_tables.py: tables_pairs.md, tables_row.md, unchanged).
cd /home/agent3/lean/lift-check/even/round22/r1264/ || exit 1
{ cat part0.md; echo; cat part1.md; echo; echo; cat part2.md; echo; cat part3a.md; cat tables_pairs.md; cat part3b.md; cat tables_row.md; cat part3c.md; cat part3d.md; cat part3e.md; cat part3f.md; echo; cat part45.md; echo; cat part6.md; echo; cat part7.md; cat part8.md; } > result.md
wc -c result.md; grep -c '@@' result.md
