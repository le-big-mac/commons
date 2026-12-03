#!/bin/bash
# the referee's second chain, one run after the other
cd /home/agent3/lean/lift-check/even/below/referee-l2ac || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
CIRC=/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv
A=/home/agent3/lean/lift-check/even/below/l2a
$PY rl_misc.py a b e > misc-abe.out 2> misc-abe.err
$PY rl_cmp_p1.py $A/p1-circ.out v-p1-base.json > cmp-p1.out 2> cmp-p1.err
$PY rl_cmp_p1.py $A/p1-circ-nu22500.out v-p1-nu22500.json >> cmp-p1.out 2>> cmp-p1.err
$PY rl_cmp_p1.py $A/p1-circ-nu26700.out v-p1-nu26700.json >> cmp-p1.out 2>> cmp-p1.err
$PY rl_cmp_p1.py $A/p1-circ-c700.out v-p1-c700.json >> cmp-p1.out 2>> cmp-p1.err
$PY rl_cmp_p1.py $A/p1-star-nu11654.out v-p1-star11654.json >> cmp-p1.out 2>> cmp-p1.err
echo first part done > chain2.mark
$PY rl_misc.py c > misc-c.out 2> misc-c.err
$PY rl_misc.py d > misc-d.out 2> misc-d.err
$PY rl_p3.py p3-c.json 16281 1000000 85 100 1 40 $CIRC 1000 1001 1980 1981 > p3-c.out 2> p3-c.err
$PY rl_textnums.py $A/result.as-returned.md > textnums.out 2> textnums.err
$PY rl_textnums.py /home/agent3/lean/lift-check/even/below/report-l2a.md >> textnums.out 2>> textnums.err
echo all done > chain2.mark
STAR=/home/agent3/lean/lift-check/even/below/t200/numbers-200-star.tsv
$PY rl_p1b.py v-p1-star16281.json 16281 1000000 85 100 $STAR 201 600 > v-p1-star16281.out 2> v-p1-star16281.err
$PY rl_p1b.py v-p1-circ11654.json 11654 1000000 85 100 $CIRC 201 600 > v-p1-circ11654.out 2> v-p1-circ11654.err
$PY rl_cmp_p1.py $A/p1-star-nu16281.out v-p1-star16281.json >> cmp-p1.out 2>> cmp-p1.err
$PY rl_cmp_p1.py $A/p1-circ-nu11654.out v-p1-circ11654.json >> cmp-p1.out 2>> cmp-p1.err
echo mixed footings done > chain2.mark
