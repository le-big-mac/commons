#!/bin/bash
# runs3.sh -- the third chain, after the second form of hand_lib.py: (1) the runs of the proof once more with the last
# form of every program (the outputs of the first runs are kept in first-runs/ and compared, the seconds taken out);
# (2) the tests of part (P3) again; (3) the scan of the heavy families; (4) part 7.  One program after the other.
cd /home/agent3/lean/lift-check/even/below/l2a/ || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
test ! -e first-runs && mkdir first-runs
for f in t1-circ p1-circ p2-circ; do cp -p $f.out first-runs/$f.out; done
for f in t2-all-a t2-all-b t2-all-c t2-grid t3-circ p3-star-nu11654 p3-circ-nu22500 p3-circ-nu32810 p1-circ-c500 p2-circ-c500 p3-circ-c500; do
  mv $f.out first-runs/$f.out; rm -f $f.err; done
$PY t1_table.py circ 18 200 > t1-circ.out 2> t1-circ.err
$PY p1_rows.py circ 16281 201 600 > p1-circ.out 2> p1-circ.err
$PY p2_families.py circ 16281 601 602 603 604 > p2-circ.out 2> p2-circ.err
for f in t1-circ p1-circ p2-circ; do
  if diff <(sed -E 's/[0-9]+\.[0-9] s//g' first-runs/$f.out) <(sed -E 's/[0-9]+\.[0-9] s//g' $f.out) > /dev/null; then echo "$f.out: equal to the first run but for the seconds"; else echo "$f.out: DIFFERS from the first run"; fi
done > runs3.cmp
$PY p3_consts.py star 11654 > p3-star-nu11654.out 2> p3-star-nu11654.err
$PY p3_consts.py circ 22500 > p3-circ-nu22500.out 2> p3-circ-nu22500.err
$PY p3_consts.py circ 26700 > p3-circ-nu26700.out 2> p3-circ-nu26700.err
$PY p3_consts.py circ 32810 > p3-circ-nu32810.out 2> p3-circ-nu32810.err
$PY t2_other.py circ 16281 all 601 602 603 604 605 606 607 608 609 610 611 612 613 614 615 616 617 618 619 620 650 651 700 701 800 801 1000 1001 > t2-all.out 2> t2-all.err
$PY t2_other.py circ 16281 grid 1500 1501 2000 2001 3000 3001 3800 3801 4042 4043 6000 6001 10000 10001 > t2-grid.out 2> t2-grid.err
$PY t2_other.py circ 16281 mixed 1980 1981 1982 4042 4043 > t2-mixed.out 2> t2-mixed.err
$PY p2_families.py circ 16281 601 602 700 800 900 1000 1100 1200 1300 1400 1500 1600 1700 1800 1900 2000 2100 2200 2300 2400 2500 2600 2700 2800 2900 3000 3100 3200 3300 3400 3500 3600 3700 3800 3900 4000 > p2-scan-circ.out 2> p2-scan-circ.err
UBARC=700 $PY p1_rows.py circ 16281 201 600 > p1-circ-c700.out 2> p1-circ-c700.err
UBARC=700 $PY p2_families.py circ 16281 601 602 > p2-circ-c700.out 2> p2-circ-c700.err
UBARC=700 $PY p3_consts.py circ > p3-circ-c700.out 2> p3-circ-c700.err
$PY t3_single.py circ 16281 20000 100000 1000000 > t3-circ.out 2> t3-circ.err
$PY t2_other.py circ 16281 all 1980 1981 > t2-all-1980.out 2> t2-all-1980.err
sha256sum tail_lib.py hand_lib.py p1_rows.py p2_families.py p3_consts.py t1_table.py t2_other.py t3_single.py d_room.py > programs.sha256
echo done > runs3.done
