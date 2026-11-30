"""Role R8, ADDED AFTER THE REPORTS: the clause of mine in Lemma E864+ (3+) exhaustively on Z_35.
The clause comes down to this: twelve elements that are one full group at a level of 5 with the class sizes (6,2,2,1,1)
have N' empty.  Here EVERY multiset of twelve elements on Z_35 with the classes (6,2,2,1,1) modulo 5 is gone through,
one from each orbit of the permutations of the seven classes modulo 7 (badness at 5, at 7 and at 35 does not change
under such a permutation: a signing is bad at 35 exactly if the seven slices of the classes of 7 at a fifth root of
unity are equal): the 5 x 7 tables of numbers of elements with the row sums (6,2,2,1,1) and the columns in non-increasing
order.  ASSERTED for each: no signing outside sum 0 is bad at 5, 7 or 35.
For comparison the class sizes (6,3,1,1,1) are gone through too (there N' is not always empty: the number of tables
with N' not empty and the largest |N'| are printed; asserted: |N'| <= 6 there, Lemma N12).
usage: exh12.py SECONDS"""
import sys, time, itertools
import numpy as np
from collections import Counter
import lib18, r8lib
secs = float(sys.argv[1]); t0 = time.time()
S = lib18.signs(12); nz = S.sum(axis=1, dtype=np.int64) != 0
def vparts(rem, k, maxcol):
    if not any(rem): yield []; return
    if k == 0: return
    for col in itertools.product(*[range(x, -1, -1) for x in rem]):
        if not any(col) or (maxcol is not None and col > maxcol): continue
        for rest in vparts(tuple(a - b for a, b in zip(rem, col)), k - 1, col): yield [col] + rest
for sizes, empty in (((6, 2, 2, 1, 1), True), ((6, 3, 1, 1, 1), False)):
    st = Counter(); stopped = False
    for cols in vparts(sizes, 7, None):
        if time.time() - t0 > secs: stopped = True; break
        st['tables (multisets up to permutations of the classes of 7)'] += 1
        A = [r8lib.crt([t, j], [5, 7]) for j, col in enumerate(cols) for t in range(5) for _ in range(col[t])]
        assert len(A) == 12
        bad = lib18.bad_at(A, 5, S) | lib18.bad_at(A, 7, S) | lib18.bad_at(A, 35, S)
        k = 2 * int((bad & nz).sum())
        if empty: assert k == 0, ('the clause fails', A)
        else:
            assert k <= 6, A
            if k: st['tables with N\' not empty'] += 1; st['largest |N\'|'] = max(st['largest |N\'|'], k)
    print('twelve elements on Z_35 with the classes %s modulo 5: %s' % (sizes, 'STOPPED BY THE CLOCK, not all tables' if stopped else ('ALL tables gone through; ' + ('asserted for each: N\' is empty' if empty else 'asserted for each: |N\'| <= 6'))))
    for k, v in st.items(): print('   %s: %d' % (k, v))
    print('   %d seconds so far' % (time.time() - t0), flush=True)
