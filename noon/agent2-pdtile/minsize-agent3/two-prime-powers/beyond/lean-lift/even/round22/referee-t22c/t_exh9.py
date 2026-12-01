# ALL multisets of ten elements of Z_9 that contain 0 (every multiset is a translate of one): Lemma M10 (b), N1's
# Theorem 5 by 3-split, from the definition.  usage: t_exh9.py
import itertools, time, refcnt as R, refgen as G
t0 = time.time(); nc = 0; best = {}
for rest in itertools.combinations_with_replacement(range(9), 9):
    A = [0] + list(rest); S = G.stat(9, A); nc += 1
    for key, val in (('O', S.nO), ('Zge', S.nZge)):
        if val > best.get((S.sp, key), (-1,))[0]: best[(S.sp, key)] = (val, sorted(A))
print("all %d multisets of ten elements of Z_9 with 0, in %.0f seconds: no assertion failed (Lemma T first case, (P1), (P3), |N'| <= 2, Theorem 5 by 3-split, M10 (b))" % (nc, time.time() - t0))
for sp in sorted({k[0] for k in best}, key=lambda s: (len(s), [-x for x in s])):
    print("  %-10s largest |O| %d (Theorem 5: %d), largest Z>= %d (M10: %d) at %s" % (sp, best[(sp, 'O')][0], G.T5[sp], best[(sp, 'Zge')][0], G.M10[sp], best[(sp, 'Zge')][1]))
