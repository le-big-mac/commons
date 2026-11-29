import json
d = json.load(open('run-13rows-52.out')); print({k: d[k] for k in ('seed', 'seconds', 'multisets', 'failures', 'failure_list')})
print('per split, least and largest number of multisets:', min(v['multisets'] for v in d['rows'].values()), max(v['multisets'] for v in d['rows'].values()))
for s, v in sorted(d['rows'].items(), key=lambda kv: -kv[1]['total']): print(' ', s, 'N', v['N'], 'II', v['II'], 'III', v['III'], 'largest count', v['total'], '| allowed N, II, III, sum, sum with the two-class remark:', v['allowed'])
