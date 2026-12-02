"""P24: Lemma M12 (a class of twelve: the signings of sum 0 that are bad from the split level on), 3-split by 3-split,
and with it the other facts about a class of twelve that pairs24p.class_facts asserts (|O| at most T12's number of the
3-split, |N'| <= 8, O outside N' bad only from the split level on, |III| at most the product of the b's).
usage: m12p.py SEED SECONDS [MOD ...]
For each 3-split of twelve in turn: a class built with that split at the first level of its tree (tlibp24.built_class
with force), or a class of equal elements in each class, or a named one; then a climb of 30 steps for |Z_>=|.  Every
class met is put through class_facts (ASSERTED) and noted under the 3-split that it HAS.  Exact counts."""
import sys, time, random
import libp24 as lib, tlibp24 as tl, lists24p as L, pairs24p as P
seed, secs = int(sys.argv[1]), float(sys.argv[2]); MODS = [int(x) for x in sys.argv[3:]] or [27, 81, 243, 45, 135, 405, 63, 189, 315, 225]
rng = random.Random(seed); best = {}; nb = 0; t0 = time.time(); SP = [sp for sp in L.splits3(12)]
N10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]; T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
NAMED = [([0, 0, 3, 3, 6, 6, 1, 1, 4, 4, 7, 7], 9), ([3 * x for x in N10] + [1, 1], 135), ([3 * x for x in N10] + [1, 2], 135), (T12, 45), ([3 * x for x in T12], 135),
         ([0] * 10 + [1, 1], 9), ([0] * 8 + [1] * 4, 9), ([0] * 6 + [1] * 6, 9), ([0] * 8 + [1, 1, 2, 2], 9), ([0] * 6 + [1] * 4 + [2, 2], 9), ([0] * 4 + [1] * 4 + [2] * 4, 9),
         ([0, 0, 0, 9, 9, 9, 18, 18, 18, 1, 10, 19], 27), ([0, 0, 0, 3, 3, 3, 6, 6, 6, 1, 4, 7], 27), ([0, 0, 0, 0, 0, 3, 6, 9, 12, 1, 4, 7], 27)]
def note(A, n):
    global nb
    j, sp, o, npr, III, zge = P.class_facts(A, n); nb += 1
    if zge > best.get(sp, (-1,))[0]: best[sp] = (zge, n, sorted(A), o)
    return zge
for A, n in NAMED: note(A, n)
while time.time() - t0 < secs:
    for sp in SP:
        if len(sp) == 1: continue
        n = rng.choice(MODS)
        if rng.random() < 0.25:
            res = rng.sample(range(3), len(sp)); A = [r for r, k in zip(res, sp) for _ in range(k)]
            if rng.random() < 0.5: A = [(a + 3 * rng.randrange(n // 3)) % n if rng.random() < 0.3 else a for a in A]
        else:
            A = tl.built_class(rng, n, 12, force=sp, palsize=rng.choice([1, 2, 3, 4]), pairs=rng.choice([0.5, 0.85, 1.0]))
        cur = note(A, n)
        for _ in range(30):
            new = list(A); i = rng.randrange(12); old = new[i]
            x = rng.choice([new[rng.randrange(12)], (old + (n // rng.choice([p for p, q in lib.ppfac(n)])) * rng.randrange(1, 3)) % n, (old + 9 * rng.randrange(max(1, n // 9))) % n, (old + 3 * rng.randrange(n // 3)) % n])
            for jx in [jj for jj in range(12) if new[jj] == old][:(2 if rng.random() < 0.7 else 1)]: new[jx] = x
            v = note(new, n)
            if v >= cur and tl.split3(new, n)[1] == tl.split3(A, n)[1]: A, cur = new, v
print('m12p.py: seed %d, moduli %s: %d classes of twelve in %.0f seconds, no assertion failed' % (seed, MODS, nb, time.time() - t0))
for sp in SP:
    if sp in best: print('   %s: Lemma M12 %d; the largest |Z_>=| met %d%s on Z_%d at %s (|O| = %d; T12\'s number %d)' % (sp, L.M12[sp], best[sp][0], ' (MET)' if best[sp][0] == L.M12[sp] else '', best[sp][1], best[sp][2], best[sp][3], L.o12[sp]))
    else: print('   %s: Lemma M12 %d; no class met' % (sp, L.M12[sp]))
