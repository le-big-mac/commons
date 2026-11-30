#!/bin/bash
# final.sh: the snippets, the tables, the fill values that come from commands, and the assembly (one process at a time)
cd /home/agent3/lean/lift-check/even/round20/r1064/
cp hc.out o-hc.txt; cp hc2.out o-hc2.txt
bash shortp.sh t_pairs-52.out > t_pairs-52.short
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B fmt.py
grep -v '^ENDTIME=\|^ERRSIZES=' fill.txt > fill.tmp; mv fill.tmp fill.txt
echo "ENDTIME=$(date -u +%H:%M)" >> fill.txt
echo "ERRSIZES=$(ls -l *.err | awk '{s+=$5} END {print NR " files `*.err`, " s " bytes in all"}')" >> fill.txt
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B assemble.py
