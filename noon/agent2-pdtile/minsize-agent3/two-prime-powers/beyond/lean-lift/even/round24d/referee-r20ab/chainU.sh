cd /home/agent3/lean/lift-check/even/round24d/referee-r20ab/
PY="flock -n py.lock bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY mk4.py > out2-mk4.txt 2> err2-mk4.txt; echo "mk4 exit $?" >> chainU.log
$PY mk4b.py >> out2-mk4.txt 2>> err2-mk4.txt; echo "mk4b exit $?" >> chainU.log
$PY run2.py in2-iii.txt > out2-iii.txt 2> err2-iii.txt; echo "iii exit $?" >> chainU.log
