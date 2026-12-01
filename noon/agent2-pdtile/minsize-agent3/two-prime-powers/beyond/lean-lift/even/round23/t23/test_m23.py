"""Role T23: Propositions M1 and M2 against exact counts.  usage: test_m23.py SEED SECONDS KIND
For each multiset built (setting M, twenty-three elements): the exact set of the bad signings (lib23, all divisors of the
modulus) against the set that desc23.predict gives from the multiset.  ASSERTED: equality of the two sets.
KIND: random (random structures at 11, 13, 17, 19, 23 on random moduli), loose (S_3, S_5, S_7 not required disjoint),
special (the structures that are new at twenty-three, each with S_3 in the right place and in a wrong one).
Added after the first runs: KIND deep: two live levels of 11 (build23.deep11), and moduli with 25 or 49 (higher levels of 5 and 7
inside the classes T_5, T_7, by random digits)."""
import sys, time, random
import numpy as np
import lib23, desc23, build23
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed); t0 = time.time(); done = 0; stats = {}
def one(B, n, tag):
    global done
    bad = lib23.badset(B, n); pr = desc23.predict(B, n)
    assert pr is not None, (B, n)
    assert np.array_equal(bad, pr['all']), ('FAIL', tag, B, n, 2 * int(bad.sum()), 2 * int(pr['all'].sum()))
    x = {q: 2 * int(v.sum()) for q, v in pr['X'].items() if v.any()}
    xnew = 2 * int((np.logical_or.reduce([v for v in pr['X'].values()]) & ~pr['W'] & ~np.logical_or.reduce([v for v in pr['Z'].values()])).sum()) if pr['X'] else 0
    print(tag, 'n =', n, 'bad', 2 * int(bad.sum()), 'structures', pr['struct'], 'disjoint', pr['disjoint'], 'Z', {q: 2 * int(v.sum()) for q, v in pr['Z'].items()}, 'X', x, 'X outside W and Z', xnew, flush=True)
    done += 1; stats[tag] = stats.get(tag, 0) + 1
    if x: stats[tag + ' with X nonempty'] = stats.get(tag + ' with X nonempty', 0) + 1
    if xnew: stats[tag + ' with X outside W and Z'] = stats.get(tag + ' with X outside W and Z', 0) + 1
while time.time() - t0 < secs:
    if kind == 'deep':
        if rng.random() < 0.5:
            B, n = build23.deep11(rng); one(B, n, 'deep: two live levels of 11')
        else:
            exps = rng.choice([{3: 1, 5: 2, 7: 1}, {3: 1, 5: 1, 7: 2}, {3: 2, 5: 2, 7: 1}]); exps = dict(exps); exps[rng.choice([11, 13, 17])] = 1
            B, n = build23.build(rng, exps, disjoint=rng.random() < 0.8); one(B, n, 'deep: 25 or 49 in the modulus')
        continue
    if kind in ('random', 'loose'):
        exps = {3: rng.choice([1, 1, 2]), 5: 1, 7: 1}
        qs = rng.sample([11, 13, 17, 19, 23], rng.choice([2, 2, 3]))
        for q in qs: exps[q] = 2 if (q == 11 and rng.random() < 0.4) or (q != 11 and rng.random() < 0.1) else 1
        B, n = build23.build(rng, exps, disjoint=(kind == 'random'))
        one(B, n, kind)
    else:
        for sk in ('two11', 'nosingle11', 'x13a', 'x13b'):
            for right in (True, False):
                extra = rng.choice([None, None, [17], [19], [13] if sk in ('two11', 'nosingle11') else [19]])
                B, n = build23.special(rng, sk, right=right, disjoint=rng.random() < 0.8, extra=extra)
                one(B, n, 'special %s %s' % (sk, 'right' if right else 'wrong'))
                if time.time() - t0 > secs: break
            if time.time() - t0 > secs: break
print('DONE: %d multisets, no failure; by kind: %s; seconds %.0f' % (done, sorted(stats.items()), time.time() - t0))
