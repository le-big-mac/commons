#!/bin/bash
# The runs of the revision after the reports, one after the other (one Python process at a time), each through the wrapper.
cd /home/agent3/lean/lift-check/even/round24e/r1086 || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
run() { out=$1; shift; $PY "$@" > $out.out 2> $out.err; }
B0=$(for b in 20 1460 1701 1704 2997 3430 3890 4293 4915 6815 7296 8020; do printf "%s,%s," $b $b; done | sed 's/,$//')
B25=$(grep '^BEST25 ' lift86-pairs25.out | cut -d' ' -f2)
BR=$(for b in 56620 69310 76330 81650 88128 110090 226479 230202 239375 299376 333155 374226; do printf "%s,%s," $b $b; done | sed 's/,$//')
BR8=$(for b in 56620 69310 76330 81650 88128 110090 226479 230202 239375 299376 333155 374226; do r=$((b % 8505)); printf "%s,%s," $r $r; done | sed 's/,$//')
BA=0,0,1,81,81,162,162,245,245,730,730,730,736,738,738,1460,1460,1465,2191,2675,2675,2920,2934,2934
# the referees' multisets, recounted
run pieces86-ref60576 pieces86.py 3645 $BA "referee r1086a's multiset:"
run pieces86-ref3192524 pieces86.py 467775 $BR "referee r1086b's twelve pairs:"
run pieces86-ref8505 pieces86.py 8505 $BR8 "the same twelve pairs modulo 8505:"
# the multisets of the text as returned, by the present forms of the programs
run pieces86-base pieces86.py 8505 $B0 "the coordinator's twelve pairs:"
run pieces86-best25 pieces86.py 42525 $B25 "the pairs with the class of fourteen (4,4,2,2,2) at 25:"
run lift86-eleven lift86.py eleven $B25 42525
B11=$(grep '^BEST11 ' lift86-eleven.out | cut -d' ' -f2)
run pieces86-best11 pieces86.py 467775 $B11 "the same with 11 (one class of four, ten of two):"
run over86-family over86.py family
run over86-multiset over86.py multiset 2 4 1 5
BO=$(grep '^MULTISET ' over86-multiset.out | cut -d' ' -f2)
run pieces86-over pieces86.py 3645 $BO "the multiset of the triple (j_X, v_6, a_Y, v_Z) = (2, 4, 1, 5), levels one higher:"
: > second86.out; : > second86.err
$PY second86.py 8505 $B0 pieces86-base.out >> second86.out 2>> second86.err
$PY second86.py 42525 $B25 pieces86-best25.out >> second86.out 2>> second86.err
$PY second86.py 467775 $B11 pieces86-best11.out >> second86.out 2>> second86.err
$PY second86.py 3645 $BO pieces86-over.out >> second86.out 2>> second86.err
$PY second86.py 3645 $BA pieces86-ref60576.out >> second86.out 2>> second86.err
$PY second86.py 467775 $BR pieces86-ref3192524.out >> second86.out 2>> second86.err
$PY second86.py 8505 $BR8 pieces86-ref8505.out >> second86.out 2>> second86.err
# Lemma F86 with clause (once): built triples, the family with both brackets, random triples
run t_iii86-built-81 t_iii86.py 81 1 1 built
run t_iii86-built-405 t_iii86.py 405 1 1 built
run t_iii86-family2 t_iii86.py 1215 1 1 family2
run t_iii86-405-126 t_iii86.py 405 126 8000
run t_iii86-135-125 t_iii86.py 135 125 8000
run t_iii86-81-122 t_iii86.py 81 122 8000
run t_iii86-1215-127 t_iii86.py 1215 127 4000
# Statement S15982 and Lemma S1086 on multisets of twenty-four elements
run t_s86-25-143-second t_s86.py 25 143 1000 second
run t_s86-5-141-heavy t_s86.py 5 141 1200 heavy
run t_s86-35-151-seven t_s86.py 35 151 500 seven
run t_s86-385-152-n14 t_s86.py 385 152 150 n14
run t_s86-35-147-any t_s86.py 35 147 500 any
run t_s86-25-144-heavy t_s86.py 25 144 600 heavy
run t_s86-35-142-heavy t_s86.py 35 142 500 heavy
run t_row86-83 t_row86.py 83 50
date -u +%H:%M > chainR.done
