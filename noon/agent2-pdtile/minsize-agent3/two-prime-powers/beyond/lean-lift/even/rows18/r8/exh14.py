"""Role R8: Statement N14++ exhaustively on Z_35 for given structures of 7.
For a structure of 7 (the sizes of the seven classes modulo 7 of fourteen elements, all seven occupied, so that the fourteen
are one full group at level 1 of 7) EVERY way to give the fourteen elements residues modulo 5 is gone through, one from
each orbit of the affine maps x -> ax + b of Z_5 and of the permutations of the classes of 7 of equal size (elements of
one class of 7 are interchangeable).  For each multiset A on Z_35 the assertions M1, M2 of test864.check14 are made:
  M1  if A has no live level of 5 (it misses a class modulo 5), every signing of N'(A) has fourteen equal signs;
  M2  if A meets all five classes modulo 5 and no class has six or more elements, every signing of N'(A) is bad at 5 or
      has fourteen equal signs.
It also counts the multisets WITH a class of six or more that have a signing of N' neither bad at 5 nor of fourteen equal signs.
usage: exh14.py SECONDS s1,s2,...,s7 [s1,...,s7 ...]"""
import sys, time, itertools
import numpy as np
from collections import Counter
import lib18, r8lib
secs = float(sys.argv[1]); t0 = time.time()
S = lib18.signs(14); SUMS = S.sum(axis=1, dtype=np.int64); alleq = np.zeros(len(S), dtype=bool); alleq[0] = True
MAPS = [(a, b) for a in range(1, 5) for b in range(5)]
for arg in sys.argv[2:]:
    sizes = tuple(int(x) for x in arg.split(','))
    assert len(sizes) == 7 and sum(sizes) == 14 and min(sizes) >= 1
    runs = []                      # (size, number of classes of 7 of that size), the sizes in the given order
    for s in sizes:
        if runs and runs[-1][0] == s: runs[-1][1] += 1
        else: runs.append([s, 1])
    per_run = [list(itertools.combinations_with_replacement(list(itertools.combinations_with_replacement(range(5), s)), c)) for s, c in runs]
    st = Counter(); stopped = False
    for choice in itertools.product(*per_run):
        st['assignments up to permutations of the classes of 7 of equal size'] += 1
        ok = True
        for a, b in MAPS[1:]:
            img = tuple(tuple(sorted(tuple(sorted((a * x + b) % 5 for x in blk)) for blk in run)) for run in choice)
            if img < choice: ok = False; break
        if not ok: continue
        asg = [blk for run in choice for blk in run]
        if time.time() - t0 > secs: stopped = True; break
        st['multisets counted (one from each orbit)'] += 1
        A = [r8lib.crt([x, t], [5, 7]) for t, blk in enumerate(asg) for x in blk]
        bad = np.zeros(len(S), dtype=bool)
        b5 = lib18.bad_at(A, 5, S); bad |= b5; bad |= lib18.bad_at(A, 7, S); bad |= lib18.bad_at(A, 35, S)
        Np = bad & (SUMS != 0)
        cl = Counter(x for blk in asg for x in blk)
        if len(cl) < 5:
            assert not (Np & ~alleq).any(), ('M1', A); st['without a live level of 5 (M1 asserted)'] += 1
        elif max(cl.values()) <= 5:
            assert not (Np & ~alleq & ~b5).any(), ('M2', A); st['with five classes of at most five (M2 asserted)'] += 1
            if (Np & ~b5).any(): st['   of them with fourteen equal signs in N\' and not bad at 5'] += 1
            st['   largest |N\'| among them'] = max(st['   largest |N\'| among them'], 2 * int(Np.sum()))
        else:
            st['with five classes, one of six or more (M2 says nothing)'] += 1
            if (Np & ~alleq & ~b5).any():
                st['   of them with a signing of N\' neither bad at 5 nor of fourteen equal signs'] += 1
                st['   least size of the largest class modulo 5 among those'] = min(st.get('   least size of the largest class modulo 5 among those', 99), max(cl.values()))
    print('structure of 7 %s on Z_35: %s' % (sizes, 'STOPPED BY THE CLOCK, not all assignments' if stopped else 'ALL assignments of residues modulo 5 gone through; no assertion failed'))
    for k, v in st.items(): print('   %s: %d' % (k, v))
    print('   %d seconds so far' % (time.time() - t0), flush=True)
