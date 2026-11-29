import json, sys
for f in sys.argv[1:]:
    d = json.load(open(f))
    print(f, {k: d[k] for k in ('seed', 'mode', 'seconds', 'multisets', 'climbs', 'step_checks', 'failures', 'over_4654', 'by_modulus')})
    if d['failures']: print('FAILURES:', d['failure_list'])
    for s, v in d['rows'].items(): print(' ', s, 'multisets', v['multisets'], 'N', v['N'], 'II', v['II'], 'III', v['III'], 'total', v['total'], 'allowed', v['allowed'])
