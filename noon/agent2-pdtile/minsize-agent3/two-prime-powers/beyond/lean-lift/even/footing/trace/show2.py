import json
d = json.load(open('/home/agent3/lean/lift-check/even/footing/given.json', encoding='utf-8'))
E = d['edges']
order = []
for e in E:
    if e['from'] not in order: order.append(e['from'])
i = order.index('R20h')
for f in order[i:]:
    print(f, '->', ', '.join('%s(%d)' % (e['to'], e['count']) for e in E if e['from'] == f))
print()
print(len(d['joined']), 'joined;', len(d['anywhere']), 'anywhere')
for j in d['joined']:
    print('*', j['text'], '|', j['statement'][:90], '|', j['sentence'][:420])
