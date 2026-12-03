#!/bin/bash
# runs4.sh -- the fourth chain: the last edit of p3_consts.py ((U0)) and of hand_lib.py (NU1M), then every run of
# p3_consts.py again; the finer scan; tests 5 and 6; part 7 (nu = 0.0267, the two mixed footings).
# One program after the other.
cd /home/agent3/lean/lift-check/even/below/l2a/ || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY edit_text1.py > edit_text1.out 2> edit_text1.err
$PY edit_p3b.py > edit_p3b.out 2> edit_p3b.err
$PY p3_consts.py circ > p3-circ.out 2> p3-circ.err
$PY p3_consts.py star 11654 > p3-star-nu11654.out 2> p3-star-nu11654.err
$PY p3_consts.py circ 22500 > p3-circ-nu22500.out 2> p3-circ-nu22500.err
$PY p3_consts.py circ 26700 > p3-circ-nu26700.out 2> p3-circ-nu26700.err
NU1M=30 $PY p3_consts.py circ 26700 > p3-circ-nu26700-u4.out 2> p3-circ-nu26700-u4.err
$PY p3_consts.py circ 32810 > p3-circ-nu32810.out 2> p3-circ-nu32810.err
UBARC=700 $PY p3_consts.py circ > p3-circ-c700.out 2> p3-circ-c700.err
$PY d_room.py circ > d-room-circ.out 2> d-room-circ.err
$PY p2_families.py circ 16281 601 602 1210 1220 1230 1240 1250 1260 1270 1280 1290 1300 1310 1320 1330 1340 1350 1360 1370 1380 1390 1400 1410 1420 1430 1440 1450 1460 1470 1480 1490 1500 1510 1520 1530 1540 1550 1560 1570 1580 1590 > p2-scan2-circ.out 2> p2-scan2-circ.err
$PY x_scan.py p2-circ.out p2-far-circ.out p2-scan-circ.out p2-scan2-circ.out > x-scan.out 2> x-scan.err
$PY t4_plan_row.py > t4-plan.out 2> t4-plan.err
$PY t5_claims.py 601 602 603 604 700 701 1000 1001 1980 1981 2000 2001 4042 4043 6000 6001 10000 10001 > t5-claims.out 2> t5-claims.err
$PY p1_rows.py circ 26700 201 600 > p1-circ-nu26700.out 2> p1-circ-nu26700.err
$PY p1_rows.py star 16281 201 600 > p1-star-nu16281.out 2> p1-star-nu16281.err
$PY p2_families.py star 16281 601 602 > p2-star-nu16281.out 2> p2-star-nu16281.err
$PY p3_consts.py star 16281 > p3-star-nu16281.out 2> p3-star-nu16281.err
$PY p1_rows.py circ 11654 201 600 > p1-circ-nu11654.out 2> p1-circ-nu11654.err
$PY p2_families.py circ 11654 601 602 > p2-circ-nu11654.out 2> p2-circ-nu11654.err
$PY p3_consts.py circ 11654 > p3-circ-nu11654.out 2> p3-circ-nu11654.err
cp -p p2-circ.out first-runs/p2-circ.second-run.out
$PY p2_families.py circ 16281 601 602 603 604 > p2-circ.out 2> p2-circ.err
if diff <(sed -E 's/[0-9]+\.[0-9] s//g' first-runs/p2-circ.second-run.out) <(sed -E 's/[0-9]+\.[0-9] s//g' p2-circ.out) > /dev/null; then echo "p2-circ.out after the last edit of hand_lib.py: equal to the run before but for the seconds"; else echo "p2-circ.out: DIFFERS from the run before"; fi > runs4.cmp
sha256sum tail_lib.py hand_lib.py p1_rows.py p2_families.py p3_consts.py t1_table.py t2_other.py t3_single.py t4_plan_row.py t5_claims.py d_room.py x_scan.py > programs.sha256
echo done > runs4.done
