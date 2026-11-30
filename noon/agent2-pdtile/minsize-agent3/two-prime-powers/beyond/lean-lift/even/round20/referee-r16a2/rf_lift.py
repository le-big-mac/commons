# X_W counted from W itself on multisets of twenty elements built on the classes of sixteen that the search rf_s16.py
# found (its largest for every 3-split): B = 3 C (class 0 modulo 3) with a pair in the class 1 and a pair in the class 2
# on Z_(3n): pairs of equal elements, and pairs whose two elements differ modulo 5, modulo 7, or at a higher level of 3.
# rf.analyse20 ASSERTS Proposition 1, Lemma I20 (a), (b), Lemma W20 (with the row's number).  usage: rf_lift.py files...
import sys, re, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

rng = np.random.default_rng(3)
cases = []
for fn in sys.argv[1:]:
    cur = None
    for line in open(fn):
        m = re.match(r'^3-split \(([0-9, ]+)\) on Z_(\d+)', line)
        if m: cur = (tuple(int(x) for x in m.group(1).replace(' ', '').split(',') if x), int(m.group(2)))
        m = re.search(r'C = \[([0-9, ]+)\]', line)
        if m and cur: cases.append((cur[0], cur[1], [int(x) for x in m.group(1).split(',')]))
t0 = time.time()
for sp, n, C in cases:
    N = 3 * n; k = rf.v3(N); n0 = N // 3 ** k
    best = None; res = []
    for kind in ('equal', 'mod5', 'mod7', 'mod35', 'level3', 'equal2'):
        a = int(rng.integers(n)); b = int(rng.integers(n))
        if kind == 'equal2': a, b = 0, 0
        # second element of each pair: congruent to the first modulo N / D
        D = {'equal': 1, 'equal2': 1, 'mod5': 5, 'mod7': 7, 'mod35': 35, 'level3': 3}[kind]
        step = N // D
        P = [1 + 3 * a, (1 + 3 * a + step) % N]; Q = [2 + 3 * b, (2 + 3 * b + step) % N]
        B = [(3 * c) % N for c in C] + P + Q
        j0, cl = rf.split3(B, N)
        if [sorted(c) for c in cl] != [list(range(16)), [16, 17], [18, 19]] or j0 != 1:
            res.append((kind, 'not of the row')); continue
        try:
            r = rf.analyse20(B, N, rng)
        except AssertionError as ex:
            print('ASSERTION FAILED', ex, N, B, flush=True); res.append((kind, 'FAILED')); continue
        assert r['splitC'] == sp, (r['splitC'], sp)
        res.append((kind, dict(XW=r['XW'], W=r['W'], sC=r['sC'], S=r['S'], NP=r['NP'], BAD=r['BAD'])))
        if r['BAD'] > 34434: print('MORE THAN 34434', N, B, flush=True)
    print('3-split of C %s (from Z_%d), row %d: %s' % (sp, n, rf.rowW(sp), res), flush=True)
print('seconds', round(time.time() - t0))
