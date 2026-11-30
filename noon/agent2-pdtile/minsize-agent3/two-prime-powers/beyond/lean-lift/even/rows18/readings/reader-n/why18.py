# Reader's look at WHICH signings make the overlap when one copy of one pair is made odd:
# for each of the twelve multisets and each element k, the bad signings eps whose twist (sign of k changed) is bad,
# sorted by the sets of divisors at which eps and its twist are bad; and the residues of the elements.
import sys, json
import numpy as np
import cnt18, twist18

NP = 2835
cases = twist18.placements(sys.argv[1]) + twist18.OTHERS
for name, B in cases:
    m = len(B)
    N = 1 << m
    divs = cnt18.divisors(NP)
    at = {d: cnt18.bad_at(B, d) for d in divs}
    bad = np.zeros(N, dtype=bool)
    for d in divs:
        bad |= at[d]
    idx = np.nonzero(bad)[0]
    # least single overlaps
    single = []
    for k in range(m):
        tw = idx ^ (1 << k)
        single.append(int(bad[tw].sum()))
    kmin = int(np.argmin(single))
    print(f"\n{name}: {B}\n  single overlaps {single}")
    print("  residues (mod 3, 9, 27, 81 | mod 5 | mod 7) of the distinct elements:")
    cls5, cls7 = {}, {}
    for b in B:
        cls5[b % 5] = cls5.get(b % 5, 0) + 1
        cls7[b % 7] = cls7.get(b % 7, 0) + 1
    for b in sorted(set(B)):
        print(f"    {b:5d} x{B.count(b)}: {b % 3} {b % 9} {b % 27:2d} {b % 81:2d} | {b % 5} (class of {cls5[b % 5]}) | {b % 7} (class of {cls7[b % 7]})"
              + ("   <- least single overlap" if b == B[kmin] else ""))
    for k in sorted(set([kmin])):
        tw = idx ^ (1 << k)
        both = idx[bad[tw]]
        tally = {}
        for i in both:
            i = int(i)
            j = i ^ (1 << k)
            da = tuple(d for d in divs if at[d][i])
            db = tuple(d for d in divs if at[d][j])
            # count once per unordered pair {eps, twist}: both members lie in `both`
            key = (da, db)
            tally[key] = tally.get(key, 0) + 1
        print(f"  element {B[k]} (index {k}) odd alone: overlap {both.size}; by (divisors where eps is bad) -> (divisors where the twist is bad):")
        for key, v in sorted(tally.items()):
            print(f"     {key[0]} -> {key[1]}: {v}")
        # show the signings of the overlap, by classes
        if 0 < both.size <= 32:
            for i in both[:8]:
                i = int(i)
                signs = "".join("-" if (i >> t) & 1 else "+" for t in range(m))
                print(f"       signs {signs}  (elements in the order given; element {k} is the changed one)")
