import json, sys, glob
tot = {'multisets': 0, 'heavy5': 0, 'heavy7': 0, 'heavy57': 0, 'N7_254': 0, 'second7': 0}; fails = 0; mx = {}
for fn in sorted(glob.glob('*.out')):
    txt = open(fn).read().strip()
    if not txt.startswith('{'): print(fn, ': not a result file'); continue
    d = json.loads(txt); fails += d['number_of_failures']
    print('==', fn, '| seconds', d.get('seconds'), '| failures', d['number_of_failures'], '|', {k: d[k] for k in d if k not in ('stats', 'failures', 'number_of_failures', 'seconds', 'what', 'seed')})
    for fam, s in d['stats'].items():
        if fam == 'best_scores': print('   best scores of the search:', s); continue
        for k in tot: tot[k] += s[k]
        for k in ('max_N7', 'max_N7_heavy5', 'max_N7_not_heavy7', 'max_N5_not_heavy5', 'max_N', 'max_total', 'max_N11_not_heavy', 'max_N13_not_heavy', 'max_total_with_254', 'max_N5_with_254'): mx[k] = max(mx.get(k, 0), s[k])
        print('   ', fam, ': multisets', s['multisets'], '| moduli', sorted(int(x) for x in s['by_modulus']), '| heavy at 5 / 7 / both', s['heavy5'], s['heavy7'], s['heavy57'], '| N7=254:', s['N7_254'],
              '| max N7', s['max_N7'], 'heavy5:', s['max_N7_heavy5'], 'not heavy7:', s['max_N7_not_heavy7'], '| max N5 not heavy5', s['max_N5_not_heavy5'], '| max N', s['max_N'], '| max total', s['max_total'],
              '| N11', dict(sorted((int(a), b) for a, b in s['N11'].items())), '| N13', dict(sorted((int(a), b) for a, b in s['N13'].items())), '| second live levels of 7:', s['second7'])
print('TOTAL', tot, 'failures', fails, 'maxima', mx)
