# directed search: on Z_(2 n'), n' odd, the bad signings number exactly 2|A| - |A ∩ sA| (s: signs negated on the odd
# exponents).  A case where the inequality with the twist t at ANOTHER digit fails needs
# |A ∩ tA| - |∪_d (A_d ∩ tA_d)| > |A ∩ sA|.  Search residues modulo n' and two sets S (parity), T (digit 1).
import itertools, random, sys
src = open('test_digit.py').read().split("N = int(sys.argv[1])")[0]
ns = {}; exec(src, ns); badat, divs = ns['badat'], ns['divs']
N = int(sys.argv[1]); out = []
for seed in range(N):
    rng = random.Random(seed); m = rng.randint(4, 8); nn = rng.choice([3, 5, 9, 15, 15, 21]); Dn = divs(nn)
    S0 = rng.sample(range(nn), min(nn, rng.choice([2, 3, 4]))); r = [rng.choice(S0) for _ in range(m)]
    sig = list(itertools.product([False, True], repeat=m)); idx = {s: i for i, s in enumerate(sig)}
    Ad = {d: set(i for i, s in enumerate(sig) if badat([x % d for x in r], s, d)) for d in Dn}
    A = set().union(*Ad.values())
    if not A: continue
    def tw(i, T): return idx[tuple((not b) if (T >> k) & 1 else b for k, b in enumerate(sig[i]))]
    X = {}; Y = {}
    for T in range(1, 2 ** m - 1):
        tA = set(tw(i, T) for i in A); Y[T] = len(A & tA)
        X[T] = Y[T] - len(set().union(*[Ad[d] & set(tw(i, T) for i in Ad[d]) for d in Dn]))
    bestT = max(X, key=X.get); bestS = min(Y, key=Y.get)
    if X[bestT] > Y[bestS]:
        # exponents on Z_(4 n'): residue r modulo n', parity from S, digit 1 from T
        e = []
        for k in range(m):
            want = ((bestS >> k) & 1) + 2 * ((bestT >> k) & 1)
            e.append(next(x for x in range(4 * nn) if x % nn == r[k] and x % 4 == want))
        out.append((seed, nn, e, X[bestT], Y[bestS]))
print('cases', N, '; with a wrong-digit failure:', len(out)); print(out[:4])
