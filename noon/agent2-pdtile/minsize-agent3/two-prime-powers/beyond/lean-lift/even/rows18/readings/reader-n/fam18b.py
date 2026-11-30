# Reader's test of the same guess on a second base: the nine pairs of the best of the search of T18's author,
# [81, 353, 650, 730, 901, 1757, 1869, 1947, 2773] reduced modulo 405, with every choice of the two classes of four
# modulo 7 (378 choices), the five other pairs dealt at random.  Same programs as fam18.py; only the base differs.
import sys
import fam18
fam18.BASE = sorted(x % 405 for x in [81, 353, 650, 730, 901, 1757, 1869, 1947, 2773])
k5 = [b for b in fam18.BASE if sum(1 for c in fam18.BASE if c % 5 == b % 5) == 1]
print("base modulo 405:", fam18.BASE, "; the pair alone in its class modulo 5:", k5, flush=True)


def main():
    import itertools, random, time
    import numpy as np
    import cnt18, twist18
    BASE = fam18.BASE
    part, of = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(1831)
    k = k5[0]
    choices = [(U, V) for U in itertools.combinations(range(9), 2) for V in itertools.combinations(range(9), 2)
               if not (set(U) & set(V)) and U < V]
    perms = [rng.sample(range(2, 7), 5) for _ in choices]
    tally, fails, t0 = {}, 0, time.time()
    for ci, (U, V) in enumerate(choices):
        if ci % of != part:
            continue
        rest = [i for i in range(9) if i not in U and i not in V]
        cls = {i: 0 for i in U}
        cls.update({i: 1 for i in V})
        cls.update({i: c for i, c in zip(rest, perms[ci])})
        B = []
        for i in range(9):
            x = fam18.crt(BASE[i], cls[i])
            B += [x, x]
        c, bad, per, least = cnt18.count(B, 2835)
        ov = twist18.transform_overlaps(bad)
        mn = int(ov.min())
        cu = [BASE[i] % 3 for i in U for _ in range(2)]
        cv = [BASE[i] % 3 for i in V for _ in range(2)]
        guess = 4 * sum(1 for a in cu for b in cv if len({a, b, k % 3}) == 3)
        at_k = int(ov[1 << (2 * BASE.index(k))])
        key = (c, mn, guess, at_k)
        tally[key] = tally.get(key, 0) + 1
        ok = (mn == guess == at_k)
        fails += (not ok)
        print(f"{ci} U={[BASE[i] for i in U]} V={[BASE[i] for i in V]} rest classes {perms[ci]}: count {c}, least overlap {mn}, "
              f"guess {guess}, overlap with one copy of k odd {at_k}{'' if ok else '   <-- GUESS FAILS'}", flush=True)
    print(f"part {part} of {of}: {sum(tally.values())} multisets, {time.time() - t0:.0f} s; guess fails in {fails}")
    for key, v in sorted(tally.items()):
        print(f"   count {key[0]}, least overlap {key[1]}, guess {key[2]}, with one copy of k odd {key[3]}: {v} multisets")


main()
