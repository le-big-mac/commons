# runs one after the other (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24e/p24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY lists_again.py > lists_again.out 2> lists_again.err
for fam in 16-6-2-rec 16-6-2 14-8-2; do $PY build24p.py $fam > build-$fam.out 2> build-$fam.err; done
$PY below24p.py main 5 150 1 > below-main-5.out 2> below-main-5.err
for row in 16-6-2 14-8-2 12-10-2; do
  for p in 5 7; do
    $PY below24p.py $row $p 110 1 > below-$row-$p.out 2> below-$row-$p.err
  done
done
$PY pairs24p.py 15 120 p166 945 2835 seed=945:183,183,184,184,237,237,332,332,406,406,620,620,700,700,908,908 > t-p166-c16.out 2> t-p166-c16.err
date > chain2.done
