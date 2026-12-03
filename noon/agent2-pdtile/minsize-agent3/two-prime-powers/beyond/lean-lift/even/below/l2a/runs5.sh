#!/bin/bash
# runs5.sh -- the fifth chain: a still finer scan between 1100 and 1200; every run of p3_consts.py once more after the
# last edit of its printed line (the constant of (U4) is printed, not "1/40"); the count of test 5.
cd /home/agent3/lean/lift-check/even/below/l2a/ || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY p2_families.py circ 16281 601 602 1110 1120 1130 1140 1150 1160 1170 1180 1190 > p2-scan3-circ.out 2> p2-scan3-circ.err
$PY x_scan.py p2-circ.out p2-far-circ.out p2-scan-circ.out p2-scan2-circ.out p2-scan3-circ.out > x-scan.out 2> x-scan.err
$PY p3_consts.py circ > p3-circ.out 2> p3-circ.err
$PY p3_consts.py star 11654 > p3-star-nu11654.out 2> p3-star-nu11654.err
$PY p3_consts.py star 16281 > p3-star-nu16281.out 2> p3-star-nu16281.err
$PY p3_consts.py circ 11654 > p3-circ-nu11654.out 2> p3-circ-nu11654.err
$PY p3_consts.py circ 22500 > p3-circ-nu22500.out 2> p3-circ-nu22500.err
$PY p3_consts.py circ 26700 > p3-circ-nu26700.out 2> p3-circ-nu26700.err
NU1M=30 $PY p3_consts.py circ 26700 > p3-circ-nu26700-u4.out 2> p3-circ-nu26700-u4.err
$PY p3_consts.py circ 32810 > p3-circ-nu32810.out 2> p3-circ-nu32810.err
UBARC=700 $PY p3_consts.py circ > p3-circ-c700.out 2> p3-circ-c700.err
awk '/formed,/ {for (i = 1; i <= NF; i++) if ($i == "formed,") {n += $(i-1); k += 1; f += $(i+1)}} END {print "test 5: " k " inequalities, formed " n " times in all, " f " failures"}' t5-claims.out > t5-count.out
sha256sum tail_lib.py hand_lib.py p1_rows.py p2_families.py p3_consts.py t1_table.py t2_other.py t3_single.py t4_plan_row.py t5_claims.py d_room.py x_scan.py > programs.sha256
echo done > runs5.done
