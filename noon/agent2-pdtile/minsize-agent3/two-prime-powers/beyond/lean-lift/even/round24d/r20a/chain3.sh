PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
cd /home/agent3/lean/lift-check/even/round24d/r20a/
$PY patch6.py > step-patch6.log 2>&1; echo "patch6 exit $?" >> chain3.log
$PY control1.py > control1-after.out 2> control1-after.err; echo "control1 exit $?" >> chain3.log
mv fam-rec2.txt.out fam-rec2-first.txt.out; rm -f fam-rec2.txt.done
$PY frame24.py fam-rec2.txt 780 > run-rec2b.log 2> run-rec2b.err; echo "rec2 exit $?" >> chain3.log
$PY frame24.py fam-f.txt 800 > run-f-2.log 2> run-f-2.err; echo "fam-f exit $?" >> chain3.log
date -u +%H:%M:%S >> chain3.log
