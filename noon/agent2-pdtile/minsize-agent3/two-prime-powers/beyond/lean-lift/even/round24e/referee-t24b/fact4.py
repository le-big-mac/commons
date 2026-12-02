# Referee: the fact on four and on two elements in the proof of Remark R1842' (iii), from the definition:
# a signing of four (two) elements that is bad at d has sum 0, its + elements are congruent modulo d to its - elements in
# disjoint pairs, and it is bad at every divisor of d.
import random
import numpy as np
from rcount import bad_at, divisors, rows_of, codes_of

rnd = random.Random(5)
cases = 0
badsig = 0
fail = 0
for n in [45, 105, 135, 225, 315, 525, 1155, 2835]:
    ds = divisors(n)
    for trial in range(120):
        m = rnd.choice([4, 4, 4, 2])
        A = [rnd.randrange(n)]
        while len(A) < m:
            r = rnd.random()
            if r < 0.45:                      # congruent to an earlier element modulo a random divisor
                g = rnd.choice(ds)
                A.append((rnd.choice(A) + g * rnd.randrange(n // g)) % n)
            elif r < 0.6:
                A.append(rnd.choice(A))
            else:
                A.append(rnd.randrange(n))
        cases += 1
        sets = {}
        for d in ds:
            ia, jb = bad_at(A, d)
            sets[d] = (set(codes_of(m, ia, jb).tolist()), rows_of(m, ia, jb))
        for d in ds:
            cs, R = sets[d]
            for row in R:
                badsig += 1
                row = row.tolist()
                ok = sum(row) == 0
                plus = sorted(A[i] % d for i in range(m) if row[i] == 1)
                minus = sorted(A[i] % d for i in range(m) if row[i] == -1)
                ok = ok and plus == minus
                code = sum(1 << i for i in range(m) if row[i] != row[0])
                ok = ok and all(code in sets[g][0] for g in divisors(d))
                if not ok:
                    fail += 1
                    print('FAILURE', n, A, d, row)
print('multisets of four or of two elements:', cases, '; (signing, divisor) cases bad:', badsig, '; failures:', fail)
