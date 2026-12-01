# A lead for Lemma M10 (b): does N of seven (nine) elements hold a signing with sum +-3?  Counted from the definition.
# usage: t_n79.py R SECONDS SEED MOD...
import sys, time, random, numpy as np, refcnt as R, refgen as G
r, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); mods = [int(x) for x in sys.argv[4:]]
rnd = random.Random(seed); t0 = time.time(); nc = 0; seen = {}; ex = None
while time.time() - t0 < secs:
    n = rnd.choice(mods); M = G.getmod(n)
    if rnd.random() < 0.5: A = G.gen_class(rnd, r, n, pairs=False)
    else:
        # many residues at the primes other than 3 (N needs them), a random 3-part
        A = sorted(G.elem(M, {p: rnd.randrange(p ** a) if (p != 3 or rnd.random() < 0.5) else 0 for p, a in M.f.items()}) for _ in range(r))
    for _ in range(12):
        S = R.Stat(M, A); nc += 1
        for s in np.unique(np.abs(S.sg[S.N])).tolist():
            seen[s] = seen.get(s, 0) + 1
            if s == 3 and ex is None: ex = (n, A)
        A = G.move(rnd, A, n)
print("R = %d, seed %d, moduli %s: %d multisets in %.0f seconds; |sum| of the signings of N -> number of multisets with such a signing: %s; a multiset with a signing of N of sum +-3: %s" % (r, seed, mods, nc, time.time() - t0, sorted(seen.items()), ex))
