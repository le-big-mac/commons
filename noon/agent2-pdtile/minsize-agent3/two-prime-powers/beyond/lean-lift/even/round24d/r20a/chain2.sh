PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
cd /home/agent3/lean/lift-check/even/round24d/r20a/
$PY patch4.py > step-patch4.log 2>&1; echo "patch4 exit $?" >> chain2.log
$PY patch5.py > step-patch5.log 2>&1; echo "patch5 exit $?" >> chain2.log
$PY control1.py > control1-after.out 2> control1-after.err; echo "control1 exit $?" >> chain2.log
cp fam-record.txt fam-rec2.txt
$PY frame24.py fam-rec2.txt 780 > run-rec2.log 2> run-rec2.err; echo "rec2 exit $?" >> chain2.log
$PY gen3.py > step-gen3.log 2>&1; echo "gen3 exit $?" >> chain2.log
$PY frame24.py fam-f.txt 800 > run-f-1.log 2> run-f-1.err; echo "fam-f exit $?" >> chain2.log
$PY v22.py 150 12 > v22-12.out 2> v22-12.err; echo "v22b exit $?" >> chain2.log
$PY sums.py > sums.out 2> sums.err; echo "sums exit $?" >> chain2.log
date -u +%H:%M:%S >> chain2.log
