# Referee: the counting lemma behind Lemma C2, by brute force over ALL families of blocks.
# Blocks (rho_i, gamma_i), integers >= 0, rho_i + gamma_i >= 1, sum rho_i = q, sum gamma_i = r, at least two blocks with
# rho_i >= 1 and at least two with gamma_i >= 1.  Claim: Phi = sum rho_i*gamma_i + m <= (q-1)(r-1) + 3.
import sys
def families(q, r, maxblock=None):
    # multisets of blocks in non-increasing order
    if q == 0 and r == 0:
        yield []
        return
    mb = maxblock if maxblock is not None else (q, r)
    for a in range(min(q, mb[0]), -1, -1):
        for b in range(r, -1, -1):
            if a + b == 0 or (a, b) > mb:
                continue
            for rest in families(q - a, r - b, (a, b)):
                yield [(a, b)] + rest
tot = 0
for q in range(3, 10, 2):
    for r in range(q, 12, 2):
        n = 0; worst = None; eq = 0
        for fam in families(q, r):
            if sum(1 for a, b in fam if a) < 2 or sum(1 for a, b in fam if b) < 2:
                continue
            n += 1
            phi = sum(a * b for a, b in fam) + len(fam)
            bound = (q - 1) * (r - 1) + 3
            assert phi <= bound, (q, r, fam)
            if phi == bound:
                eq += 1
            worst = phi if worst is None else max(worst, phi)
        tot += n
        print("q, r =", q, r, ": families", n, " largest Phi", worst, " bound", (q - 1) * (r - 1) + 3, " equality", eq, flush=True)
print("total families", tot, "no failure")
