# looks for small cases on which the inequality FAILS when the twist is taken at a wrong digit (j + 1 for j) or when the
# exponents do not all agree modulo 2^j: such cases make test_digit.py a ruler that can tell the right statement from these
# wrong ones.  usage: explore_wrong_digit.py N
import itertools, random, sys
sys.argv, N = sys.argv[:1], int(sys.argv[1])
import importlib.util
spec = importlib.util.spec_from_file_location('td', 'test_digit.py'); 
src = open('test_digit.py').read().split("N = int(sys.argv[1])")[0]
ns = {}; exec(src, ns); badat, divs = ns['badat'], ns['divs']
def sides(e, K, nn, digit):
    m = len(e); D, Dn = divs(2 ** K * nn), divs(nn); red = {x: [y % x for y in e] for x in D}
    L1 = L2 = R1 = R2 = 0
    for eps in itertools.product([False, True], repeat=m):
        f = tuple((not eps[i]) if (e[i] >> digit) & 1 else eps[i] for i in range(m))
        b = [x for x in Dn if badat(red[x], eps, x)]; bf = [x for x in Dn if badat(red[x], f, x)]
        L1 += bool(b) or any(badat(red[x], eps, x) for x in D if x not in Dn); L2 += bool(b) and bool(bf); R1 += bool(b); R2 += bool(set(b) & set(bf))
    return L1, L2, R1, R2
found = {'wrong digit': [], 'not congruent': []}; right_fail = 0
for seed in range(N):
    rng = random.Random(seed); m = rng.randint(3, 8); nn = rng.choice([3, 5, 9, 15]); K = rng.randint(1, 2); j = rng.randint(0, 1)
    S = rng.sample(range(nn), min(nn, rng.choice([1, 2, 3]))); top = 2 ** (K + 2) * nn; c0 = rng.randrange(2 ** j)
    f = [rng.choice([x for x in range(top) if x % nn in S]) for _ in range(m)]
    e = [c0 + 2 ** j * x for x in f]
    L1, L2, R1, R2 = sides(e, K, nn, j); right_fail += not (L1 + L2 <= 2 * R1 + R2)
    a = sides(e, K, nn, j + 1)
    if not (a[0] + a[1] <= 2 * a[2] + a[3]): found['wrong digit'].append((seed, e, K, nn, j, a))
    if j == 1:
        e2 = [x + rng.randrange(2) for x in e]   # parities differ: the hypothesis fails for j = 1
        if len(set(x % 2 for x in e2)) == 2:
            a = sides(e2, K, nn, 1)
            if not (a[0] + a[1] <= 2 * a[2] + a[3]): found['not congruent'].append((seed, e2, K, nn, 1, a))
print('cases', N, '; the right statement failed on', right_fail)
for k, v in found.items():
    print(k, ': fails on', len(v), 'cases; the first:', v[:2])
