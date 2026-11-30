#!/bin/bash
# final3.sh: after the second looks: the fill values that come from commands, and the assembly.  REVSTART, REVEND and the
# lines of the earlier runs stay as they stand in fill.txt.
cd /home/agent3/lean/lift-check/even/round20/r1064/
grep -v '^ERRSIZES=\|^LASTSTART=\|^LASTEND=\|^T828LINE=' fill.txt > fill.tmp; mv fill.tmp fill.txt
echo "ERRSIZES=$(ls -l *.err | awk '{s+=$5} END {print NR " files `*.err`, " s " bytes in all"}')" >> fill.txt
echo "LASTSTART=$(cut -c12-16 started-after-second-looks.txt)" >> fill.txt
echo "LASTEND=$(date -u +%H:%M)" >> fill.txt
echo "T828LINE=$(sed -n '2p' t_828.out); $(sed -n '3p' t_828.out); $(sed -n '4p' t_828.out); $(sed -n '5p' t_828.out | sed 's/^  //')." >> fill.txt
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B assemble2.py
