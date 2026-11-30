#!/bin/bash
# final2.sh: after the reports: the fill values that come from commands, and the assembly (one process at a time)
cd /home/agent3/lean/lift-check/even/round20/r1064/
grep -v '^ERRSIZES=\|^REVSTART=\|^REVEND=\|^MAXWP=\|^E1LINE=\|^E824LINE=\|^E4LINE=\|^U10LINE2=\|^H435LINE=\|^N736LINE=\|^H37LINE=\|^H38LINE=' fill.txt > fill.tmp; mv fill.tmp fill.txt
echo "MAXWP=536" >> fill.txt
echo "ERRSIZES=$(ls -l *.err | awk '{s+=$5} END {print NR " files `*.err`, " s " bytes in all"}')" >> fill.txt
echo "REVSTART=$(cut -c12-16 started-after-referees.txt)" >> fill.txt
echo "REVEND=$(date -u +%H:%M)" >> fill.txt
echo "E1LINE=$(sed -n '1p' t_e-e1-81.out) By case: $(sed -n '2p' t_e-e1-81.out | sed 's/^  by case: //')." >> fill.txt
echo "E824LINE=$(sed -n '1p' t_e-e824-82.out)" >> fill.txt
echo "E4LINE=$(sed -n '1p' t_e-e4-83.out)$(sed -n '2p' t_e-e4-83.out | sed 's/^  /; /')$(sed -n '3p' t_e-e4-83.out | sed 's/^  /; /')." >> fill.txt
echo "U10LINE2=$(sed -n '1p' t_u10-72.out); $(sed -n '2p' t_u10-72.out)." >> fill.txt
echo "H435LINE=$(sed -n '1p' t_s-h4-35.out)." >> fill.txt
echo "N736LINE=$(sed -n 1p t_s-n7-36.out)." >> fill.txt
echo "H37LINE=$(sed -n 1p t_s-heavy-37.out)." >> fill.txt
echo "H38LINE=$(sed -n 1p t_s-heavy-38.out | cut -d";" -f1); the largest N′(B) outside (4,4,4,4,4) in it: $(grep -F "largest N'  " t_s-heavy-38.out | grep -v "(4, 4, 4, 4, 4)" | sort -t: -k2 -n -r | head -1 | sed -E "s/.*met, (\([0-9, ]+\)) *: *([0-9]+) .*/\2 under \1/")" >> fill.txt
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B assemble2.py
