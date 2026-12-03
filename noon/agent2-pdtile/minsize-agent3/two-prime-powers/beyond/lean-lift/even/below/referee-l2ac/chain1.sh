#!/bin/bash
# the referee's runs for part 7, one after the other (never two at a time)
cd /home/agent3/lean/lift-check/even/below/referee-l2ac || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
CIRC=/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv
STAR=/home/agent3/lean/lift-check/even/below/t200/numbers-200-star.tsv
# (P2), part A only, and (P3) constants: short
$PY rl_p2.py v-p2-base.json 16281 1000000 1 40 85 100 $CIRC > v-p2-base.out 2> v-p2-base.err
$PY rl_p2.py v-p2-nu22500.json 22500 1000000 1 40 85 100 $CIRC > v-p2-nu22500.out 2> v-p2-nu22500.err
$PY rl_p2.py v-p2-nu25000.json 1 40 1 40 85 100 $CIRC > v-p2-nu25000.out 2> v-p2-nu25000.err
$PY rl_p2.py v-p2-nu26700.json 26700 1000000 3 100 85 100 $CIRC > v-p2-nu26700.out 2> v-p2-nu26700.err
$PY rl_p2.py v-p2-nu26791.json 26791 1000000 3 100 85 100 $CIRC > v-p2-nu26791.out 2> v-p2-nu26791.err
$PY rl_p2.py v-p2-nu26792.json 26792 1000000 3 100 85 100 $CIRC > v-p2-nu26792.out 2> v-p2-nu26792.err
$PY rl_p2.py v-p2-nu26800.json 26800 1000000 3 100 85 100 $CIRC > v-p2-nu26800.out 2> v-p2-nu26800.err
$PY rl_p2.py v-p2-nu32810.json 32810 1000000 1 40 85 100 $CIRC > v-p2-nu32810.out 2> v-p2-nu32810.err
$PY rl_p2.py v-p2-c700.json 16281 1000000 1 40 7 1 $CIRC > v-p2-c700.out 2> v-p2-c700.err
$PY rl_p2.py v-p2-c701.json 16281 1000000 1 40 701 100 $CIRC > v-p2-c701.out 2> v-p2-c701.err
$PY rl_p2.py v-p2-c702.json 16281 1000000 1 40 702 100 $CIRC > v-p2-c702.out 2> v-p2-c702.err
$PY rl_p2.py v-p2-star11654.json 11654 1000000 1 40 85 100 $STAR > v-p2-star11654.out 2> v-p2-star11654.err
$PY rl_p2.py v-p2-star16281.json 16281 1000000 1 40 85 100 $STAR > v-p2-star16281.out 2> v-p2-star16281.err
$PY rl_p2.py v-p2-circ11654.json 11654 1000000 1 40 85 100 $CIRC > v-p2-circ11654.out 2> v-p2-circ11654.err
$PY rl_p3.py v-p3-nu22500.json 22500 1000000 85 100 1 40 $CIRC > v-p3-nu22500.out 2> v-p3-nu22500.err
$PY rl_p3.py v-p3-nu25000.json 1 40 85 100 1 40 $CIRC > v-p3-nu25000.out 2> v-p3-nu25000.err
$PY rl_p3.py v-p3-nu26700.json 26700 1000000 85 100 3 100 $CIRC > v-p3-nu26700.out 2> v-p3-nu26700.err
$PY rl_p3.py v-p3-nu32810.json 32810 1000000 85 100 1 40 $CIRC > v-p3-nu32810.out 2> v-p3-nu32810.err
$PY rl_p3.py v-p3-c700.json 16281 1000000 7 1 1 40 $CIRC > v-p3-c700.out 2> v-p3-c700.err
$PY rl_p3.py v-p3-star11654.json 11654 1000000 85 100 1 40 $STAR > v-p3-star11654.out 2> v-p3-star11654.err
$PY rl_p3.py v-p3-star16281.json 16281 1000000 85 100 1 40 $STAR > v-p3-star16281.out 2> v-p3-star16281.err
$PY rl_p3.py v-p3-circ11654.json 11654 1000000 85 100 1 40 $CIRC > v-p3-circ11654.out 2> v-p3-circ11654.err
echo short runs done > chain1.mark
# (P1): about a minute each
$PY rl_p1b.py v-p1-base.json 16281 1000000 85 100 $CIRC 201 600 > v-p1-base.out 2> v-p1-base.err
$PY rl_p1b.py v-p1-nu22500.json 22500 1000000 85 100 $CIRC 201 600 > v-p1-nu22500.out 2> v-p1-nu22500.err
$PY rl_p1b.py v-p1-nu25000.json 1 40 85 100 $CIRC 201 600 > v-p1-nu25000.out 2> v-p1-nu25000.err
$PY rl_p1b.py v-p1-nu26700.json 26700 1000000 85 100 $CIRC 201 600 > v-p1-nu26700.out 2> v-p1-nu26700.err
$PY rl_p1b.py v-p1-c700.json 16281 1000000 7 1 $CIRC 201 600 > v-p1-c700.out 2> v-p1-c700.err
$PY rl_p1b.py v-p1-star11654.json 11654 1000000 85 100 $STAR 201 600 > v-p1-star11654.out 2> v-p1-star11654.err
$PY rl_p1b.py v-p1-star16281.json 16281 1000000 85 100 $STAR 201 600 > v-p1-star16281.out 2> v-p1-star16281.err
$PY rl_p1b.py v-p1-circ11654.json 11654 1000000 85 100 $CIRC 201 600 > v-p1-circ11654.out 2> v-p1-circ11654.err
echo all done > chain1.mark
