# run6.py -- small built families for what the report draws beyond the text (counts from the definition)
#  (i)  (8,6,4) on Z_15: X two in each of the residues 1..4 modulo 5, Y and Z in residue 0: |S'| = 120 with n_X = 0 ?
#  (ii) (10,4,4), C one full group (6,6,2,2,2) with D and D' in different classes of six: s_C <= 2 while |S'| goes up to 74 ?
#  (iii) (10,4,4), C one full group (10,2,2,2,2) with D u D' in the class of ten: s_C <= 68 ?
import sys, time, numpy as np
from chk import *
from gen import residues
t0 = time.time(); budget = float(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
tab = t18_table(); stats = {}
C = [crt([(0, 3), (r, 5)]) for r in (1, 1, 2, 2, 3, 3, 4, 4)] + [crt([(1, 3), (0, 5)])] * 6 + [crt([(2, 3), (0, 5)])] * 4
rec = check18(C, 15, tab, stats, tag='i')
print('(i) Z_15', sorted(C), {k: rec[k] for k in ('split', 'Z', 'E', 'Sp', 'sC', 'nX', 'nY', 'nZ')}, flush=True)
out = {'ii': [], 'iii': []}
cnt = 0
while time.time() - t0 < budget:
    kind = 'ii' if cnt % 2 == 0 else 'iii'
    r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 4 + ([1] * 4 if kind == 'ii' else [0] * 4)
    mods = [(5,), (5, 7), (25,), (5, 11), (25, 7)][int(rng.integers(5))]
    cols = [([0] * 10 + [1] * 4 + [2] * 4, 3)]
    for q in mods:
        if q == 5: cols.append((r5, 5))
        elif q == 25: cols.append(([a + 5 * int(b) for a, b in zip(r5, rng.integers(0, 5 if rng.random() < 0.5 else 2, size=18))], 25))
        else: cols.append((residues(18, q, rng, rng.random() < 0.5), q))
    n = 1
    for _, q in cols: n *= q
    C = [crt([(c[i], q) for c, q in cols]) for i in range(18)]
    rec = check18(C, n, tab, stats, tag=kind); cnt += 1
    out[kind].append((rec['sC'], rec['Sp']))
    if kind == 'ii' and rec['sC'] > 2: print('(ii) s_C =', rec['sC'], '> 2 :', n, sorted(C), flush=True)
    if kind == 'iii' and rec['sC'] > 68: print('(iii) s_C =', rec['sC'], '> 68 :', n, sorted(C), flush=True)
for kind in ('ii', 'iii'):
    v = out[kind]
    print('(%s) multisets %d ; largest s_C %d ; largest |S\'| %d ; pairs (s_C, |S\'|) met: %s' % (kind, len(v), max(a for a, b in v), max(b for a, b in v), sorted(set(v))[-12:]))
print('failures of the text\'s clauses:', stats.get('failures', 0), '; seconds', round(time.time() - t0, 1))
