# second look: Remark E11', Proposition 7 and Proposition 8 of the revised text against exact counts (rcount through main17.analyse).
import sys, random, time
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import main17 as M
from rcount import factor
BOUND = {17: 17392, 13: 17374, 11: 17318, 7: 16400}
seed = int(sys.argv[1]); budget = float(sys.argv[2])
rng = random.Random(seed)
t = time.time(); ncase = 0; nfail = 0; best = Counter(); seen = Counter(); kinds = Counter(); e11 = Counter(); mid = 0; nred = 0
while time.time() - t < budget:
    r = rng.random()
    if r < 0.3:
        B, n, kind = M.gen_thm2(rng, 'fam')
    elif r < 0.55:
        B, n, kind = M.gen_thm2(rng, 'cor5')
    elif r < 0.85:
        B, n, kind = M.gen_target(rng)
    else:
        B, n, kind = M.gen_near(rng)
    if rng.random() < 0.6:
        p = rng.choice((17, 13, 11, 7))
        f = factor(n)
        n = n // p ** f.get(p, 0)
        B = [b % n for b in B]
        nred += 1
    info, fails = M.analyse(B, n)
    ncase += 1; kinds[kind] += 1
    c = info['count']
    for p, bd in BOUND.items():
        if n % p:
            best[p] = max(best[p], c)
            if c > bd:
                fails.append('Proposition 8: modulus prime to %d, count %d' % (p, c))
    if info['split'] == (15, 1, 1):
        h5, h7, s11, s13, s13b, l17 = info['struct']
        vii, viii, ix = info['conds']
        base, alpha, beta, gamma, one_each = info['cor5']
        is94 = bool(h5 and h7 and s11 and s13 and l17 and vii and viii and ix)
        is92 = bool(base and (alpha or beta or gamma))
        is90 = bool(base and ((s13 and not ix and not l17) or (s13b and (one_each != (not l17)))))
        is88 = bool((h5 and h7 and s11 and s13 and l17 and vii and not viii) or (base and s13b and one_each and not l17))
        for val, cond in ((17394, is94), (17392, is92), (17390, is90), (17388, is88)):
            if (c == val) != cond:
                fails.append('list of %d: count %d, conditions %r' % (val, c, cond))
        if not (is94 or is92 or is90 or is88) and c > 17386:
            fails.append('Proposition 7: outside the lists, count %d' % c)
        if c >= 17386:
            seen[c] += 1
        if s11 and info['yq'][11] > 6:
            a7 = factor(n).get(7, 0)
            st = M.find_struct(B, list(range(17)), 7, a7, (10, 2, 1, 1, 1, 1, 1))
            e11['Y_11 above 6 beside (7,1^10) at 11'] += 1
            if not st or info['nq'][7] != 0:
                fails.append("Remark E11': Y_11 %d, N_7 %d, structure %r" % (info['yq'][11], info['nq'][7], bool(st)))
        if h5 and not h7:
            mid = max(mid, c)
            if c > 17232:
                fails.append("Remark E11': middle case above 17232")
    if fails:
        nfail += 1
        print('FAILURE', fails, B, n, info, flush=True)
print('second-test seed %d: %d multisets (%d reduced to a modulus without one of 17, 13, 11, 7), %d with a failed assertion, %.0f seconds' % (seed, ncase, nred, nfail, time.time() - t))
print('by generator:', sorted(kinds.items()))
print('largest count met on moduli prime to p:', sorted(best.items()))
print('counts from 17386 up and how often:', sorted(seen.items()))
print(sorted(e11.items()), ' largest count met, 3-split (15,1,1), heavy at 5 and not at 7:', mid)
