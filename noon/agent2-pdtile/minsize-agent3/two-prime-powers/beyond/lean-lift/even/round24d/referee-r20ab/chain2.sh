cd /home/agent3/lean/lift-check/even/round24d/referee-r20ab/
PY="flock -n py.lock bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY chk.py out-record.txt out-mine.txt out-mine-b.txt out-extra.txt out-three.txt out-red.txt > out-chk.txt 2> err-chk.txt; echo "chk exit $?" >> chain2.log
$PY selftest.py > out-selftest.txt 2> err-selftest.txt; echo "selftest exit $?" >> chain2.log
$PY wplus.py in-wplus.txt > out-wplus.txt 2> err-wplus.txt; echo "wplus exit $?" >> chain2.log
$PY srch3.py sevenu 41 200 > out-srch-sevenu-41.txt 2> err-srch-sevenu-41.txt; echo "sevenu exit $?" >> chain2.log
$PY sumsrch.py out-srch-sevenu-41.txt > sum-sevenu.txt 2> err-sum-sevenu.txt; echo "sum-sevenu exit $?" >> chain2.log
