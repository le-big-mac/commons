# Single classes of 6, 8, 10 elements from the definition: Lemma K6, Lemma S8 as T22 uses them; Lemma M10 (a), (b);
# N1's Theorem 5 by 3-split; Lemma N.  usage: t_small.py R SECONDS SEED MOD...
import sys, time, random, refcnt as R, refgen as G
r, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); mods = [int(x) for x in sys.argv[4:]]
rnd = random.Random(seed); t0 = time.time(); n_ms = 0; best = {}
def note(S, n):
    for key, val in (('O', S.nO), ('Zge', S.nZge), ('IIz', S.nIIz), ('IIIz', S.nIIIz), ('III', S.nIII), ("N'", S.nNp)):
        k = (S.sp, key)
        if val > best.get(k, (-1,))[0]: best[k] = (val, n, S.A)
seen = set()
while time.time() - t0 < secs:
    n = rnd.choice(mods); A = G.gen_class(rnd, r, n); S = G.stat(n, A); n_ms += 1; note(S, n)
    target = rnd.choice(['Zge', 'O', 'IIz', 'IIIz'])
    val = lambda S: {'Zge': S.nZge, 'O': S.nO, 'IIz': S.nIIz, 'IIIz': S.nIIIz}[target]
    for _ in range(40):
        A2 = G.move(rnd, A, n); S2 = G.stat(n, A2); n_ms += 1; note(S2, n)
        if S2.sp == S.sp and val(S2) >= val(S): A, S = A2, S2
print("R = %d, seed %d, moduli %s: %d counts in %.0f seconds; no assertion failed" % (r, seed, mods, n_ms, time.time() - t0))
sps = sorted({k[0] for k in best}, key=lambda s: (len(s), [-x for x in s]))
tab = {6: G.K6, 8: G.S8, 10: None}[r]
for sp in sps:
    row = {key: best.get((sp, key), (0,))[0] for key in ('O', 'Zge', 'IIz', 'IIIz', 'III', "N'")}
    if r == 10: ref = "T5 %d, M10 %d" % (G.T5[sp], G.M10[sp])
    else: ref = "source (O, Z>=) %s" % (tab[sp],)
    print("  %-10s largest met: O %d, Z>= %d (of sum 0: in II %d, in III %d), III %d, N' %d;  %s;  Z>= at %s" % (sp, row['O'], row['Zge'], row['IIz'], row['IIIz'], row['III'], row["N'"], ref, best[(sp, 'Zge')][1:]))
