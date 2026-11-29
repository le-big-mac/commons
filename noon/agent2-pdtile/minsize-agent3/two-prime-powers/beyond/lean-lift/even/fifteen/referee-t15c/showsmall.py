import json, sys
d = json.load(open(sys.argv[1])); print({k: d[k] for k in ('seed', 'seconds', 'multisets', 'failures', 'failure_list')})
for r, v in d['by_size'].items(): print(' r =', r, 'multisets', v['multisets'], '| largest N met', v['N'], 'allowed', v['nu'], '| largest N outside sum 0', v['Nprime'], 'allowed', v['nuprime'], '| largest Bad met', v['Bad'], 'allowed', v['b'])
