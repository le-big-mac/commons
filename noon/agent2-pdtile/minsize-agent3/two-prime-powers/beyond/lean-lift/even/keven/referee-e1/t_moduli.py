# Second look: which moduli did the two mode-A runs of t_ac.py use?  Replays the generators with the same seeds
# (the checks draw no random numbers) until the number of decorations of each run is reached.
import random, re, sys
import t_ac, t_l3
def ndec(fn): return sum(int(ln.split()[-1]) for ln in open(fn) if ln.startswith("('dec'"))
allm = {}
for seed, fn in ((21, 't_A-21.out'), (22, 't_A-22.out')):
    target = ndec(fn); rng = random.Random(seed); n = 0; i = 0; mods = {}
    while n < target:
        i += 1
        if i % 4 == 1:
            g = rng.choice([lambda: t_l3.gen_overlay(rng, 5), lambda: t_l3.gen_overlay(rng, 7), lambda: t_l3.gen_planted(rng, 5, 14),
                            lambda: t_l3.gen_planted(rng, 25, 14), lambda: t_l3.gen_planted(rng, 35, 14), lambda: t_l3.gen_planted(rng, 7, 14)])
            D, L = g()
        else:
            D, L = t_ac.gen_A(rng, small=(i % 3 != 0))
        if len(D) > 14: continue
        n += 1; mods[L] = mods.get(L, 0) + 1; allm[L] = allm.get(L, 0) + 1
    print("seed", seed, ":", target, "decorations on", len(mods), "moduli")
print("both runs:", sum(allm.values()), "decorations on", len(allm), "moduli:", sorted(allm))
print("moduli outside the list of gen_A:", sorted(set(allm) - {9, 27, 45, 63, 81, 99, 135, 189, 225, 315, 405, 675, 15, 21, 105, 243, 567}), {L: allm[L] for L in sorted(set(allm) - {9, 27, 45, 63, 81, 99, 135, 189, 225, 315, 405, 675, 15, 21, 105, 243, 567})})
