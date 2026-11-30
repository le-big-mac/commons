"""R866: Lemma S866 (c) again with n_YZ <= 8 in every case (without the sentences of T12's Lemma N12 on N_5 and N_7)."""
import itertools, caseiv
worst = {}
for pi in caseiv.P:
    for pi2 in caseiv.P:
        for kX in caseiv.vecs(8, tuple(min(a, b) for a, b in zip(pi, pi2))):
            kY = tuple(a - b for a, b in zip(pi, kX)); kZ = tuple(a - b for a, b in zip(pi2, kX)); s = tuple(sorted((a + b + c for a, b, c in zip(kX, kY, kZ)), reverse=True))
            nxy = (32 if max(pi) == 4 else 30) + 2; nxz = (32 if max(pi2) == 4 else 30) + 2
            sp = caseiv.TXbound(kX, kY, kZ) + 4 * (nxy + nxz); b = sp + caseiv.NB(s)
            if s not in worst or b > worst[s][0]: worst[s] = (b, sp, kX, kY, kZ)
top = sorted(worst.items(), key=lambda t: -t[1][0])
for s, (b, sp, kX, kY, kZ) in top[:6]: print(s, 'NB', caseiv.NB(s), 'S\' <=', sp, 'sum', b, kX, kY, kZ)
assert top[0][1][0] <= 2652
print('with n_YZ <= 8 everywhere: largest |S\'| + NB(s) = %d; largest bound for |S\'| = %d; at (4,4,4,4,4): %d' % (top[0][1][0], max(v[1] for v in worst.values()), worst[(4, 4, 4, 4, 4)][1]))
