# Referee, second look: referee r1086a's remark (c) (statement 12), tested at a prime e = 5 and e = 7:
# Y of eight elements with 3-split (4,2,2); every pattern of residues modulo e (the first residue 0);
# the number of signings kappa whose three slices at a primitive e-th root are equal and not 0.
import sys, time, itertools
import numpy as np
import refcore as rc
p = int(sys.argv[1]); t0 = time.time()
S = rc.signs(8).astype(np.int64); sums = S.sum(axis=1)
best = 0; hist = {}; top = []
eye = np.eye(p, dtype=np.int64)
for r in itertools.product(range(p), repeat=7):
    r = (0,) + r
    H = eye[list(r)]
    C1 = S[:, :4] @ H[:4]; C2 = S[:, 4:6] @ H[4:6]; C3 = S[:, 6:8] @ H[6:8]
    D12 = C1 - C2; D13 = C1 - C3
    ok = (D12.max(axis=1) == D12.min(axis=1)) & (D13.max(axis=1) == D13.min(axis=1)) & (C1.max(axis=1) != C1.min(axis=1))
    c = int(ok.sum())
    if c:
        hist[c] = hist.get(c, 0) + 1
        if c > best: best = c; top = []
        if c == best and len(top) < 400: top.append((r, int((ok & (sums != 0)).sum()), int((ok & (sums == 0)).sum())))
print('e = %d: %d patterns of residues; the number of kappa with three equal slices other than 0, with the number of patterns: %s' % (p, p ** 7, dict(sorted(hist.items(), reverse=True))))
forms = {}
for r, o, z in top:
    a = r[:4]; f = (tuple(sorted(a.count(x) for x in set(a))), len(set(r[4:6])), len(set(r[6:8])), set(r[4:6]) == set(r[6:8]), set(r[4:6]) <= set(a) and len(set(a)) == 2 and set(a) == set(r[4:6]), o, z)
    forms[f] = forms.get(f, 0) + 1
print('  the largest: %d; its patterns by form (sizes of the residues on the class of four; distinct residues on each pair; the two pairs on the same two residues; these the two residues of the class of four; kappa outside sum 0; of sum 0): %s' % (best, forms))
print('  %.0f s' % (time.time() - t0))
