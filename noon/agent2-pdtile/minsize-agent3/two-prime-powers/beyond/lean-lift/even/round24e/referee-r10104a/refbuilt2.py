# Referee: the case (K2) with (4,4,2) first and N'(Y) not empty, with further primes chosen by a greedy cover of the 72 signings
# of sum 0 of X with class sums 0, 0, 0 (the lemma's number of the case is 11008).
import itertools, sys, time
from refbuilt_tools import crt
from refcase import analyse
t0 = time.time()
two = list(itertools.combinations(range(4), 2))
universe = {(m, m2, ps) for m in two for m2 in two for ps in (1, -1)}
def cover(i, j, same, flip):
    out = set()
    for m in two:
        for m2 in two:
            a = (i in m); b = (j in m2) if same else (j not in m2)
            if a and b: out.add((m, m2, -1 if flip else 1))
            if (not a) and (not b): out.add((m, m2, 1 if flip else -1))
    return out
cands = [(i, j, s, f) for i in range(4) for j in range(4) for s in (True, False) for f in (False, True)]
left = set(universe); chosen = []
while left:
    c = max(cands, key=lambda c: len(cover(*c) & left))
    chosen.append(c); left -= cover(*c)
print("greedy cover of the 72 signings:", len(chosen), "primes:", chosen, flush=True)
primes = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
kmax = int(sys.argv[1]) if len(sys.argv) > 1 else len(chosen)
X27 = [0,0,0,0, 1,1,1,1, 2,2]; Y27 = [0,0,9,9,18,18,3,3,6,6]; Y5 = [0,0,1,1,2,2,3,3,4,4]; Z0 = [0]*10
def xres(i, j, same, flip):
    q = [0]*4; q[i] = 1
    q2 = [0]*4; q2[j] = 1
    if not same: q2 = [1 - x for x in q2]
    return q + q2 + ([1, 0] if flip else [0, 1])
for k in sorted(set([0, 1, min(kmax, len(chosen))])):
    pl = chosen[:k]; mods = [27, 5] + primes[:k]; n = 1
    for m in mods: n *= m
    X = [crt([c[t] for c in [X27, Z0] + [xres(*c) for c in pl]], mods) for t in range(10)]
    Y = [crt([c[t] for c in [Y27, Y5] + [Z0 for _ in pl]], mods) for t in range(10)]
    r = analyse(X, Y, n)
    print(f"s{k} (referee's: (4,4,2) first, X = 0 mod 5, {k} further primes): Z_{n}: |Pi| = {r['tot']} (A {r['A']}, B {r['B']}, C {r['C']}); case {r['case']}, its number {r['num']}; |O*| = {r['oX']}, {r['oY']}; |N'| = {r['npX']}, {r['npY']}; partners of N'(Y) in step (b): {r.get('partners_b')}; X = {X}, Y = {Y} [{time.time()-t0:.0f} s]", flush=True)
