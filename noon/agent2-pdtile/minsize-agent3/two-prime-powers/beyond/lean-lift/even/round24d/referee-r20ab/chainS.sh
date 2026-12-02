cd /home/agent3/lean/lift-check/even/round24d/referee-r20ab/
PY="flock -n py.lock bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY v22e.py 7 60 > out2-v22e.txt 2> err2-v22e.txt; echo "v22e exit $?" >> chainS.log
$PY run2.py in2-RD.txt > out2-RD.txt 2> err2-RD.txt; echo "RD exit $?" >> chainS.log
$PY run2.py ../referee-r20aa/fam2.txt ../referee-r20aa/famT.txt > out2-fam2T.txt 2> err2-fam2T.txt; echo "fam2T exit $?" >> chainS.log
$PY arith2.py > out2-arith.txt 2> err2-arith.txt; echo "arith2 exit $?" >> chainS.log
touch mainrun.done
