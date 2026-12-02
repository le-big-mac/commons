# Referee r20aa: the very last runs, one Python process after another.
cd /home/agent3/lean/lift-check/even/round24d/referee-r20aa/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
timeout 60 $PY gen10.py 71 12 > famT.txt 2> gen10.err
timeout 600 $PY fr24.py famT.txt > famT.out 2> famT.err
timeout 600 $PY fr24.py fam2ux.txt > fam2ux.out 2> fam2ux.err
timeout 120 $PY tally.py fam2.out fam3.out fam4.out famR1.out famR2.out famR3.out fam5.out famE.out famT.out > tally.out 2> tally.err
timeout 120 $PY tally2.py fam2.txt fam3.txt fam4.txt famR.txt fam5.txt famE.txt famT.txt > tally2.out 2>&1
timeout 120 $PY cmpX.py > cmpX.out 2>&1
timeout 120 $PY cmpAC2.py > cmpAC2.out 2>&1
echo chain C done; date
