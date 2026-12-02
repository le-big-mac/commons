# Referee: (1) the hand explanation of the 1152 and the 864 of Remark 7 (c), as sets;
# (2) plain exact recounts of the other multisets that part 3 prints with a "fast count";
# (3) the check of chk_first_form (m <= 2 o for 3-splits with a class of odd size), with my own tables.
import sys, time
import numpy as np
from math import comb
import refcount as rc
import importlib.util

spec = importlib.util.spec_from_file_location('reflists_mod', 'reflists_tables.py')
tb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tb)


def plain(B, n, label, expect):
    t0 = time.time()
    bad = None
    for d, mark in rc.bad24(B, n):
        bad = mark if bad is None else (bad | mark)
    tot = int(bad.sum())
    print('%s: Z_%d: %d bad signings (the text: %d: %s); first split %s; %d seconds'
          % (label, n, tot, expect, 'EQUAL' if tot == expect else 'DIFFERENT', rc.split3(B, n)[:2], time.time() - t0), flush=True)
    assert tot == expect


def gain(B, n, label, big, others, want):
    """signings bad at a divisor with 25 against those bad at a divisor without 25"""
    old = np.zeros(1 << 24, dtype=bool)
    new = np.zeros(1 << 24, dtype=bool)
    at25 = None
    for d, mark in rc.bad24(B, n):
        if d % 25 == 0:
            new |= mark
            if d == 25:
                at25 = mark.copy()
        else:
            old |= mark
    g = new & ~old
    # the set of the hand explanation
    cl5 = {}
    for k, b in enumerate(B):
        cl5.setdefault(b % 5, []).append(k)
    bigc = [c for c in cl5 if len(cl5[c]) == big]
    assert len(bigc) == 1
    sub = {}
    for k in cl5[bigc[0]]:
        sub.setdefault(B[k] % 25, []).append(k)
    assert len(sub) == 5, sub
    desc = np.ones(1 << 24, dtype=bool)
    ss = [rc.class_sum24(24, idx) for idx in sub.values()]
    for s in ss[1:]:
        desc &= (s == ss[0])
    desc &= (ss[0] != 0)
    for c in cl5:
        if c != bigc[0]:
            assert len(set(B[k] % 25 for k in cl5[c])) == 1
            desc &= (rc.class_sum24(24, cl5[c]) == 0)
    print('%s: Z_%d: classes modulo 5 have %s elements; the class of %d has the subclasses %s modulo 25' % (
        label, n, sorted(len(v) for v in cl5.values()), big, sorted(len(v) for v in sub.values())))
    print('   bad at a divisor with 25 and at none without: %d (the text: %d); bad at 25 itself outside sum 0: %d; the set of the hand explanation (equal subclass sums other than 0 in the large class, sum 0 on each other class modulo 5): %d signings; the three sets are EQUAL: %s'
          % (int(g.sum()), want, int((at25 & ~old).sum()), int(desc.sum()), bool((g == desc).all() and (g == (at25 & ~old)).all())), flush=True)
    assert int(g.sum()) == want and (g == desc).all()


if __name__ == '__main__':
    gain([2679, 2679, 4618, 4618, 10208, 10208, 13125, 13125, 18253, 18253, 25048, 25048, 27028, 27028, 29413, 29413, 31104, 31104, 31350, 31350, 34026, 34026, 39852, 39852],
         42525, 'the text\'s (12,10,2), twelve pairs', 12, None, 1152)
    gain([1243, 1513, 2679, 2679, 5832, 5832, 9748, 10018, 10208, 16543, 17016, 17016, 21628, 21628, 21630, 21630, 29413, 31104, 31104, 35723, 37918, 39855, 39855, 42058],
         42525, 'the text\'s (12,10,2), the walk\'s multiset', 12, None, 1152)
    gain([3178, 3178, 3651, 3651, 4401, 4401, 7779, 7779, 12879, 12879, 14338, 14338, 16048, 16048, 17550, 17550, 22358, 22358, 40827, 40827, 41068, 41068, 41802, 41802],
         42525, 'the text\'s (14,8,2)', 10, None, 864)
    plain([732, 732, 783, 783, 2189, 2189, 3186, 3186, 5187, 5187, 6240, 6240, 6319, 6319, 6561, 6561, 6634, 6634, 6810, 6810, 6949, 6949, 8268, 8268], 8505, 'build24p, row 16-6-2, first family', 3175892)
    plain([2, 2, 549, 549, 552, 552, 711, 711, 996, 996, 1218, 1218, 1297, 1297, 1860, 1860, 2100, 2100, 2724, 2724, 4132, 4132, 6967, 6967], 8505, 'build24p, row 16-6-2, X = 3*T16', 3169500)
    plain([2, 2, 291, 291, 381, 381, 894, 894, 1297, 1297, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610, 4132, 4132, 4132, 4132, 6967, 6967], 8505, 'build24p, row 14-8-2, X = 3*T14', 3154476)
    plain([45826, 45826, 116202, 116202, 117603, 117603, 138825, 144075, 144075, 159401, 159401, 185604, 185604, 210579, 210579, 216600, 261378, 261378, 269802, 284727, 284727, 347577, 447825, 447825],
          467775, 'below-main-5: the main row\'s record reduced modulo 93555, lifted', 3205822)
    plain([4062, 22647, 45826, 45826, 117603, 117603, 138825, 159401, 159401, 185604, 185604, 210579, 210579, 216600, 237630, 260715, 261378, 261378, 269802, 331185, 347577, 354270, 378282, 396867],
          467775, 'belowq-main-5: the record found again', 3206110)
    # chk_first_form with my tables
    cnt = 0
    for o in (tb.o16, tb.o14):
        for s in o:
            if len(s) > 1 and any(c % 2 for c in s):
                mm = 1
                for c in s:
                    mm *= tb.b[c]
                assert mm <= 2 * o[s], (s, mm, o[s])
                cnt += 1
    print('m <= 2 o for each of the %d 3-splits of sixteen and fourteen elements with a class of odd size (my tables; the author\'s 48 include twelve of twelve elements)' % cnt)
    print('refmisc.py: no assertion failed')
