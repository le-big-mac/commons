# Referee r20aa: the last runs, one Python process after another (never two at a time).
cd /home/agent3/lean/lift-check/even/round24d/referee-r20aa/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
timeout 60 $PY gen8.py 61 16 > fam5.txt 2> gen8.err
timeout 60 $PY gen9.py > famE.txt 2> gen9.err
timeout 700 $PY fr24.py famE.txt > famE.out 2> famE.err
timeout 700 $PY fr24.py fam5.txt > fam5.out 2> fam5.err
timeout 300 $PY y20b.py > y20-2.out 2> y20-2.err
(grep -E '^D0 |^D1 |^D2 |^D9 ' fam3.txt; grep -F "pattern (0, 1, 1)" fam2.txt; grep -E '^E0 |^E3 |^E6 ' famE.txt; grep -E '^RD0 ' famR.txt; grep -E "^X0:|^X3:" fam2.txt) > author-copy/cross.txt
(cd author-copy && rm -f cross.txt.out cross.txt.done && timeout 700 $PY frame24.py cross.txt 600 > cross.run 2> cross.err)
timeout 300 $PY v22chk.py 8 90 > v22-2.out 2> v22-2.err
timeout 700 $PY fr24.py ../r20a/fam-c.txt > famAC.out 2> famAC.err
timeout 120 $PY tally.py fam2.out fam3.out fam4.out famR1.out famR2.out famR3.out fam5.out famE.out > tally.out 2> tally.err
timeout 120 $PY tally.py famAC.out > tallyAC.out 2> tallyAC.err
timeout 120 $PY cmpAC.py > cmpAC.out 2>&1
timeout 120 $PY tally2.py fam2.txt fam3.txt fam4.txt famR.txt fam5.txt famE.txt > tally2.out 2>&1
echo chain B done; date
