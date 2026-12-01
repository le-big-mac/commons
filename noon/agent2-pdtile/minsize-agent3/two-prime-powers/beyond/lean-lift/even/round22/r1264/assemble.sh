#!/bin/bash
# R1264: puts result.md together from the parts and the tables made from the outputs.
cd /home/agent3/lean/lift-check/even/round22/r1264/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mk_tables.py > tables.all.md || exit 1
awk '/^@@SPLIT@@$/ {exit} {print}' tables.all.md > tables_pairs.md
awk 'f {print} /^@@SPLIT@@$/ {f=1}' tables.all.md > tables_row.md
awk 'NR<=4 {print; next} NF {printf "%s ", $0} END {print ""}' part0.md > part0.one.md
{ cat part0.one.md; echo; cat part1.md; echo; echo; cat part2.md; echo; cat part3a.md; cat tables_pairs.md; cat part3b.md; cat tables_row.md; cat part3c.md; cat part3d.md; cat part3e.md; echo; cat part45.md; echo; cat part6.md; echo; cat part7.md; } > result.md
wc -c result.md
