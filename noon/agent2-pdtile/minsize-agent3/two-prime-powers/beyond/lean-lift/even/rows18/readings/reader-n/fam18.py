# Reader's test of a guess about WHICH placements can be lifted to twice the modulus with twice the count.
#
# The ten placements are nine pairs with the same residues modulo 405 and different classes modulo 7
# (two classes of four elements, U and V, and five classes of two).  Let k be the pair that is the class of two
# modulo 5.  GUESS: the least overlap over all parity patterns is
#       4 * #{(u, v), u in U, v in V (elements, with multiplicity) : u, v, k lie in three different classes modulo 3},
# attained by making one copy of k odd.  Here: every unordered choice of the two pairs of U and the two pairs of V
# among the nine pairs (378 choices), the five other pairs dealt to the five other classes modulo 7 at random;
# exact count, overlaps for all 2^18 patterns by the transform of twist18.py (which agreed with the direct count for
# every pattern of the twelve multisets).
import sys, itertools, random, time
import numpy as np
import cnt18, twist18

NP = 2835
BASE = [12, 140, 153, 241, 248, 304, 340, 356, 384]  # residues modulo 405 of the nine pairs


def crt(r405, r7):
    for x in range(r405, NP, 405):
        if x % 7 == r7:
            return x


def main():
    part, of = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(1830)
    k5 = [b for b in BASE if sum(1 for c in BASE if c % 5 == b % 5) == 1]
    assert k5 == [12]
    k = 12
    choices = []
    for U in itertools.combinations(range(9), 2):
        for V in itertools.combinations(range(9), 2):
            if set(U) & set(V) or U > V:
                continue
            choices.append((U, V))
    print("choices of (U, V):", len(choices), flush=True)
    perms = [rng.sample(range(2, 7), 5) for _ in choices]
    tally = {}
    fails = 0
    t0 = time.time()
    for ci, (U, V) in enumerate(choices):
        if ci % of != part:
            continue
        rest = [i for i in range(9) if i not in U and i not in V]
        cls = {}
        for i in U:
            cls[i] = 0
        for i in V:
            cls[i] = 1
        for i, c in zip(rest, perms[ci]):
            cls[i] = c
        B = []
        for i in range(9):
            x = crt(BASE[i], cls[i])
            B += [x, x]
        c, bad, per, least = cnt18.count(B, NP)
        ov = twist18.transform_overlaps(bad)
        mn = int(ov.min())
        # the guess
        cu = [BASE[i] % 3 for i in U for _ in range(2)]
        cv = [BASE[i] % 3 for i in V for _ in range(2)]
        guess = 4 * sum(1 for a in cu for b in cv if len({a, b, k % 3}) == 3)
        kidx = 2 * BASE.index(k)
        at_k = int(ov[1 << kidx])
        key = (c, mn, guess, at_k)
        tally[key] = tally.get(key, 0) + 1
        ok = (mn == guess == at_k)
        if not ok:
            fails += 1
        print(f"{ci} U={[BASE[i] for i in U]} V={[BASE[i] for i in V]} rest classes {perms[ci]}: count {c}, least overlap {mn}, "
              f"guess {guess}, overlap with one copy of k odd {at_k}{'' if ok else '   <-- GUESS FAILS'}", flush=True)
    print(f"part {part} of {of}: {sum(tally.values())} multisets, {time.time() - t0:.0f} s; guess fails in {fails}")
    for key, v in sorted(tally.items()):
        print(f"   count {key[0]}, least overlap {key[1]}, guess {key[2]}, with one copy of k odd {key[3]}: {v} multisets")


if __name__ == "__main__":
    main()
