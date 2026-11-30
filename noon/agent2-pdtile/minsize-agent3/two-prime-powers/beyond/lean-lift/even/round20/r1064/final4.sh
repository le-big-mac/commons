#!/bin/bash
# final4.sh: after the third looks: only the count of error files and the time of these replacements are taken anew; every
# other fill value stays as it stands in fill.txt.
cd /home/agent3/lean/lift-check/even/round20/r1064/
grep -v '^ERRSIZES=\|^THIRDEND=' fill.txt > fill.tmp; mv fill.tmp fill.txt
echo "ERRSIZES=$(ls -l *.err | awk '{s+=$5} END {print NR " files `*.err`, " s " bytes in all"}')" >> fill.txt
echo "THIRDEND=$(date -u +%H:%M)" >> fill.txt
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B assemble2.py
