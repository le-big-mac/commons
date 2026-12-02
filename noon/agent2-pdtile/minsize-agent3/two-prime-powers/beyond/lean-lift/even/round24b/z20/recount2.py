"""Z20 (after the reports): R16a's two multisets B_X and B_Y of its Lemma I20 (c), read from R16a's text as data, counted
with my counter.  (H) fails for both, so the kind E is decided on eta itself, not by its sum: for c in Y(C) and a class
of two P, eta = (c on C_16, -c on P) is of the kind E if it is bad at some e > 1 prime to 15 (a divisor of 1001).
Y_E = the signings of Y for which eta or eta' is of the kind E.  Printed: |Y|, |Y_E|, and the number of different
parts (c on C_16, -c on P) among Y_E, for each of the two classes of two as P."""
import re, ast
import numpy as np
import zcnt, zparts
txt = open('/home/agent3/lean/lift-check/even/round20/r16a/result.final.md', encoding='utf-8').read()
S18 = zcnt.Signings(18)
for name in ('B_X', 'B_Y'):
    m = re.search(name + r' = (\[[0-9, ]+\])', txt); B = ast.literal_eval(m.group(1)); assert len(B) == 20
    p = zparts.parts(B, 15015, want=True)
    cls = p['cls']; c16 = [c for c in cls if len(c) == 16][0]; pairs = [c for c in cls if len(c) == 2]
    sg = p['Y_signs']; kind = np.zeros(len(sg), dtype=bool); etas = []
    for P in pairs:
        U = [B[x] for x in c16 + P]
        ek = np.zeros(S18.N, dtype=bool)
        for e in zcnt.divisors(1001):
            if e > 1: ek |= S18.bad_at(U, e)
        eta = np.concatenate([sg[:, c16], -sg[:, P]], axis=1)
        idx = ((eta < 0).astype(np.int64) << np.arange(18)).sum(axis=1)
        kind |= ek[idx]; etas.append([tuple(int(v) for v in row) for row in eta])
    vals = [len({etas[t][r] for r in range(len(sg)) if kind[r]}) for t in range(2)]
    print('%s on Z_15015: classes modulo 5: %s (H fails); 3-split %s; |Y| = %d; of the kind E (decided on eta): %d signings; different parts (c on C_16, -c on P) among them, for the two classes of two as P: %s'
          % (name, sorted([sum(1 for x in B if x % 5 == r) for r in range(5)], reverse=True), p['k'], p['Y'], int(kind.sum()), sorted(vals)))
    assert int(kind.sum()) == 10 and sorted(vals) == [8, 10]
