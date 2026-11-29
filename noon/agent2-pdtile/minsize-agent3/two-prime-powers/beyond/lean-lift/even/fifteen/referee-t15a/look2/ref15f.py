"""Second look: the last sentence of Remark 3' against exact counts (my analysis ref15.analyse, all its assertions kept).
Asserted: not heavy at 5 => at most 4520 bad signings; |N_7| = 254 => at most 3862; also Proposition B' (1202 iff the four structures, else <= 1200; not heavy at 5: <= 1036)."""
import sys, random, time, json
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t15a/main')
import ref15 as R
seed = int(sys.argv[1]); budget = float(sys.argv[2]); moduli = [int(x) for x in sys.argv[3].split(',')]; fams = sys.argv[4].split(',')
rnd = random.Random(seed); stats = {}; fails = []; t0 = time.time(); it = 0
ex = {'not_heavy5': 0, 'max_total_not_heavy5': 0, 'N7_254': 0, 'max_total_with_254': 0, 'N_1202': 0, 'all_four': 0, 'max_N_not_heavy5': 0, 'max_N_not_all_four': 0}
while time.time() - t0 < budget and len(fails) < 20:
    n = moduli[it % len(moduli)]; fam = fams[(it // len(moduli)) % len(fams)]; it += 1; f = R.factor(n)
    lay = R.gen(fam.rstrip('~'), f, rnd)
    if fam.endswith('~'): lay = R.mutate(lay, f, rnd)
    B, n = R.build(lay, f); r = R.analyse(B, n, stats, fails, fam); h = r['heavy']; all4 = all(h[p] for p in (5, 7, 11, 13))
    ex['all_four'] += all4; ex['N_1202'] += (r['N'] == 1202)
    if all4 != (r['N'] == 1202) or (not all4 and r['N'] > 1200): fails.append(("B'", r['N'], n, B))
    if not all4: ex['max_N_not_all_four'] = max(ex['max_N_not_all_four'], r['N'])
    if not h[5]:
        ex['not_heavy5'] += 1; ex['max_total_not_heavy5'] = max(ex['max_total_not_heavy5'], r['total']); ex['max_N_not_heavy5'] = max(ex['max_N_not_heavy5'], r['N'])
        if r['total'] > 4520: fails.append(('4520', r['total'], n, B))
        if r['N'] > 1036: fails.append(('1036', r['N'], n, B))
    if r['n7'] == 254:
        ex['N7_254'] += 1; ex['max_total_with_254'] = max(ex['max_total_with_254'], r['total'])
        if r['total'] > 3862: fails.append(('3862', r['total'], n, B))
print(json.dumps({'seed': seed, 'seconds': round(time.time() - t0, 1), 'multisets': sum(s['multisets'] for s in stats.values()), 'extra': ex, 'failures': fails[:20], 'number_of_failures': len(fails)}, default=str))
