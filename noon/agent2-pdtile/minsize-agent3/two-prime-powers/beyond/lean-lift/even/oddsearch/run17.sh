#!/bin/bash
# The search for seventeen and nineteen elements (srchodd.py, fourth version), after the calibration on thirteen and
# fifteen.  Eight processes, one thread each, 2 GB each, SECS seconds.  usage: run17.sh SECS
cd ~/lean/lift-check/even/oddsearch
S=$1; PY="nice -n 10 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srchodd.py"
N19="2152150,4304300,636636,3435432,1384383,4183179,2335620,1458030,76560,3230010,4430925,1474830,3053655,3246810,700245,2550765,2121480,4708065,3015375"
$PY 17 171 $S 6000 17300 rand 1 255255 > r17-255255-a.out 2> r17-255255-a.err &
$PY 17 172 $S 12000 17300 rand 1 255255 > r17-255255-b.out 2> r17-255255-b.err &
$PY 17 173 $S 6000 17300 rand 1 765765 1276275 > r17-wide.out 2> r17-wide.err &
$PY 17 174 $S 8000 17300 rand 2 255255 > r17-255255-warm.out 2> r17-255255-warm.err &
$PY 19 191 $S 4000 65400 rand 1 255255 > r19-255255-a.out 2> r19-255255-a.err &
$PY 19 192 $S 6000 65400 rand 1 255255 > r19-255255-b.out 2> r19-255255-b.err &
$PY 19 193 $S 3000 65400 "seed=4849845:$N19" 1 255255 > r19-255255-seed.out 2> r19-255255-seed.err &
$PY 19 194 $S 3000 65500 "seed=4849845:$N19" 1 4849845 > r19-4849845-seed.out 2> r19-4849845-seed.err &
wait
date -u +%H:%M > run17.done
