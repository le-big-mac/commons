#!/bin/bash
# Role J20: every program of this folder in order, one at a time, each through the wrapper (2 GB, one thread).
cd /home/agent3/lean/lift-check/even/roundj/j20/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY cnt20.py > cnt20-selftest.out 2> cnt20-selftest.err
for f in lists20 count20 rows44 names20 quotes20 sums20 rowsb20 third20 given20 stmts20 words20 eq20 mult20 look3 assemble20; do
  $PY $f.py > $f.out 2> $f.err
  echo "$f: exit $?; error file $(wc -c < $f.err) bytes"
done
