#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1086b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P placeref2.py > placeref2.out 2> placeref2.err
$P s5max.py > s5max.out 2> s5max.err
$P pairs25ref.py 0 140 same > pairs25ref-same.out 2> pairs25ref-same.err
$P pairs25ref.py 0 12 asis > pairs25ref-asis.out 2> pairs25ref-asis.err
$P rowtest.py heavy 101 200 > row-heavy.out 2> row-heavy.err
$P rowtest.py heavy25 102 200 > row-heavy25.out 2> row-heavy25.err
$P rowtest.py seven 103 120 > row-seven.out 2> row-seven.err
$P rowtest.py eleven 104 120 > row-eleven.out 2> row-eleven.err
$P rowtest.py small78 105 60 > row-small78.out 2> row-small78.err
$P rowtest.py small22 106 60 > row-small22.out 2> row-small22.err
$P rowtest.py small22b 107 60 > row-small22b.out 2> row-small22b.err
$P rowtest.py any 108 60 > row-any.out 2> row-any.err
$P unionstruct.py 14 25,7,11 1500 600 201 70 > us14-a.out 2> us14-a.err
$P unionstruct.py 14 5,7,11,13 1500 600 202 60 > us14-b.out 2> us14-b.err
$P unionstruct.py 14 25,49 1500 600 203 50 > us14-c.out 2> us14-c.err
$P unionstruct.py 16 25,7,11 1200 500 204 80 > us16-a.out 2> us16-a.err
$P unionstruct.py 16 5,7,11,13 1200 500 205 70 > us16-b.out 2> us16-b.err
$P unionstruct.py 16 25,49 1200 500 206 50 > us16-c.out 2> us16-c.err
date -u +%H:%M:%S > chainB.done
