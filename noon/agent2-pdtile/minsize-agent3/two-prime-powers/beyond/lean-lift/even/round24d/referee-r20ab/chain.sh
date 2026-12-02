cd /home/agent3/lean/lift-check/even/round24d/referee-r20ab/
PY="flock -n py.lock bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY arith.py > out-arith.txt 2> err-arith.txt; echo "arith exit $?" >> chain.log
$PY mk3.py > out-mk3.txt 2> err-mk3.txt; echo "mk3 exit $?" >> chain.log
$PY cnt24.py in-three.txt > out-three.txt 2> err-three.txt; echo "three exit $?" >> chain.log
$PY cnt24.py in-red.txt > out-red.txt 2> err-red.txt; echo "red exit $?" >> chain.log
$PY sumsrch.py out-srch-seven-11.txt > sum-seven.txt 2> err-sum-seven.txt; echo "sum-seven exit $?" >> chain.log
$PY srch2.py five 21 300 > out-srch-five-21.txt 2> err-srch-five-21.txt; echo "five exit $?" >> chain.log
$PY srch2.py pairs 31 200 > out-srch-pairs-31.txt 2> err-srch-pairs-31.txt; echo "pairs exit $?" >> chain.log
$PY sumsrch.py out-srch-five-21.txt out-srch-pairs-31.txt > sum-five-pairs.txt 2> err-sum-five.txt; echo "sum-five exit $?" >> chain.log
