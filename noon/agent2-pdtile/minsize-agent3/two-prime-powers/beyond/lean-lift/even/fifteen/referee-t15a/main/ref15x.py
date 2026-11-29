"""Exhaustive on Z_35: every multiset of fifteen elements heavy at 7 (nine elements = 0 mod 7, six single elements 1..6 mod 7), every layout
modulo 5, up to the maps x -> u*x + t of Z_35 (which change no count).  Assertions of ref15.analyse and E1, E2, E3 of ref15e."""
import sys, itertools, json, time
import ref15 as R
def cond254(B, n, heavy7):
    i, subs = heavy7
    S = [v[0] for v in subs.values() if len(v) == 1]; T = [j for v in subs.values() if len(v) > 1 for j in v]
    f = R.factor(n)
    if 5 not in f: return False
    A = T + [S[0]]
    for k in range(1, f[5] + 1):
        q = 5 ** k
        if len({B[j] % q for j in S}) != 1: break
        groups = {}
        for j in A: groups.setdefault(B[j] % 5 ** (k - 1), {}).setdefault(B[j] % q, []).append(j)
        shapes = sorted(tuple(sorted(len(v) for v in g.values())) for g in groups.values())
        if shapes == [(2, 2, 2, 2, 2)] or shapes == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)]: return True
    return False
seen = set(); reps = []
for s in itertools.product(range(5), repeat=6):
    if s in seen: continue
    reps.append(s)
    for c in range(1, 7):
        perm = [0] * 6
        for r in range(1, 7): perm[(c * r) % 7 - 1] = s[r - 1]
        for a in range(1, 5):
            for t in range(5): seen.add(tuple((a * v + t) % 5 for v in perm))
part = int(sys.argv[1]); nparts = int(sys.argv[2]); budget = float(sys.argv[3])
stats = {}; fails = []; t0 = time.time(); done = 0; n254 = 0; h5 = 0; complete = True; maxN5_254 = 0
for idx, s in enumerate(reps):
    if idx % nparts != part: continue
    for T in itertools.combinations_with_replacement(range(5), 9):
        B = [21 * t % 35 for t in T] + [(21 * s[c - 1] + 15 * c) % 35 for c in range(1, 7)]
        r = R.analyse(B, 35, stats, fails, 'exh35'); done += 1
        if not r['heavy'][7]: fails.append(('not heavy at 7?', B))
        c = cond254(B, 35, r['heavy'][7])
        if c != (r['n7'] == 254): fails.append(('E2', c, r['n7'], B))
        if r['n7'] == 254:
            n254 += 1; maxN5_254 = max(maxN5_254, r['n5'])
            if r['n5'] > 96: fails.append(('E3', r['n5'], B))
        if r['N'] > 1202: fails.append(('E1', r['N'], B))
    if time.time() - t0 > budget or len(fails) > 20:
        complete = not any(j % nparts == part for j in range(idx + 1, len(reps))); break
print(json.dumps({'orbits_of_the_single_elements': len(reps), 'part': [part, nparts], 'complete': complete, 'multisets': done, 'N7_254': n254, 'max_N5_with_254': maxN5_254,
                  'seconds': round(time.time() - t0, 1), 'stats': stats, 'failures': fails[:20], 'number_of_failures': len(fails)}, default=str))
