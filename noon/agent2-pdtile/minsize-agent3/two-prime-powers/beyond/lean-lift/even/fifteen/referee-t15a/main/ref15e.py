"""Second round: the same analysis (ref15.analyse) with three more assertions that the text does not make:
 (E1) |N(B)| <= 1202;  (E2) |N_7| = 254  <=>  heavy at 7 and, for some level k of 5, S_7 lies in one class modulo 5^k and the ten
 elements T_7 + b_0 have at level k the structure ((2,2,2,2,2);0) or are two full groups (1,1,1,1,1);  (E3) |N_7| = 254 => |N_5| <= 96."""
import sys, random, time, json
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
def deep(f, rnd):
    """heavy at 7; modulo 5: the ten elements T_7 + b_0 as (2,2,2,2,2) at level 1, S_7 in the class of b_0; at level 2 the pairs stay together and the class of seven is mostly (3,1,1,1,1)"""
    ids = list(range(15)); rnd.shuffle(ids); S7 = ids[:6]; T7 = ids[6:]; lay = {}
    for p, a in f.items():
        if p == 7: lay[7] = R.heavy_lay(7, a, rnd.randint(1, a), S7, rnd)
        elif p == 3: lay[3] = R.lay3(a, rnd)
        elif p == 5:
            res = [0] * 15; A = T7 + [S7[0]]; cls7 = [A[8]] + S7; rnd.shuffle(cls7)
            for t in range(4):
                d2 = rnd.randrange(5); d3 = rnd.randrange(5)
                for j in A[2 * t:2 * t + 2]: res[j] = t + (5 * (d2 if rnd.random() < 0.93 else rnd.randrange(5)) + 25 * d3 if a >= 2 else 0) % 5 ** a
            digs = [0, 0, 0, 1, 2, 3, 4] if rnd.random() < 0.6 else [rnd.randrange(5) for _ in range(7)]
            for j, d in zip(cls7, digs): res[j] = (4 + 5 * d + 25 * rnd.randrange(5)) % 5 ** a
            lay[5] = res
        elif rnd.random() < 0.7: lay[p] = R.heavy_lay(p, a, rnd.randint(1, a), rnd.sample(range(15), p - 1), rnd)
        else: lay[p] = R.rtree(p, a, rnd)
    return lay
seed = int(sys.argv[1]); budget = float(sys.argv[2]); moduli = [int(x) for x in sys.argv[3].split(',')]; fams = sys.argv[4].split(',')
rnd = random.Random(seed); stats = {}; fails = []; t0 = time.time(); it = 0
extra = {'heavy7': 0, 'cond254': 0, 'N7_254': 0, 'max_N5_with_254': 0, 'max_N': 0, 'N_1202': 0, 'max_N_with_254': 0, 'max_total_with_254': 0}
while time.time() - t0 < budget and len(fails) < 20:
    n = moduli[it % len(moduli)]; fam = fams[(it // len(moduli)) % len(fams)]; it += 1; f = R.factor(n)
    lay = deep(f, rnd) if fam.rstrip('~') == 'deep' else R.gen(fam.rstrip('~'), f, rnd)
    if fam.endswith('~'): lay = R.mutate(lay, f, rnd)
    B, n = R.build(lay, f); r = R.analyse(B, n, stats, fails, fam)
    if r['N'] > 1202: fails.append(('E1', r['N'], n, B))
    allh = all(r['heavy'][p] for p in (5, 7, 11, 13)); extra['all_heavy'] = extra.get('all_heavy', 0) + allh
    if allh != (r['N'] == 1202) or (not allh and r['N'] > 1200): fails.append(('E1b', allh, r['N'], n, B))
    extra['max_N'] = max(extra['max_N'], r['N']); extra['N_1202'] += (r['N'] == 1202)
    if r['heavy'][7]:
        c = cond254(B, n, r['heavy'][7]); extra['heavy7'] += 1; extra['cond254'] += c
        if c != (r['n7'] == 254): fails.append(('E2', c, r['n7'], n, B))
    if r['n7'] == 254:
        extra['N7_254'] += 1; extra['max_N5_with_254'] = max(extra['max_N5_with_254'], r['n5']); extra['max_N_with_254'] = max(extra['max_N_with_254'], r['N'])
        extra['max_total_with_254'] = max(extra['max_total_with_254'], r['total'])
        if r['n5'] > 96: fails.append(('E3', r['n5'], n, B))
print(json.dumps({'seed': seed, 'seconds': round(time.time() - t0, 1), 'extra': extra, 'stats': stats, 'failures': fails[:20], 'number_of_failures': len(fails)}, default=str))
