r"""R10: (i) Lemma W (2), Lemma S and the sum of Theorem R ASSERTED on every multiset of eighteen elements of Z_15 with classes (10,4,4)
modulo 3 (24711 matrices up to the symmetries of the counts; the counts by the formulas of z15.py); (ii) the formulas of z15.py
against the exact counts of an.pieces (lib18, from the definition) on random matrices; (iii) an.pieces against the third referee's
rcount.parts (another counter, another author) on multisets of several kinds."""
import sys, numpy as np
from collections import defaultdict
import z15, an, rcount, t_row2
SB = {(4, 4, 4, 4, 2): 82, (6, 4, 4, 2, 2): 122, (6, 6, 2, 2, 2): 140, (8, 4, 2, 2, 2): 130, (10, 2, 2, 2, 2): 140}
seen = set(); n = 0; mx = defaultdict(int); allc = []
for cols in z15.cols_multisets(z15.ROW, 5):
    sw = tuple(sorted((c[0], c[2], c[1]) for c in cols)); key = min(tuple(cols), sw)
    if key in seen: continue
    seen.add(key); n += 1; allc.append(cols)
    N5, S, SnotN = z15.counts(cols); s = tuple(sorted((sum(c) for c in cols), reverse=True))
    assert S <= 170, (cols, S)
    if s in SB: assert S <= SB[s], (cols, S)
    assert S + N5 <= 634, (cols, S, N5)
    k = s if s in SB else 'other'
    mx[(k, 'S')] = max(mx[(k, 'S')], S); mx[(k, 'S+N')] = max(mx[(k, 'S+N')], S + N5); mx[(k, 'SuN')] = max(mx[(k, 'SuN')], SnotN + N5)
print('(i) %d matrices (all multisets of Z_15 with classes (10,4,4) modulo 3, up to symmetry); asserted: |S\'| <= 170; <= 82, 122, 140, 130, 140 under the five heavy structures (in the order of the lines below); |S\'| + |N\'| <= 634' % n)
for k in list(SB) + ['other']: print('    %-16s largest |S\'| %d (bound %s), largest |S\'| + |N\'| %d, largest |S\' u N\'| %d' % (k, mx[(k, 'S')], SB.get(k, 170), mx[(k, 'S+N')], mx[(k, 'SuN')]))
rng = np.random.default_rng(int(sys.argv[1])); m = 0
for idx in rng.choice(len(allc), 150, replace=False):
    cols = allc[idx]; B = []
    for t, c in enumerate(cols):
        for cls in range(3): B += [t_row2.crt([cls, t], [3, 5])] * c[cls]
    r = an.pieces(B, 15); N5, S, SnotN = z15.counts(cols)
    assert r['split'] == (10, 4, 4) and r['S'] == S and r['N'] == N5 and r['S-N'] == SnotN and r['III'] == 0, (cols, r, N5, S, SnotN); m += 1
print('(ii) the formulas of z15.py equal the exact counts of an.pieces on %d random matrices (|S\'|, |N\'|, |S\' outside N\'|; asserted)' % m)
m = 0; cnts = {}
for kind, builder in (('m3', t_row2.build_m3), ('tree', t_row2.build_tree), ('exc', t_row2.build_exc)):
    for _ in range(25):
        B, nn = builder(rng)
        if nn not in cnts: cnts[nn] = rcount.Counter(nn)
        r = an.pieces(B, nn); p = rcount.parts(cnts[nn], B)
        assert r['bad'] == p['bad'] and r['N'] == p['Nprime'] and r['III'] == p['IIIout'] and r['split'] == p['split'], (B, nn)
        if len(r['split']) == 3: assert r['S'] == p['Sprime'] and r['E'] == p['Eevent'], (B, nn)
        m += 1
for nn, B in t_row2.NAMED:
    r = an.pieces(B, nn); p = rcount.parts(rcount.Counter(nn), B)
    assert (r['bad'], r['N'], r['III'], r['S'], r['E']) == (p['bad'], p['Nprime'], p['IIIout'], p['Sprime'], p['Eevent']); m += 1
    print('    named, Z_%d: both counters: bad %d, E %d, S\' %d, III outside F_0 %d, N\' %d' % (nn, r['bad'], r['E'], r['S'], r['III'], r['N']))
print('(iii) an.pieces (lib18) equals rcount.parts (the third referee\'s counter) on %d multisets (bad, N\', III outside F_0, S\', E; asserted)' % m)
