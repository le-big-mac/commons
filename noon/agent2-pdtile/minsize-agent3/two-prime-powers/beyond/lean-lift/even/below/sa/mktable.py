import json
rows = json.load(open('sanum-10-200.json'))
plain = {r['m']: r for r in json.load(open('first/sanum-10-200.json'))}
with open('np-star.tsv', 'w') as f:
    f.write('m\tNP*(m)\tshare of 2^m\tshare of C(m,m/2)\tof J even number\tof 0.0034766*2^m\tof 0.035*C\tgroup (5,1)\tbranch\tDirect(5,1)\tsum T_C att (5,1)\tsum T_J att (5,1)\tgroup (5,2)\tgroup (7,1)\tother groups\tthree primes\ttail\twithout Lemma A6: NP*\n')
    for r in rows:
        f.write('%d\t%d\t%.6f\t%.5f\t%.4f\t%.4f\t%.4f\t%.6f\t%s\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.7f\t%.7f\t%.7f\t%d\n' % (
            r['m'], r['npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2'], r['g5'], r['g5branch'], r['g5direct'], r['g5sC'], r['g5sJ'], r['g25'], r['g7'], r['others'], r['s3'], r['tail'], plain[r['m']]['npstar']))
def line(r):
    rest = r['others'] + r['s3'] + r['tail']
    tot = r['total']
    return '| %d | %d | %.6f | %.5f | %.4f | %.4f | %.4f | %.1f%% (%s) | %.1f%% | %.1f%% | %.1f%% |' % (
        r['m'], r['npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2'], 100 * r['g5'] / tot, 'h' if r['g5branch'] == 'NS holds' else 'f',
        100 * r['g25'] / tot, 100 * r['g7'] / tot, 100 * rest / tot)
with open('table.md', 'w') as f:
    f.write('| m | NP\\*(m) | of 2^m | of C(m, m/2) | of J\'s even number | of 0.0034766·2^m | of 0.035·C(m, m/2) | group (5, 1) | group (5, 2) | group (7, 1) | the rest |\n|---|---|---|---|---|---|---|---|---|---|---|\n')
    for r in rows:
        if r['m'] >= 26 and (r['m'] <= 80 or r['m'] % 10 == 0):
            f.write(line(r) + '\n')
big = [r for r in rows if r['m'] >= 26]
print('largest of 0.0034766*2^m, m >= 26:', max((r['of1'], r['m']) for r in big))
print('largest of 0.035*C, m >= 26:', max((r['of2'], r['m']) for r in big))
print('largest of min, m >= 26:', max((r['ofneed'], r['m']) for r in big), ' all below need:', all(r['below_need'] for r in big))
print('largest of J even:', max((r['ofJ'], r['m']) for r in big), 'smallest', min((r['ofJ'], r['m']) for r in big))
print('share of C: smallest, largest (m >= 26):', min((r['shareZ'], r['m']) for r in big), max((r['shareZ'], r['m']) for r in big))
print('over search:', [(r['m'], round(r['over_search'], 4)) for r in rows if r.get('over_search')])
print('over NP exact:', [(r['m'], r['npstar'], r['npex'], round(r['over_np'], 4)) for r in rows if r.get('over_np')])
print('branch of group (5,1): NS fails at m =', [r['m'] for r in rows if r['g5branch'] == 'NS fails'])
print('case of Direct(5,1):', sorted(set((r['g5case'], r['g5dk']) for r in big)), 'first m with two odd cells:', min([r['m'] for r in big if r['g5case'] == 'two odd cells'] or [None]))
print('gain of Lemma A6 (NP* over plain):', [(r['m'], round(r['npstar'] / plain[r['m']]['npstar'], 4)) for r in rows if r['m'] in (26, 28, 30, 40, 60, 80, 100, 150, 200)])
for m in (26, 40, 60, 80, 100, 200):
    r = [x for x in rows if x['m'] == m][0]
    print(m, 'NP*', r['npstar'], 'total', r['total'], 'g5', r['g5'], r['g5branch'], 'direct', r['g5direct'], r['g5case'], 'k', r['g5dk'], 'x5', r['x5'], r['x5at'], 'sC', r['g5sC'], 'sJ', r['g5sJ'], '57C', r['t57C'], '57J', r['t57J'], 'g25', r['g25'], r['g25branch'], 'g7', r['g7'], r['g7branch'], 'others', r['others'], 's3', r['s3'], 'tail', r['tail'])
