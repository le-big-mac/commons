#!/bin/bash
# Runs the programs of this folder in order, one at a time (role J18).  Each writes NAME.out and NAME.err.
cd /home/agent3/lean/lift-check/even/roundj/j18 || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for p in quotes multisets pick; do $PY $p.py > $p.out 2> $p.err; done
$PY count18.py counted.json > count18.out 2> count18.err
E=/home/agent3/lean/lift-check/even
{ echo "times of files, by command (UTC):"; for f in $E/round19/t18/result.final.md $E/rows18/r10/result.as-returned.md $E/rows18/r14a/result.as-returned.md $E/rows18/r8/result.as-returned.md $E/roundj/j18/result.as-returned.md $E/roundj/j18/result.as-at-second-look.md; do TZ=UTC date -r $f "+%H:%M UTC on %-d %B %Y  $f"; done; } > times.out 2> times.err
for p in rules18 values18 names betas claims sums seconds lemmas18 row18 extra boxsame chain twoway search18 seven t15sum; do $PY $p.py > $p.out 2> $p.err; done
$PY numcheck.py > numcheck.out 2> numcheck.err
$PY phrases.py > phrases.out 2> phrases.err
$PY assemble.py > assemble.out 2> assemble.err
$PY assemble.py > assemble.out 2> assemble.err
for f in *.err; do if [ -s $f ]; then echo "NOT EMPTY: $f"; fi; done
grep -h '^RESULT' *.out
