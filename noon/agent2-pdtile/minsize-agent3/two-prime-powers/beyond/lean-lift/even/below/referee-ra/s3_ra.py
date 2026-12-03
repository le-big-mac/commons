"""Referee's end-to-end count for Statement 3 of role R: |N(B)| against U(m) for odd m (and |N'(B)| against the
same sum for even m, the text's remark), every signing, every divisor prime to 3, exact.
Uses the functions of brute_ra.py (its text without the last line)."""
src = open("brute_ra.py", encoding="utf-8").read()
assert src.rstrip().endswith("main()")
exec(src.rstrip()[:-len("main()")])
import itertools, random
U = {5: 2, 7: 10, 9: 36, 11: 130, 13: 494, 15: 1780,           # the text's U(m), confirmed by usum_ra.py
     6: 4, 8: 22, 10: 72, 12: 266, 14: 1002}                   # even m: usum_ra.out, last lines (the remark)
best = {}
nset = 0; bad_cases = []
def one(n, B, lab):
    global nset
    m = len(B)
    N, Np, Bad, tot = sets_of(n, B)
    cnt = int(N.sum()) if m % 2 else int(Np.sum())
    nset += 1
    if m not in best or cnt > best[m][0]: best[m] = (cnt, n, tuple(sorted(B)), lab)
    if cnt > U[m]: bad_cases.append((m, n, B, cnt))
rng = random.Random(7)
# every multiset with the element 0: Z_5, 5 to 11 elements; Z_7, 5 to 9 elements
for n, top in ((5, 11), (7, 9)):
    for m in range(5, top + 1):
        for rest in itertools.combinations_with_replacement(range(n), m - 1):
            one(n, [0] + list(rest), "all on Z_%d" % n)
print("exhaustive: %d multisets" % nset)
# moduli with 3: N(B) takes only the divisors prime to 3
for n in (15, 45, 105, 25, 35, 175):
    for _ in range(400):
        m = rng.randrange(5, 14)
        pool = rng.sample(range(n), rng.randrange(2, 9))
        one(n, [rng.choice(pool) for _ in range(m)], "random on Z_%d" % n)
# heavy structures: (m-q+1, 1^(q-1)) modulo q, with pairs; on Z_5, Z_7, Z_35, Z_25
for q, n in ((5, 5), (7, 7), (5, 35), (7, 35), (5, 25), (5, 15), (5, 105)):
    for m in range(q, 16):
        base = [(i * (n // q)) % n for i in range(q)]      # one element in each class modulo q (multiples of n/q)
        B = base + [0] * (m - q)
        one(n, B, "(m-q+1,1^(q-1)) mod %d on Z_%d" % (q, n))
        for _ in range(6):
            B2 = base[:]
            while len(B2) < m:
                if m - len(B2) >= 2 and rng.random() < 0.6:
                    x = rng.randrange(n); B2 += [x, x]
                else:
                    B2.append(rng.choice(base))
            one(n, B2, "heavy+pairs mod %d on Z_%d" % (q, n))
print("multisets in all: %d" % nset)
for m in sorted(best):
    c, n, B, lab = best[m]
    print("m=%d (%s): largest %s = %d of U = %d   [%s: %s on Z_%d]" % (m, "odd" if m % 2 else "even", "|N|" if m % 2 else "|N'|", c, U[m], lab, list(B), n))
print("ABOVE THE BOUND: %d" % len(bad_cases))
for x in bad_cases[:20]: print("  ", x)
assert not bad_cases
