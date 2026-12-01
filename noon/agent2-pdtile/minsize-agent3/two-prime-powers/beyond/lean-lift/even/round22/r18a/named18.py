"""R18a: |Z(C)| for named multisets of eighteen elements of the earlier texts (the best known of the three rows that those
texts closed), held against Lemma Z18.  usage: named18.py n:=b1,...,b18 [...]"""
import sys
import lib22
ZMAX = {(6, 6, 6): 8528, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
for a in sys.argv[1:]:
    n, bs = a.split(':='); n = int(n); C = [int(x) for x in bs.split(',')]
    assert len(C) == 18
    Z, Bad, F0, Np, _ = lib22.Zset(C, n)
    j1, parts = lib22.split3(C)
    sp = tuple(len(p) for p in parts)
    z = int(Z.sum())
    assert z <= ZMAX.get(sp, 8412)
    print('Z_%d %s: 3-split %s, classes modulo 5 %s, %d bad outside F_0, |N\'(C)| = %d, |Z(C)| = %d (Lemma Z18: %d), |Z(C) & N\'(C)| = %d'
          % (n, C, sp, lib22.classes(C, 5), int((Bad & ~F0).sum()), int(Np.sum()), z, ZMAX.get(sp, 8412), int((Z & Np).sum())), flush=True)
